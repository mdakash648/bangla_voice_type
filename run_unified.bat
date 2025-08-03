@echo off
echo ========================================
echo Bangla Voice Typer - Unified Version
echo ========================================

echo.
echo 🚀 Starting Bangla Voice Typer...
echo.

if exist "dist\BanglaVoiceTyper.exe" (
    echo ✅ Found executable, starting...
    start "" "dist\BanglaVoiceTyper.exe"
    echo.
    echo 🎉 Application started successfully!
    echo.
    echo 📋 Features available:
    echo    • Local Voice Typing with Text-to-Speech
    echo    • Global Voice Typing for any application
    echo    • File operations (Save, Load, Copy)
    echo    • Customizable speech settings
    echo    • Modern dark theme interface
    echo    • Keyboard shortcuts support
    echo.
) else (
    echo ❌ ERROR: Executable not found!
    echo.
    echo 🔧 Please run build_exe.bat first to create the executable.
    echo.
)

echo.
echo ========================================
pause 