"""
玩家记录相关CRUD操作
"""

from sqlalchemy.orm import Session
from sqlalchemy import func, desc, case
from typing import List, Dict, Any, Optional
from datetime import datetime
import logging
import json

from .. import models, schemas
from .level import get_level

logger = logging.getLogger(__name__)

def create_player_record(db: Session, record: schemas.PlayerRecordCreate) -> models.PlayerRecord:
    """
    创建玩家记录
    """
    db_record = models.PlayerRecord(
        **record.dict()
    )
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    logger.info(f"创建了玩家记录: user_id={record.user_id}, level_id={record.level_id}, score={record.correct_count}/{record.total_count}")
    return db_record


def get_player_records(db: Session, user_id: int) -> List[models.PlayerRecord]:
    """
    获取玩家的所有记录
    """
    return db.query(models.PlayerRecord).filter(
        models.PlayerRecord.user_id == user_id
    ).all()


def get_player_record_by_level(db: Session, user_id: int, level_id: int) -> Optional[models.PlayerRecord]:
    """
    获取玩家在特定关卡的记录
    """
    return db.query(models.PlayerRecord).filter(
        models.PlayerRecord.user_id == user_id,
        models.PlayerRecord.level_id == level_id
    ).first()


def get_player_summary(db: Session, user_id: int) -> Dict[str, Any]:
    """
    获取玩家的游戏总结
    """
    records = get_player_records(db, user_id)
    
    total_correct = sum(record.correct_count for record in records)
    total_played = sum(record.total_count for record in records)
    
    level_records = []
    for record in records:
        level = get_level(db, record.level_id)
        level_records.append({
            "level_id": record.level_id,
            "level_name": level.name if level else "未知关卡",
            "correct_count": record.correct_count,
            "total_count": record.total_count
        })
    
    return {
        "total_correct": total_correct,
        "total_played": total_played,
        "level_records": level_records
    }


def get_email_statistics(db: Session) -> List[Dict[str, Any]]:
    """
    获取邮件错误率统计 (健壮版本)
    
    返回每封邮件的判断次数、错误次数和错误率，按错误率降序排序
    """
    logger.info("开始计算邮件错误率统计...")
    try:
        # 1. 查询所有邮件，创建一个基础的统计信息字典
        all_emails = db.query(models.Email).all()
        if not all_emails:
            logger.info("数据库中没有邮件，无法生成统计。")
            return []
        
        # 使用 email.id 作为 key
        email_stats = {
            email.id: {
                "email_id": email.id,
                "subject": email.subject,
                "sender": email.sender,
                "is_phishing": email.is_phishing,
                "judgement_count": 0,
                "error_count": 0,
                "error_rate": 0.0,
            } for email in all_emails
        }

        # 2. 查询所有玩家记录
        records = db.query(models.PlayerRecord).all()
        logger.info(f"找到 {len(records)} 条玩家记录进行处理。")

        # 3. 在Python中安全地处理判断结果
        for record in records:
            judgments_data = record.judgments
            if isinstance(judgments_data, str):
                try:
                    judgments_data = json.loads(judgments_data)
                except json.JSONDecodeError:
                    logger.warning(f"无法解析玩家记录 {record.id} 的judgments字段: {record.judgments}")
                    continue

            if not isinstance(judgments_data, list):
                continue

            for j in judgments_data:
                # 安全地获取 email_id 和 is_correct
                email_id = j.get("email_id")
                is_correct = j.get("correct")

                if email_id is None or is_correct is None:
                    continue
                
                try:
                    email_id = int(email_id)
                except (ValueError, TypeError):
                    continue

                # 更新统计信息
                if email_id in email_stats:
                    email_stats[email_id]["judgement_count"] += 1
                    if not is_correct:
                        email_stats[email_id]["error_count"] += 1

        # 4. 计算错误率并转换为列表
        results = list(email_stats.values())
        for stats in results:
            if stats["judgement_count"] > 0:
                stats["error_rate"] = (stats["error_count"] / stats["judgement_count"]) * 100

        # 5. 按错误率降序排序
        results.sort(key=lambda x: x["error_rate"], reverse=True)
        
        logger.info(f"成功生成 {len(results)} 条邮件统计。")
        return results

    except Exception as e:
        logger.error(f"计算邮件统计时发生严重错误: {e}", exc_info=True)
        # 发生任何未知错误时，返回一个空列表，而不是让API崩溃
        return []


def get_overall_statistics(db: Session) -> Dict[str, Any]:
    """
    获取总体游戏统计
    """
    total_users = db.query(models.User).count()
    total_records = db.query(models.PlayerRecord).count()
    
    total_judgments = db.query(func.sum(models.PlayerRecord.total_count)).scalar() or 0
    total_correct = db.query(func.sum(models.PlayerRecord.correct_count)).scalar() or 0
    
    accuracy = (total_correct / total_judgments) * 100 if total_judgments > 0 else 0
    
    return {
        "total_users": total_users,
        "total_play_sessions": total_records,
        "total_judgments": total_judgments,
        "accuracy": accuracy,
    }