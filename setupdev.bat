@echo off
setlocal
cd /d "%~dp0"
if not exist "env\Scripts\python.exe" (
  python -m venv env || exit /b 1
)
"env\Scripts\python.exe" -m pip install -r requirements.txt .\knowledge_sdk || exit /b 1
"env\Scripts\python.exe" -m alembic upgrade head || exit /b 1
"env\Scripts\python.exe" -m scripts.seed || exit /b 1
call npm --prefix frontend ci || exit /b 1
echo Setup complete. Start with runapplication.bat.
