#!/usr/bin/env python3
"""
Global Bangla Voice Typer with GUI - Fixed Version
Types voice input anywhere the cursor is positioned
"""

import speech_recognition as sr
import pyautogui
import keyboard
import threading
import time
import customtkinter as ctk
from tkinter import messagebox
import os
import pyperclip

class GlobalVoiceTyperGUIFixed:
    def __init__(self):
        # Initialize speech recognition
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.is_listening = False
        self.is_running = True
        
        # Adjust for ambient noise
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
        
        # Setup GUI
        self.setup_gui()
        
        # Setup keyboard shortcuts
        self.setup_shortcuts()
        
        # Start the main loop
        self.root.mainloop()
    
    def setup_gui(self):
        """Setup the GUI"""
        self.root = ctk.CTk()
        self.root.title("🌍 Global Bangla Voice Typer (Fixed)")
        self.root.geometry("450x350")
        self.root.resizable(False, False)
        
        # Configure grid
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_rowconfigure(1, weight=1)
        
        # Title
        title_label = ctk.CTkLabel(
            self.root, 
            text="🌍 Global Bangla Voice Typer (Fixed)",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title_label.grid(row=0, column=0, pady=20)
        
        # Status frame
        status_frame = ctk.CTkFrame(self.root)
        status_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        status_frame.grid_columnconfigure(0, weight=1)
        
        # Status label
        self.status_label = ctk.CTkLabel(
            status_frame,
            text="⏸️  Ready to listen",
            font=ctk.CTkFont(size=16)
        )
        self.status_label.grid(row=0, column=0, pady=20)
        
        # Last recognized text
        self.text_label = ctk.CTkLabel(
            status_frame,
            text="",
            font=ctk.CTkFont(size=14),
            wraplength=400
        )
        self.text_label.grid(row=1, column=0, pady=10)
        
        # Method info
        self.method_label = ctk.CTkLabel(
            status_frame,
            text="",
            font=ctk.CTkFont(size=12),
            wraplength=400
        )
        self.method_label.grid(row=2, column=0, pady=5)
        
        # Buttons frame
        button_frame = ctk.CTkFrame(self.root)
        button_frame.grid(row=2, column=0, padx=20, pady=20, sticky="ew")
        button_frame.grid_columnconfigure((0, 1), weight=1)
        
        # Listen button
        self.listen_button = ctk.CTkButton(
            button_frame,
            text="🎤 Start Listening",
            command=self.toggle_listening,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40
        )
        self.listen_button.grid(row=0, column=0, padx=10, pady=10, sticky="ew")
        
        # Clear button
        self.clear_button = ctk.CTkButton(
            button_frame,
            text="🗑️  Clear Last Text",
            command=self.clear_last_text,
            font=ctk.CTkFont(size=14),
            height=40
        )
        self.clear_button.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        
        # Instructions
        instructions = ctk.CTkLabel(
            self.root,
            text="💡 Click anywhere you want to type, then press the button or Ctrl+Alt+V",
            font=ctk.CTkFont(size=12),
            wraplength=400
        )
        instructions.grid(row=3, column=0, pady=10)
        
        # Fixed info
        fixed_info = ctk.CTkLabel(
            self.root,
            text="🔧 Fixed: Now properly types Bangla text using clipboard method!",
            font=ctk.CTkFont(size=11, weight="bold"),
            wraplength=400
        )
        fixed_info.grid(row=4, column=0, pady=5)
        
        # Keyboard shortcuts info
        shortcuts = ctk.CTkLabel(
            self.root,
            text="⌨️  Shortcuts: Ctrl+Alt+V (Listen) | Ctrl+Alt+C (Clear) | Ctrl+Alt+Q (Quit)",
            font=ctk.CTkFont(size=10),
            wraplength=400
        )
        shortcuts.grid(row=5, column=0, pady=5)
    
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
            self.status_label.configure(text="🎤 Listening... (Speak now)")
            self.listen_button.configure(text="⏸️  Stop Listening")
            
            # Start listening in a separate thread
            threading.Thread(target=self.listen_loop, daemon=True).start()
    
    def stop_listening(self):
        """Stop listening for voice input"""
        self.is_listening = False
        self.status_label.configure(text="⏸️  Ready to listen")
        self.listen_button.configure(text="🎤 Start Listening")
    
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
                    self.root.after(0, lambda: self.status_label.configure(text="❓ Could not understand audio"))
            except sr.RequestError as e:
                self.root.after(0, lambda: self.status_label.configure(text=f"❌ Error: {e}"))
                break
            except Exception as e:
                self.root.after(0, lambda: self.status_label.configure(text=f"❌ Error: {e}"))
                break
    
    def process_audio(self, audio):
        """Process the captured audio"""
        try:
            # Recognize speech using Google Speech Recognition
            text = self.recognizer.recognize_google(audio, language='bn-BD')
            
            if text and text.strip():
                self.root.after(0, lambda: self.status_label.configure(text=f"🎯 Recognized: {text}"))
                self.root.after(0, lambda: self.text_label.configure(text=f"Last typed: {text}"))
                self.type_text_improved(text)
                
        except sr.UnknownValueError:
            self.root.after(0, lambda: self.status_label.configure(text="❓ Could not understand audio"))
        except sr.RequestError as e:
            self.root.after(0, lambda: self.status_label.configure(text=f"❌ Error: {e}"))
    
    def type_text_improved(self, text):
        """Type the recognized text at current cursor position using improved method"""
        try:
            # Method 1: Try clipboard method first (most reliable for Bangla)
            self.root.after(0, lambda: self.method_label.configure(text="📋 Using clipboard method..."))
            self.type_with_clipboard(text)
            
        except Exception as e:
            self.root.after(0, lambda: self.method_label.configure(text=f"❌ Clipboard failed: {e}"))
            try:
                # Method 2: Try direct typing with encoding
                self.root.after(0, lambda: self.method_label.configure(text="⌨️  Using direct typing method..."))
                self.type_direct(text)
            except Exception as e2:
                self.root.after(0, lambda: self.method_label.configure(text=f"❌ Direct typing failed: {e2}"))
                # Method 3: Fallback to basic typing
                self.root.after(0, lambda: self.method_label.configure(text="🔄 Using fallback method..."))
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
            
            self.root.after(0, lambda: self.status_label.configure(text=f"✅ Typed (clipboard): {text}"))
            self.root.after(0, lambda: self.method_label.configure(text="✅ Successfully typed using clipboard method"))
            
        except Exception as e:
            self.root.after(0, lambda: self.method_label.configure(text=f"❌ Clipboard method error: {e}"))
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
            
            self.root.after(0, lambda: self.status_label.configure(text=f"✅ Typed (direct): {text}"))
            self.root.after(0, lambda: self.method_label.configure(text="✅ Successfully typed using direct method"))
            
        except Exception as e:
            self.root.after(0, lambda: self.method_label.configure(text=f"❌ Direct typing error: {e}"))
            raise
    
    def type_fallback(self, text):
        """Fallback typing method"""
        try:
            # Simple typing with space
            pyautogui.write(text + " ")
            
            self.root.after(0, lambda: self.status_label.configure(text=f"✅ Typed (fallback): {text}"))
            self.root.after(0, lambda: self.method_label.configure(text="✅ Successfully typed using fallback method"))
            
        except Exception as e:
            self.root.after(0, lambda: self.method_label.configure(text=f"❌ Fallback typing error: {e}"))
            self.root.after(0, lambda: self.text_label.configure(text=f"📝 Text was: {text}"))
    
    def clear_last_text(self):
        """Clear the last typed text (Ctrl+Z)"""
        try:
            pyautogui.hotkey('ctrl', 'z')
            self.status_label.configure(text="🗑️  Cleared last text")
        except Exception as e:
            self.status_label.configure(text=f"❌ Error clearing: {e}")
    
    def quit_app(self):
        """Quit the application"""
        self.is_running = False
        self.is_listening = False
        self.root.quit()
        os._exit(0)

def main():
    """Main function"""
    print("🚀 Starting Global Bangla Voice Typer with GUI (Fixed)...")
    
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
    app = GlobalVoiceTyperGUIFixed()

if __name__ == "__main__":
    main() 