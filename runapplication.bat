@echo off
setlocal
cd /d "%~dp0"
if /i "%~1"=="backend" goto backend
if /i "%~1"=="frontend" goto frontend
if not exist "env\Scripts\python.exe" (
  echo Run setupdev.bat first.
  exit /b 1
)
if not exist "frontend\node_modules\vite" (
  echo Run setupdev.bat first.
  exit /b 1
)
start "Threadnote API" cmd /d /k call "%~f0" backend
start "Threadnote UI" cmd /d /k call "%~f0" frontend
echo Notebook: http://127.0.0.1:5173
echo API docs: http://127.0.0.1:8000/docs
exit /b 0
:backend
"env\Scripts\python.exe" -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
exit /b %errorlevel%
:frontend
call npm --prefix frontend start
exit /b %errorlevel%
