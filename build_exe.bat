@echo off
echo ========================================
echo Building Bangla Voice Typer Executable
echo ========================================

echo.
echo Step 1: Installing PyInstaller...
pip install pyinstaller

echo.
echo Step 2: Installing additional dependencies...
pip install --upgrade -r requirements.txt

echo.
echo Step 3: Building executable...
pyinstaller --clean bangla_voice_typer.spec

echo.
echo Step 4: Checking if build was successful...
if exist "dist\BanglaVoiceTyper.exe" (
    echo ✅ SUCCESS: Executable created successfully!
    echo.
    echo 📁 Executable location: dist\BanglaVoiceTyper.exe
    echo.
    echo 🚀 You can now run the executable directly!
    echo.
    echo 📋 Features included:
    echo    • Local Voice Typing with Text-to-Speech
    echo    • Global Voice Typing for any application
    echo    • File operations (Save, Load, Copy)
    echo    • Customizable speech settings
    echo    • Modern dark theme interface
    echo    • Keyboard shortcuts support
    echo.
    echo ⚠️  Note: The executable may take a moment to start on first run
    echo.
) else (
    echo ❌ ERROR: Executable creation failed!
    echo.
    echo 🔧 Troubleshooting:
    echo    1. Make sure all dependencies are installed
    echo    2. Check if Python is in PATH
    echo    3. Try running as administrator
    echo    4. Check the build logs above
    echo.
)

echo.
echo ========================================
echo Build process completed!
echo ========================================
pause 