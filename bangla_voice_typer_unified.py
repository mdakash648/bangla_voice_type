#!/usr/bin/env python3
"""
Unified Bangla Voice Typer - All-in-One Application
Combines local voice typing and global voice typing features
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import speech_recognition as sr
import pyttsx3
import pyautogui
import keyboard
import threading
import time
import json
import os
from datetime import datetime
import customtkinter as ctk
from PIL import Image, ImageTk
import numpy as np
import pyperclip

class UnifiedBanglaVoiceTyper:
    def __init__(self):
        # Set appearance mode and color theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Initialize the main window
        self.root = ctk.CTk()
        self.root.title("বাংলা ভয়েস টাইপার - Unified Bangla Voice Typer")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        
        # Initialize speech recognition and text-to-speech
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.tts_engine = pyttsx3.init()
        
        # Configure TTS for Bangla (if available)
        voices = self.tts_engine.getProperty('voices')
        # Try to find a suitable voice for Bangla
        for voice in voices:
            if 'bengali' in voice.name.lower() or 'bangla' in voice.name.lower():
                self.tts_engine.setProperty('voice', voice.id)
                break
        
        # Set speech rate and volume
        self.tts_engine.setProperty('rate', 150)
        self.tts_engine.setProperty('volume', 0.8)
        
        # Application state
        self.is_listening_local = False
        self.is_listening_global = False
        self.is_speaking = False
        self.current_text = ""
        self.settings = self.load_settings()
        
        # Create GUI
        self.create_gui()
        
        # Adjust microphone for ambient noise
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
    
    def create_gui(self):
        """Create the main GUI interface with tabs"""
        # Main frame
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Title
        title_label = ctk.CTkLabel(
            main_frame, 
            text="বাংলা ভয়েস টাইপার - Unified", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=(20, 10))
        
        subtitle_label = ctk.CTkLabel(
            main_frame,
            text="All-in-One Bangla Voice Typing Solution",
            font=ctk.CTkFont(size=16)
        )
        subtitle_label.pack(pady=(0, 20))
        
        # Create tabview
        self.tabview = ctk.CTkTabview(main_frame)
        self.tabview.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Create tabs
        self.tab_local = self.tabview.add("📝 Local Voice Typer")
        self.tab_global = self.tabview.add("🌍 Global Voice Typer")
        self.tab_settings = self.tabview.add("⚙️ Settings")
        
        # Setup each tab
        self.setup_local_tab()
        self.setup_global_tab()
        self.setup_settings_tab()
    
    def setup_local_tab(self):
        """Setup the local voice typing tab"""
        # Control buttons frame
        control_frame = ctk.CTkFrame(self.tab_local)
        control_frame.pack(fill="x", padx=20, pady=10)
        
        # Voice typing controls
        voice_frame = ctk.CTkFrame(control_frame)
        voice_frame.pack(fill="x", padx=10, pady=10)
        
        voice_label = ctk.CTkLabel(voice_frame, text="Local Voice Typing:", font=ctk.CTkFont(size=14, weight="bold"))
        voice_label.pack(pady=5)
        
        button_frame = ctk.CTkFrame(voice_frame)
        button_frame.pack(pady=10)
        
        # Start/Stop listening button
        self.listen_button_local = ctk.CTkButton(
            button_frame,
            text="🎤 শুনতে শুরু করুন",
            command=self.toggle_listening_local,
            width=200,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.listen_button_local.pack(side="left", padx=5)
        
        # Speak button
        self.speak_button = ctk.CTkButton(
            button_frame,
            text="🔊 পড়ুন",
            command=self.speak_text,
            width=150,
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.speak_button.pack(side="left", padx=5)
        
        # Clear button
        self.clear_button = ctk.CTkButton(
            button_frame,
            text="🗑️ মুছুন",
            command=self.clear_text,
            width=100,
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.clear_button.pack(side="left", padx=5)
        
        # File operations frame
        file_frame = ctk.CTkFrame(control_frame)
        file_frame.pack(fill="x", padx=10, pady=10)
        
        file_label = ctk.CTkLabel(file_frame, text="File Operations:", font=ctk.CTkFont(size=14, weight="bold"))
        file_label.pack(pady=5)
        
        file_button_frame = ctk.CTkFrame(file_frame)
        file_button_frame.pack(pady=10)
        
        # Save button
        self.save_button = ctk.CTkButton(
            file_button_frame,
            text="💾 সেভ করুন",
            command=self.save_text,
            width=150,
            height=35,
            font=ctk.CTkFont(size=12)
        )
        self.save_button.pack(side="left", padx=5)
        
        # Load button
        self.load_button = ctk.CTkButton(
            file_button_frame,
            text="📂 লোড করুন",
            command=self.load_text,
            width=150,
            height=35,
            font=ctk.CTkFont(size=12)
        )
        self.load_button.pack(side="left", padx=5)
        
        # Copy button
        self.copy_button = ctk.CTkButton(
            file_button_frame,
            text="📋 কপি করুন",
            command=self.copy_text,
            width=150,
            height=35,
            font=ctk.CTkFont(size=12)
        )
        self.copy_button.pack(side="left", padx=5)
        
        # Text area
        text_frame = ctk.CTkFrame(self.tab_local)
        text_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        text_label = ctk.CTkLabel(text_frame, text="Typed Text:", font=ctk.CTkFont(size=14, weight="bold"))
        text_label.pack(pady=5)
        
        # Create text widget with scrollbar
        self.text_area = ctk.CTkTextbox(
            text_frame,
            font=ctk.CTkFont(size=12),
            wrap="word"
        )
        self.text_area.pack(fill="both", expand=True, padx=10, pady=10)
    
    def setup_global_tab(self):
        """Setup the global voice typing tab"""
        # Status frame
        status_frame = ctk.CTkFrame(self.tab_global)
        status_frame.pack(fill="x", padx=20, pady=20)
        
        # Status label
        self.status_label_global = ctk.CTkLabel(
            status_frame,
            text="⏸️  Ready to listen globally",
            font=ctk.CTkFont(size=16)
        )
        self.status_label_global.pack(pady=20)
        
        # Last recognized text
        self.text_label_global = ctk.CTkLabel(
            status_frame,
            text="",
            font=ctk.CTkFont(size=14),
            wraplength=500
        )
        self.text_label_global.pack(pady=10)
        
        # Method info
        self.method_label_global = ctk.CTkLabel(
            status_frame,
            text="",
            font=ctk.CTkFont(size=12),
            wraplength=500
        )
        self.method_label_global.pack(pady=5)
        
        # Buttons frame
        button_frame = ctk.CTkFrame(self.tab_global)
        button_frame.pack(fill="x", padx=20, pady=20)
        
        # Listen button
        self.listen_button_global = ctk.CTkButton(
            button_frame,
            text="🎤 Start Global Listening",
            command=self.toggle_listening_global,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40
        )
        self.listen_button_global.pack(side="left", padx=10)
        
        # Clear button
        self.clear_button_global = ctk.CTkButton(
            button_frame,
            text="🗑️ Clear Last Text",
            command=self.clear_last_text_global,
            font=ctk.CTkFont(size=14),
            height=40
        )
        self.clear_button_global.pack(side="left", padx=10)
        
        # Instructions frame
        instructions_frame = ctk.CTkFrame(self.tab_global)
        instructions_frame.pack(fill="x", padx=20, pady=20)
        
        instructions_label = ctk.CTkLabel(
            instructions_frame,
            text="🌍 Global Voice Typing Instructions:",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        instructions_label.pack(pady=10)
        
        instructions_text = """
1. Click anywhere you want to type (browser, Word, Excel, etc.)
2. Press Ctrl+Alt+V or click "Start Global Listening"
3. Speak your Bangla text clearly
4. Text will be typed automatically at cursor position
5. Press Ctrl+Alt+V again to stop listening

Keyboard Shortcuts:
• Ctrl+Alt+V: Start/Stop Global Listening
• Ctrl+Alt+C: Clear last typed text
• Ctrl+Alt+Q: Quit Application

Supported Applications:
• Web Browsers (Chrome, Firefox, Edge)
• Microsoft Office (Word, Excel, PowerPoint)
• Text Editors (Notepad, VS Code)
• Email Clients (Outlook, Gmail)
• Social Media (Facebook, Twitter)
• Any text input field
        """
        
        instructions_textbox = ctk.CTkTextbox(
            instructions_frame,
            font=ctk.CTkFont(size=12),
            height=200
        )
        instructions_textbox.pack(fill="x", padx=10, pady=10)
        instructions_textbox.insert("1.0", instructions_text)
        instructions_textbox.configure(state="disabled")
    
    def setup_settings_tab(self):
        """Setup the settings tab"""
        # Settings frame
        settings_frame = ctk.CTkFrame(self.tab_settings)
        settings_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Speech settings
        speech_frame = ctk.CTkFrame(settings_frame)
        speech_frame.pack(fill="x", padx=10, pady=10)
        
        speech_label = ctk.CTkLabel(speech_frame, text="Speech Settings:", font=ctk.CTkFont(size=14, weight="bold"))
        speech_label.pack(pady=5)
        
        # Speech rate
        rate_frame = ctk.CTkFrame(speech_frame)
        rate_frame.pack(fill="x", padx=10, pady=5)
        
        rate_label = ctk.CTkLabel(rate_frame, text="Speech Rate:", font=ctk.CTkFont(size=12))
        rate_label.pack(side="left", padx=10)
        
        self.rate_slider = ctk.CTkSlider(
            rate_frame,
            from_=50,
            to=300,
            number_of_steps=25,
            command=self.update_speech_rate
        )
        self.rate_slider.pack(side="left", padx=10, fill="x", expand=True)
        self.rate_slider.set(self.settings.get('speech_rate', 150))
        
        self.rate_value_label = ctk.CTkLabel(rate_frame, text=f"{int(self.rate_slider.get())}")
        self.rate_value_label.pack(side="right", padx=10)
        
        # Volume
        volume_frame = ctk.CTkFrame(speech_frame)
        volume_frame.pack(fill="x", padx=10, pady=5)
        
        volume_label = ctk.CTkLabel(volume_frame, text="Volume:", font=ctk.CTkFont(size=12))
        volume_label.pack(side="left", padx=10)
        
        self.volume_slider = ctk.CTkSlider(
            volume_frame,
            from_=0.0,
            to=1.0,
            number_of_steps=10,
            command=self.update_volume
        )
        self.volume_slider.pack(side="left", padx=10, fill="x", expand=True)
        self.volume_slider.set(self.settings.get('volume', 0.8))
        
        self.volume_value_label = ctk.CTkLabel(volume_frame, text=f"{self.volume_slider.get():.1f}")
        self.volume_value_label.pack(side="right", padx=10)
        
        # Save settings button
        save_settings_button = ctk.CTkButton(
            settings_frame,
            text="💾 Save Settings",
            command=self.save_settings,
            font=ctk.CTkFont(size=14, weight="bold"),
            height=40
        )
        save_settings_button.pack(pady=20)
        
        # About frame
        about_frame = ctk.CTkFrame(settings_frame)
        about_frame.pack(fill="x", padx=10, pady=10)
        
        about_label = ctk.CTkLabel(about_frame, text="About:", font=ctk.CTkFont(size=14, weight="bold"))
        about_label.pack(pady=5)
        
        about_text = """
Unified Bangla Voice Typer v2.0

Features:
• Local Voice Typing with Text-to-Speech
• Global Voice Typing for any application
• File operations (Save, Load, Copy)
• Customizable speech settings
• Modern dark theme interface
• Keyboard shortcuts support

Requirements:
• Python 3.7+
• Microphone
• Internet connection (for speech recognition)
• Windows 10/11

Made with ❤️ for Bangla language support
        """
        
        about_textbox = ctk.CTkTextbox(
            about_frame,
            font=ctk.CTkFont(size=12),
            height=200
        )
        about_textbox.pack(fill="x", padx=10, pady=10)
        about_textbox.insert("1.0", about_text)
        about_textbox.configure(state="disabled")
    
    def toggle_listening_local(self):
        """Toggle local voice listening"""
        if not self.is_listening_local:
            self.start_listening_local()
        else:
            self.stop_listening_local()
    
    def start_listening_local(self):
        """Start local voice listening"""
        self.is_listening_local = True
        self.listen_button_local.configure(text="🛑 শুনা বন্ধ করুন")
        
        # Start listening in a separate thread
        threading.Thread(target=self.listen_loop_local, daemon=True).start()
    
    def stop_listening_local(self):
        """Stop local voice listening"""
        self.is_listening_local = False
        self.listen_button_local.configure(text="🎤 শুনতে শুরু করুন")
    
    def listen_loop_local(self):
        """Local listening loop"""
        while self.is_listening_local:
            try:
                with self.microphone as source:
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=10)
                    self.process_audio_local(audio)
            except sr.WaitTimeoutError:
                continue
            except Exception as e:
                print(f"Error in local listening: {e}")
                break
    
    def process_audio_local(self, audio):
        """Process audio for local typing"""
        try:
            text = self.recognizer.recognize_google(audio, language='bn-BD')
            if text:
                self.current_text += text + " "
                self.text_area.insert("end", text + " ")
                self.text_area.see("end")
                print(f"Recognized (local): {text}")
        except sr.UnknownValueError:
            print("Could not understand audio")
        except sr.RequestError as e:
            print(f"Could not request results: {e}")
    
    def toggle_listening_global(self):
        """Toggle global voice listening"""
        if not self.is_listening_global:
            self.start_listening_global()
        else:
            self.stop_listening_global()
    
    def start_listening_global(self):
        """Start global voice listening"""
        self.is_listening_global = True
        self.listen_button_global.configure(text="🛑 Stop Global Listening")
        self.status_label_global.configure(text="🎤 Listening globally... (Speak now)")
        
        # Start listening in a separate thread
        threading.Thread(target=self.listen_loop_global, daemon=True).start()
    
    def stop_listening_global(self):
        """Stop global voice listening"""
        self.is_listening_global = False
        self.listen_button_global.configure(text="🎤 Start Global Listening")
        self.status_label_global.configure(text="⏸️  Ready to listen globally")
    
    def listen_loop_global(self):
        """Global listening loop"""
        while self.is_listening_global:
            try:
                with self.microphone as source:
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=10)
                    self.process_audio_global(audio)
            except sr.WaitTimeoutError:
                continue
            except Exception as e:
                print(f"Error in global listening: {e}")
                break
    
    def process_audio_global(self, audio):
        """Process audio for global typing"""
        try:
            text = self.recognizer.recognize_google(audio, language='bn-BD')
            if text:
                self.text_label_global.configure(text=f"Last typed: {text}")
                self.type_text_improved(text)
                print(f"Recognized (global): {text}")
        except sr.UnknownValueError:
            print("Could not understand audio")
        except sr.RequestError as e:
            print(f"Could not request results: {e}")
    
    def type_text_improved(self, text):
        """Type text using multiple methods for better reliability"""
        try:
            # Method 1: Clipboard method (most reliable)
            print("📋 Using clipboard method...")
            self.type_with_clipboard(text)
            self.method_label_global.configure(text="✅ Typed (clipboard): " + text)
            print(f"✅ Typed (clipboard): {text}")
        except Exception as e:
            try:
                # Method 2: Direct typing
                print("⌨️ Using direct typing method...")
                self.type_direct(text)
                self.method_label_global.configure(text="✅ Typed (direct): " + text)
                print(f"✅ Typed (direct): {text}")
            except Exception as e2:
                try:
                    # Method 3: Simple typing
                    print("⌨️ Using simple typing method...")
                    self.type_fallback(text)
                    self.method_label_global.configure(text="✅ Typed (simple): " + text)
                    print(f"✅ Typed (simple): {text}")
                except Exception as e3:
                    print(f"❌ All typing methods failed: {e3}")
                    self.method_label_global.configure(text="❌ Typing failed")
    
    def type_with_clipboard(self, text):
        """Type text using clipboard method"""
        pyperclip.copy(text)
        time.sleep(0.1)
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(0.1)
    
    def type_direct(self, text):
        """Type text directly character by character"""
        for char in text:
            pyautogui.write(char)
            time.sleep(0.01)
    
    def type_fallback(self, text):
        """Fallback typing method"""
        pyautogui.write(text + " ")
    
    def clear_last_text_global(self):
        """Clear last typed text globally"""
        try:
            pyautogui.hotkey('ctrl', 'z')
            self.text_label_global.configure(text="")
            self.method_label_global.configure(text="🗑️ Last text cleared")
            print("🗑️ Last text cleared")
        except Exception as e:
            print(f"Error clearing text: {e}")
    
    def speak_text(self):
        """Speak the text in the text area"""
        if self.is_speaking:
            return
        
        text = self.text_area.get("1.0", "end-1c")
        if not text.strip():
            messagebox.showwarning("Warning", "No text to speak!")
            return
        
        def speak():
            self.is_speaking = True
            try:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
            except Exception as e:
                print(f"Error speaking text: {e}")
            finally:
                self.is_speaking = False
        
        threading.Thread(target=speak, daemon=True).start()
    
    def clear_text(self):
        """Clear the text area"""
        self.text_area.delete("1.0", "end")
        self.current_text = ""
    
    def save_text(self):
        """Save text to file"""
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
            if filename:
                text = self.text_area.get("1.0", "end-1c")
                with open(filename, 'w', encoding='utf-8') as file:
                    file.write(text)
                messagebox.showinfo("Success", f"Text saved to {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Error saving file: {e}")
    
    def load_text(self):
        """Load text from file"""
        try:
            filename = filedialog.askopenfilename(
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
            if filename:
                with open(filename, 'r', encoding='utf-8') as file:
                    text = file.read()
                self.text_area.delete("1.0", "end")
                self.text_area.insert("1.0", text)
                self.current_text = text
                messagebox.showinfo("Success", f"Text loaded from {filename}")
        except Exception as e:
            messagebox.showerror("Error", f"Error loading file: {e}")
    
    def copy_text(self):
        """Copy text to clipboard"""
        try:
            text = self.text_area.get("1.0", "end-1c")
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            messagebox.showinfo("Success", "Text copied to clipboard!")
        except Exception as e:
            messagebox.showerror("Error", f"Error copying text: {e}")
    
    def update_speech_rate(self, value):
        """Update speech rate"""
        rate = int(value)
        self.tts_engine.setProperty('rate', rate)
        self.rate_value_label.configure(text=str(rate))
        self.settings['speech_rate'] = rate
    
    def update_volume(self, value):
        """Update volume"""
        volume = float(value)
        self.tts_engine.setProperty('volume', volume)
        self.volume_value_label.configure(text=f"{volume:.1f}")
        self.settings['volume'] = volume
    
    def save_settings(self):
        """Save settings to file"""
        try:
            with open('settings.json', 'w', encoding='utf-8') as file:
                json.dump(self.settings, file, indent=2)
            messagebox.showinfo("Success", "Settings saved successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Error saving settings: {e}")
    
    def load_settings(self):
        """Load settings from file"""
        try:
            if os.path.exists('settings.json'):
                with open('settings.json', 'r', encoding='utf-8') as file:
                    return json.load(file)
        except Exception as e:
            print(f"Error loading settings: {e}")
        return {'speech_rate': 150, 'volume': 0.8}
    
    def run(self):
        """Run the application"""
        self.root.mainloop()

def main():
    """Main function"""
    app = UnifiedBanglaVoiceTyper()
    app.run()

if __name__ == "__main__":
    main() 