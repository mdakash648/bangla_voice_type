@echo off 
echo ======================================== 
echo Bangla Voice Typer - System Check 
echo ======================================== 
echo. 
echo Checking system requirements... 
echo. 
echo Operating System: 
ver 
echo. 
echo Checking microphone... 
echo (Please check Windows Sound settings for microphone) 
echo. 
echo Checking internet connection... 
ping -n 1 google.com >nul 2>&1 
if %errorlevel%==0 ( 
    echo ✅ Internet connection: OK 
) else ( 
    echo ❌ Internet connection: Required for speech recognition 
) 
echo. 
echo ======================================== 
echo System check completed! 
echo ======================================== 
pause 
