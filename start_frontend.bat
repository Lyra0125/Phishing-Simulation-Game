@echo off
REM Phishing Email Recognition Teaching Game - Frontend Startup Script
chcp 65001 > nul
echo.
echo [GAME] Starting Frontend Development Server...
echo.

REM Set root directory and log file
set ROOT_DIR=%~dp0
set LOG_FILE=%ROOT_DIR%frontend_start_log.txt
echo [%date% %time%] Starting frontend > %LOG_FILE%

REM Check and enter frontend directory
if not exist "%ROOT_DIR%frontend" (
    echo [ERROR] Frontend directory does not exist
    echo [%date% %time%] Error: Frontend directory does not exist >> %LOG_FILE%
    goto :error
)
cd /d "%ROOT_DIR%frontend"
echo [INFO] Current directory: %CD%
echo [%date% %time%] Switched to directory: %CD% >> %LOG_FILE%

REM Install dependencies
echo [FRONTEND] Installing dependencies...
call npm install
if %errorlevel% neq 0 (
    echo [FRONTEND] ERROR: Failed to install dependencies.
    echo [%date% %time%] Error: npm install failed, error code: %errorlevel% >> %LOG_FILE%
    goto :error
)
echo [%date% %time%] npm install successful >> %LOG_FILE%

REM Start frontend service
echo [INFO] Starting Vue service...
echo [INFO] Press Ctrl+C to stop service
echo [%date% %time%] Starting Vue service >> %LOG_FILE%

REM Run frontend service directly in current window
call npm run serve
if %errorlevel% neq 0 (
    echo [FRONTEND] ERROR: Failed to start frontend server.
    echo [%date% %time%] Error: npm run serve failed, error code: %errorlevel% >> %LOG_FILE%
    goto :error
)

REM If execution reaches here, user manually stopped the service
echo [INFO] Frontend service stopped
echo [%date% %time%] Frontend service stopped >> %LOG_FILE%
goto :eof

:error
echo [ERROR] Error occurred during startup, please check log file %LOG_FILE%
echo [INFO] If the problem persists, please contact technical support
echo [%date% %time%] Startup failed >> %LOG_FILE%
pause
exit /b 1