@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 goto try_python
py -3 -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
if errorlevel 1 goto try_python
py -3 fastramp_app.py
goto done
:try_python
where python >nul 2>nul
if errorlevel 1 goto missing
python -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
if errorlevel 1 goto missing
python fastramp_app.py
goto done
:missing
echo Fast Ramp AI needs Python 3.10 or later.
echo Install Python from https://www.python.org/downloads/ then open this launcher again.
pause
exit /b 1
:done
if errorlevel 1 pause
