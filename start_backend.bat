@echo off
chcp 65001 > nul
echo Starting Phishing Email Recognition Teaching Game backend service...
echo.

cd /d "%~dp0backend"

REM Initialize database (if needed)
echo [INFO] Initializing database...
python init_db.py
if %errorlevel% neq 0 (
    echo [ERROR] Database initialization failed
    pause
    exit /b 1
)
echo [SUCCESS] Database initialization completed

REM Start FastAPI service
echo [INFO] Starting backend service...
python app.py
if %errorlevel% neq 0 (
    echo [ERROR] Backend service startup failed
    pause
    exit /b 1
)

cd ..