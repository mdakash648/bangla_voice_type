@echo off
echo ========================================
echo    বাংলা ভয়েস টাইপার - Installation
echo    Bangla Voice Typer - Installation
echo ========================================
echo.

echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://python.org
    pause
    exit /b 1
)

echo Python found! Installing dependencies...
echo.

echo Installing required packages...
echo.

echo Step 1: Installing basic dependencies...
pip install setuptools>=80.9.0
pip install SpeechRecognition>=3.14.3
pip install customtkinter>=5.2.2
pip install tkinter-tooltip==2.0.0
pip install Pillow>=10.0.0
pip install numpy>=1.24.0
pip install pyttsx3>=2.90

echo.
echo Step 2: Installing PyAudio (this may take a moment)...
pip install --only-binary=all PyAudio

if errorlevel 1 (
    echo.
    echo PyAudio installation failed. Trying alternative method...
    echo Installing PyAudio using binary package...
    pip install PyAudio --no-deps
)

echo.
echo Step 3: Testing installation...
python test_dependencies.py

if errorlevel 1 (
    echo.
    echo Some dependencies failed to install properly.
    echo Please check the error messages above.
    pause
    exit /b 1
)

echo.
echo ========================================
echo Installation completed successfully!
echo ========================================
echo.
echo To run the application, use:
echo python bangla_voice_typer.py
echo.
echo Or use the run.bat file:
echo run.bat
echo.
pause 