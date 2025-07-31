
import os
import subprocess
import time
import sys

def start_backend():
    """启动后端服务"""
    print("[INFO] Starting backend server...")
    if sys.platform == 'win32':
        return subprocess.Popen(["python", "start_backend.py"], creationflags=subprocess.CREATE_NEW_CONSOLE)
    else:
        return subprocess.Popen(["python", "start_backend.py"])

def start_frontend():
    """启动前端服务"""
    print("[INFO] Starting frontend server...")
    if sys.platform == 'win32':
        return subprocess.Popen(["python", "start_frontend.py"])
    else:
        return subprocess.Popen(["python", "start_frontend.py"])

def main():
    print("\n[Phishing Email Recognition Teaching Game] Starting complete application (backend + frontend)...\n")
    
    backend_proc = start_backend()
    time.sleep(5)  # 等待后端初始化
    
    frontend_proc = start_frontend()
    
    print("\n[SUCCESS] Both servers are starting")
    print("  - Backend will be at: http://localhost:8000")
    print("  - Frontend will be at: http://localhost:8080")
    print("\n[INFO] You can close this window, the servers will continue running")

if __name__ == "__main__":
    main()
