@echo off
chcp 65001 > nul
echo [DATABASE] Phishing Email Recognition Teaching Game - Database Initialization
echo.

cd /d "%~dp0backend"

echo [INFO] Initializing database...
python init_db.py
if %errorlevel% neq 0 (
    echo [ERROR] Database initialization failed
    pause
    exit /b 1
)
echo [SUCCESS] Database initialization completed
echo.
echo [INFO] Database has been reset and populated with initial data
echo.
pause