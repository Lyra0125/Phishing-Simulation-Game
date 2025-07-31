
import os
import sys
import subprocess

def initialize_database():
    """Initialize the database using init_db.py"""
    print("\n[INFO] Initializing database...")
    try:
        subprocess.check_call(["python", "init_db.py"])
        print("[SUCCESS] Database initialization completed")
        return True
    except subprocess.CalledProcessError:
        print("[ERROR] Database initialization failed")
        return False

def start_backend_service():
    """Start the FastAPI backend service"""
    print("\n[INFO] Starting backend service...")
    try:
        subprocess.check_call(["python", "app.py"])
    except subprocess.CalledProcessError:
        print("[ERROR] Backend service startup failed")
        return False
    return True

def main():
    print("Starting Phishing Email Recognition Teaching Game backend service...\n")
    
    # Change to backend directory
    os.chdir(os.path.join(os.path.dirname(__file__), "backend"))
    
    if not initialize_database():
        input("Press Enter to exit...")
        sys.exit(1)
        
    if not start_backend_service():
        input("Press Enter to exit...")
        sys.exit(1)

if __name__ == "__main__":
    main()
