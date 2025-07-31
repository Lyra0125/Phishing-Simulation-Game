@echo off
chcp 65001 > nul
echo.
echo [Phishing Email Recognition Teaching Game] Starting complete application (backend + frontend)...
echo.

REM Set project root directory
cd /d "%~dp0"

echo [INFO] Starting backend server in new window...
start "Backend Server" cmd /k "start_backend.bat"

echo [INFO] Waiting for backend initialization (5 seconds)...
timeout /t 5 /nobreak

echo [INFO] Starting frontend server in new window...
start "Frontend Server" cmd /k "start_frontend.bat"

echo.
echo [SUCCESS] Both servers are starting in separate windows
echo   - Backend will be at: http://localhost:8000
echo   - Frontend will be at: http://localhost:8080
echo   - Frontend development environment startup may take several minutes, please be patient
echo.
echo [INFO] You can close this window, the servers will continue running in their respective windows
echo.