
import os
import subprocess
import sys
import time
from datetime import datetime

LOG_FILE = "frontend_start_log.txt"

def log_message(message):
    """记录日志信息到文件"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")
    print(message)

def check_frontend_dir():
    """检查前端目录是否存在"""
    frontend_dir = os.path.join(os.path.dirname(__file__), "frontend")
    if not os.path.exists(frontend_dir):
        log_message("[ERROR] Frontend directory does not exist")
        return None
    return frontend_dir

def install_dependencies(frontend_dir):
    """安装前端依赖"""
    log_message("[FRONTEND] Installing dependencies...")
    try:
        subprocess.check_call(["npm", "install"], cwd=frontend_dir)
        log_message("[INFO] npm install successful")
        return True
    except subprocess.CalledProcessError as e:
        log_message(f"[FRONTEND] ERROR: Failed to install dependencies. Error code: {e.returncode}")
        return False

def start_frontend_service(frontend_dir):
    """启动前端服务"""
    log_message("[INFO] Starting Vue service...")
    log_message("[INFO] Press Ctrl+C to stop service")
    try:
        subprocess.check_call(["npm", "run", "serve"], cwd=frontend_dir)
        log_message("[INFO] Frontend service stopped")
        return True
    except subprocess.CalledProcessError as e:
        log_message(f"[FRONTEND] ERROR: Failed to start frontend server. Error code: {e.returncode}")
        return False
    except KeyboardInterrupt:
        log_message("[INFO] Frontend service stopped by user")
        return True

def main():
    print("\n[GAME] Starting Frontend Development Server...\n")
    log_message("Starting frontend")

    frontend_dir = check_frontend_dir()
    if not frontend_dir:
        sys.exit(1)

    os.chdir(frontend_dir)
    log_message(f"[INFO] Current directory: {os.getcwd()}")

    if not install_dependencies(frontend_dir):
        sys.exit(1)

    if not start_frontend_service(frontend_dir):
        log_message("[ERROR] Error occurred during startup, please check log file")
        log_message("[INFO] If the problem persists, please contact technical support")
        sys.exit(1)

if __name__ == "__main__":
    main()
