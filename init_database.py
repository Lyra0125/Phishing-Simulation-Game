
import os
import sys
import subprocess

def main():
    print("[DATABASE] Phishing Email Recognition Teaching Game - Database Initialization")
    print()
    
    # 获取当前脚本所在目录
    script_dir = os.path.dirname(os.path.abspath(__file__))
    backend_dir = os.path.join(script_dir, "backend")
    
    try:
        # 切换到backend目录
        os.chdir(backend_dir)
        print("[INFO] Initializing database...")
        
        # 执行数据库初始化脚本
        result = subprocess.run(["python", "init_db.py"], check=True)
        
        if result.returncode == 0:
            print("[SUCCESS] Database initialization completed")
            print()
            print("[INFO] Database has been reset and populated with initial data")
            print()
            input("Press Enter to continue...")
        else:
            print("[ERROR] Database initialization failed")
            sys.exit(1)
            
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Database initialization failed with error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"[ERROR] An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
