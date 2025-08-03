#!/usr/bin/env python3
"""
Global Bangla Voice Typer - Fixed Version
Types voice input anywhere the cursor is positioned
"""

import speech_recognition as sr
import pyautogui
import keyboard
import threading
import time
import json
import os
import pyperclip

class GlobalVoiceTyperFixed:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.is_listening = False
        self.is_running = True
        
        # Adjust for ambient noise
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        
        print("🎤 Global Bangla Voice Typer (Fixed) Started!")
        print("=" * 50)
        print("📋 Controls:")
        print("   Ctrl + Alt + V  - Start/Stop Voice Typing")
        print("   Ctrl + Alt + C  - Clear last typed text")
        print("   Ctrl + Alt + Q  - Quit Application")
        print("=" * 50)
        print("💡 Tip: Click anywhere you want to type, then press Ctrl+Alt+V")
        print("🔧 Fixed: Now properly types Bangla text!")
        
        # Setup keyboard shortcuts
        self.setup_shortcuts()
        
        # Start the main loop
        self.main_loop()
    
    def setup_shortcuts(self):
        """Setup global keyboard shortcuts"""
        keyboard.add_hotkey('ctrl+alt+v', self.toggle_listening, suppress=True)
        keyboard.add_hotkey('ctrl+alt+c', self.clear_last_text, suppress=True)
        keyboard.add_hotkey('ctrl+alt+q', self.quit_app, suppress=True)
    
    def toggle_listening(self):
        """Toggle voice listening on/off"""
        if self.is_listening:
            self.stop_listening()
        else:
            self.start_listening()
    
    def start_listening(self):
        """Start listening for voice input"""
        if not self.is_listening:
            self.is_listening = True
            print("🎤 Listening... (Speak now)")
            
            # Start listening in a separate thread
            threading.Thread(target=self.listen_loop, daemon=True).start()
    
    def stop_listening(self):
        """Stop listening for voice input"""
        self.is_listening = False
        print("⏸️  Stopped listening")
    
    def listen_loop(self):
        """Main listening loop"""
        while self.is_listening and self.is_running:
            try:
                with self.microphone as source:
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=10)
                
                if self.is_listening:
                    self.process_audio(audio)
                    
            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                if self.is_listening:
                    print("❓ Could not understand audio")
            except sr.RequestError as e:
                print(f"❌ Error with speech recognition: {e}")
                break
            except Exception as e:
                print(f"❌ Unexpected error: {e}")
                break
    
    def process_audio(self, audio):
        """Process the captured audio"""
        try:
            # Recognize speech using Google Speech Recognition
            text = self.recognizer.recognize_google(audio, language='bn-BD')
            
            if text and text.strip():
                print(f"🎯 Recognized: {text}")
                self.type_text_improved(text)
                
        except sr.UnknownValueError:
            print("❓ Could not understand audio")
        except sr.RequestError as e:
            print(f"❌ Error with speech recognition: {e}")
    
    def type_text_improved(self, text):
        """Type the recognized text at current cursor position using improved method"""
        try:
            # Method 1: Try clipboard method first (most reliable for Bangla)
            print("📋 Using clipboard method...")
            self.type_with_clipboard(text)
            
        except Exception as e:
            print(f"❌ Clipboard method failed: {e}")
            try:
                # Method 2: Try direct typing with encoding
                print("⌨️  Using direct typing method...")
                self.type_direct(text)
            except Exception as e2:
                print(f"❌ Direct typing failed: {e2}")
                # Method 3: Fallback to basic typing
                print("🔄 Using fallback method...")
                self.type_fallback(text)
    
    def type_with_clipboard(self, text):
        """Type text using clipboard method (best for Bangla)"""
        try:
            # Save current clipboard content
            original_clipboard = pyperclip.paste()
            
            # Copy text to clipboard
            pyperclip.copy(text)
            
            # Small delay to ensure clipboard is updated
            time.sleep(0.1)
            
            # Paste the text
            pyautogui.hotkey('ctrl', 'v')
            
            # Restore original clipboard content
            time.sleep(0.1)
            pyperclip.copy(original_clipboard)
            
            print(f"✅ Typed (clipboard): {text}")
            
        except Exception as e:
            print(f"❌ Clipboard method error: {e}")
            raise
    
    def type_direct(self, text):
        """Type text directly with proper encoding"""
        try:
            # Add a small delay before typing
            time.sleep(0.2)
            
            # Type the text character by character for better control
            for char in text:
                pyautogui.write(char)
                time.sleep(0.01)  # Small delay between characters
            
            print(f"✅ Typed (direct): {text}")
            
        except Exception as e:
            print(f"❌ Direct typing error: {e}")
            raise
    
    def type_fallback(self, text):
        """Fallback typing method"""
        try:
            # Simple typing with space
            pyautogui.write(text + " ")
            print(f"✅ Typed (fallback): {text}")
            
        except Exception as e:
            print(f"❌ Fallback typing error: {e}")
            print(f"📝 Text was: {text}")
    
    def clear_last_text(self):
        """Clear the last typed text (Ctrl+Z)"""
        try:
            pyautogui.hotkey('ctrl', 'z')
            print("🗑️  Cleared last text")
        except Exception as e:
            print(f"❌ Error clearing text: {e}")
    
    def quit_app(self):
        """Quit the application"""
        print("👋 Quitting Global Voice Typer...")
        self.is_running = False
        self.is_listening = False
        os._exit(0)
    
    def main_loop(self):
        """Main application loop"""
        try:
            while self.is_running:
                time.sleep(0.1)
        except KeyboardInterrupt:
            self.quit_app()

def main():
    """Main function"""
    print("🚀 Starting Global Bangla Voice Typer (Fixed)...")
    print("=" * 50)
    
    # Check if required modules are available
    try:
        import pyautogui
        import keyboard
        import pyperclip
    except ImportError as e:
        print(f"❌ Missing required module: {e}")
        print("Please install: pip install pyautogui keyboard pyperclip")
        return
    
    # Create and run the application
    app = GlobalVoiceTyperFixed()

if __name__ == "__main__":
    main() 