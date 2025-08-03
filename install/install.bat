@echo off
REM Windows installation script
echo Installing Advanced Splunk Administrator Tool...

REM Check Python
python --version >nul 2>&1
if %errorLevel% neq 0 (
    echo Python is required but not installed.
    pause
    exit /b 1
)

REM Install dependencies
pip install -r requirements.txt

echo Installation complete!
echo Run: python splunk_admin.py
pause