@echo off
echo ========================================
echo Creating Bangla Voice Typer Installer
echo ========================================

echo.
echo Step 1: Creating distribution folder...
if not exist "BanglaVoiceTyper_Installer" mkdir "BanglaVoiceTyper_Installer"
if not exist "BanglaVoiceTyper_Installer\BanglaVoiceTyper" mkdir "BanglaVoiceTyper_Installer\BanglaVoiceTyper"

echo.
echo Step 2: Copying executable...
copy "dist\BanglaVoiceTyper.exe" "BanglaVoiceTyper_Installer\BanglaVoiceTyper\"

echo.
echo Step 3: Creating README file...
echo # Bangla Voice Typer - Installation Guide > "BanglaVoiceTyper_Installer\README.txt"
echo. >> "BanglaVoiceTyper_Installer\README.txt"
echo ## Quick Installation >> "BanglaVoiceTyper_Installer\README.txt"
echo. >> "BanglaVoiceTyper_Installer\README.txt"
echo 1. Extract all files to any folder on your computer >> "BanglaVoiceTyper_Installer\README.txt"
echo 2. Double-click BanglaVoiceTyper.exe to run >> "BanglaVoiceTyper_Installer\README.txt"
echo 3. No Python installation required! >> "BanglaVoiceTyper_Installer\README.txt"
echo. >> "BanglaVoiceTyper_Installer\README.txt"
echo ## System Requirements >> "BanglaVoiceTyper_Installer\README.txt"
echo - Windows 10 or Windows 11 >> "BanglaVoiceTyper_Installer\README.txt"
echo - Microphone (built-in or external) >> "BanglaVoiceTyper_Installer\README.txt"
echo - Internet connection (for speech recognition) >> "BanglaVoiceTyper_Installer\README.txt"
echo. >> "BanglaVoiceTyper_Installer\README.txt"
echo ## Features >> "BanglaVoiceTyper_Installer\README.txt"
echo - Local Voice Typing with Text-to-Speech >> "BanglaVoiceTyper_Installer\README.txt"
echo - Global Voice Typing for any application >> "BanglaVoiceTyper_Installer\README.txt"
echo - File operations (Save, Load, Copy) >> "BanglaVoiceTyper_Installer\README.txt"
echo - Customizable settings >> "BanglaVoiceTyper_Installer\README.txt"
echo - Modern dark theme interface >> "BanglaVoiceTyper_Installer\README.txt"
echo - Keyboard shortcuts support >> "BanglaVoiceTyper_Installer\README.txt"

echo.
echo Step 4: Creating desktop shortcut...
echo @echo off > "BanglaVoiceTyper_Installer\Run_BanglaVoiceTyper.bat"
echo cd /d "%%~dp0BanglaVoiceTyper" >> "BanglaVoiceTyper_Installer\Run_BanglaVoiceTyper.bat"
echo start "" "BanglaVoiceTyper.exe" >> "BanglaVoiceTyper_Installer\Run_BanglaVoiceTyper.bat"

echo.
echo Step 5: Creating system requirements checker...
echo @echo off > "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo ======================================== >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo Bangla Voice Typer - System Check >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo ======================================== >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo. >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo Checking system requirements... >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo. >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo Operating System: >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo ver >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo. >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo Checking microphone... >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo (Please check Windows Sound settings for microphone) >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo. >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo Checking internet connection... >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo ping -n 1 google.com ^>nul 2^>^&1 >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo if %%errorlevel%%==0 ( >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo     echo ✅ Internet connection: OK >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo ) else ( >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo     echo ❌ Internet connection: Required for speech recognition >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo ) >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo. >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo ======================================== >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo System check completed! >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo echo ======================================== >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"
echo pause >> "BanglaVoiceTyper_Installer\Check_Requirements.bat"

echo.
echo Step 6: Creating installation instructions...
echo # Bangla Voice Typer - Installation Instructions > "BanglaVoiceTyper_Installer\INSTALL.txt"
echo. >> "BanglaVoiceTyper_Installer\INSTALL.txt"
echo ## Installation Steps >> "BanglaVoiceTyper_Installer\INSTALL.txt"
echo. >> "BanglaVoiceTyper_Installer\INSTALL.txt"
echo 1. Extract all files to a folder on your computer >> "BanglaVoiceTyper_Installer\INSTALL.txt"
echo 2. Run Check_Requirements.bat to verify system compatibility >> "BanglaVoiceTyper_Installer\INSTALL.txt"
echo 3. Run Run_BanglaVoiceTyper.bat to start the application >> "BanglaVoiceTyper_Installer\INSTALL.txt"
echo 4. Or double-click BanglaVoiceTyper.exe directly >> "BanglaVoiceTyper_Installer\INSTALL.txt"
echo. >> "BanglaVoiceTyper_Installer\INSTALL.txt"
echo ## No Python Required! >> "BanglaVoiceTyper_Installer\INSTALL.txt"
echo This is a standalone executable that includes everything needed. >> "BanglaVoiceTyper_Installer\INSTALL.txt"
echo No additional software installation is required. >> "BanglaVoiceTyper_Installer\INSTALL.txt"

echo.
echo Step 7: Creating ZIP package...
powershell -command "Compress-Archive -Path 'BanglaVoiceTyper_Installer\*' -DestinationPath 'BanglaVoiceTyper_Standalone.zip' -Force"

echo.
echo Step 8: Checking if package was created successfully...
if exist "BanglaVoiceTyper_Standalone.zip" (
    echo ✅ SUCCESS: Standalone package created successfully!
    echo.
    echo 📁 Package location: BanglaVoiceTyper_Standalone.zip
    echo.
    echo 🚀 This package can be distributed to any Windows computer!
    echo.
    echo 📋 Package contents:
    echo    • BanglaVoiceTyper.exe (standalone executable)
    echo    • Run_BanglaVoiceTyper.bat (easy launcher)
    echo    • Check_Requirements.bat (system checker)
    echo    • README.txt (installation guide)
    echo    • INSTALL.txt (detailed instructions)
    echo.
    echo 📦 Distribution instructions:
    echo    1. Send BanglaVoiceTyper_Standalone.zip to any computer
    echo    2. Extract the ZIP file
    echo    3. Run the executable - no Python needed!
    echo.
) else (
    echo ❌ ERROR: Package creation failed!
    echo.
    echo 🔧 Troubleshooting:
    echo    1. Make sure PowerShell is available
    echo    2. Check if the executable exists
    echo    3. Try running as administrator
    echo.
)

echo.
echo ========================================
echo Package creation completed!
echo ========================================
pause 