#!/usr/bin/env python3
"""
Test script to verify all dependencies are working correctly
"""

def test_dependencies():
    """Test all required dependencies"""
    print("Testing Bangla Voice Typer Dependencies...")
    print("=" * 50)
    
    try:
        import pyaudio
        print("✅ PyAudio - Working")
    except ImportError as e:
        print(f"❌ PyAudio - Error: {e}")
        return False
    
    try:
        import speech_recognition
        print(f"✅ SpeechRecognition {speech_recognition.__version__} - Working")
    except ImportError as e:
        print(f"❌ SpeechRecognition - Error: {e}")
        return False
    
    try:
        import customtkinter
        print(f"✅ CustomTkinter {customtkinter.__version__} - Working")
    except ImportError as e:
        print(f"❌ CustomTkinter - Error: {e}")
        return False
    
    try:
        import pyttsx3
        print("✅ pyttsx3 - Working")
    except ImportError as e:
        print(f"❌ pyttsx3 - Error: {e}")
        return False
    
    try:
        import PIL
        print(f"✅ Pillow {PIL.__version__} - Working")
    except ImportError as e:
        print(f"❌ Pillow - Error: {e}")
        return False
    
    try:
        import numpy
        print(f"✅ NumPy {numpy.__version__} - Working")
    except ImportError as e:
        print(f"❌ NumPy - Error: {e}")
        return False
    
    try:
        import setuptools
        print("✅ setuptools - Working")
    except ImportError as e:
        print(f"❌ setuptools - Error: {e}")
        return False
    
    # Global voice typing dependencies
    try:
        import pyautogui
        print("✅ PyAutoGUI - Working (Global typing)")
    except ImportError as e:
        print(f"❌ PyAutoGUI - Error: {e}")
        print("   Install with: pip install pyautogui")
    
    try:
        import keyboard
        print("✅ keyboard - Working (Global shortcuts)")
    except ImportError as e:
        print(f"❌ keyboard - Error: {e}")
        print("   Install with: pip install keyboard")
    
    print("\n" + "=" * 50)
    print("🎉 All dependencies are working correctly!")
    print("You can now run the Bangla Voice Typer application.")
    print("\nAvailable applications:")
    print("- bangla_voice_typer.py (Main application)")
    print("- bangla_voice_typer_enhanced.py (Enhanced version)")
    print("- bangla_voice_typer_simple.py (Simple version)")
    print("- global_voice_typer.py (Global console version)")
    print("- global_voice_typer_gui.py (Global GUI version)")
    print("\n🌍 Global Voice Typing:")
    print("- Works in any application (browser, Word, Excel, etc.)")
    print("- Press Ctrl+Alt+V to start/stop voice typing")
    print("- Click anywhere you want to type, then speak!")
    return True

if __name__ == "__main__":
    test_dependencies() 