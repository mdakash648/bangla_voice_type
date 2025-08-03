#!/usr/bin/env python3
"""
Test script to verify Bangla text typing works correctly
"""

import pyautogui
import pyperclip
import time

def test_bangla_typing():
    """Test different methods of typing Bangla text"""
    print("🧪 Testing Bangla Text Typing...")
    print("=" * 50)
    
    # Test text
    test_text = "আমি বাংলায় লিখছি"
    
    print(f"📝 Test text: {test_text}")
    print("\n💡 Click in a text area (Notepad, Word, etc.) within 5 seconds...")
    
    # Countdown
    for i in range(5, 0, -1):
        print(f"⏰ {i}...")
        time.sleep(1)
    
    print("\n🔧 Testing different typing methods...")
    
    # Method 1: Clipboard method
    print("\n1️⃣ Testing Clipboard Method...")
    try:
        # Save original clipboard
        original_clipboard = pyperclip.paste()
        
        # Copy test text to clipboard
        pyperclip.copy(test_text)
        time.sleep(0.2)
        
        # Paste
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(0.2)
        
        # Restore clipboard
        pyperclip.copy(original_clipboard)
        
        print("✅ Clipboard method: SUCCESS")
        
    except Exception as e:
        print(f"❌ Clipboard method: FAILED - {e}")
    
    # Method 2: Direct typing
    print("\n2️⃣ Testing Direct Typing Method...")
    try:
        time.sleep(1)
        pyautogui.write(" ")
        time.sleep(0.5)
        
        # Type character by character
        for char in test_text:
            pyautogui.write(char)
            time.sleep(0.01)
        
        print("✅ Direct typing method: SUCCESS")
        
    except Exception as e:
        print(f"❌ Direct typing method: FAILED - {e}")
    
    # Method 3: Simple typing
    print("\n3️⃣ Testing Simple Typing Method...")
    try:
        time.sleep(1)
        pyautogui.write(" ")
        time.sleep(0.5)
        pyautogui.write(test_text + " ")
        
        print("✅ Simple typing method: SUCCESS")
        
    except Exception as e:
        print(f"❌ Simple typing method: FAILED - {e}")
    
    print("\n" + "=" * 50)
    print("🎉 Testing completed!")
    print("📋 Check if the Bangla text appeared in your text area.")
    print("💡 If text appeared, the global voice typer will work!")

if __name__ == "__main__":
    test_bangla_typing() 