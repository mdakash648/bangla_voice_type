import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import speech_recognition as sr
import pyttsx3
import threading
import time
import json
import os
from datetime import datetime
import customtkinter as ctk
from PIL import Image, ImageTk
import numpy as np

class BanglaVoiceTyper:
    def __init__(self):
        # Set appearance mode and color theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Initialize the main window
        self.root = ctk.CTk()
        self.root.title("বাংলা ভয়েস টাইপার - Bangla Voice Typer")
        self.root.geometry("1000x700")
        self.root.minsize(800, 600)
        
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
        self.is_listening = False
        self.is_speaking = False
        self.current_text = ""
        self.settings = self.load_settings()
        
        # Create GUI
        self.create_gui()
        
        # Adjust microphone for ambient noise
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
    
    def create_gui(self):
        """Create the main GUI interface"""
        # Main frame
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Title
        title_label = ctk.CTkLabel(
            main_frame, 
            text="বাংলা ভয়েস টাইপার", 
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=(20, 10))
        
        subtitle_label = ctk.CTkLabel(
            main_frame,
            text="Bangla Voice Typer",
            font=ctk.CTkFont(size=16)
        )
        subtitle_label.pack(pady=(0, 20))
        
        # Control buttons frame
        control_frame = ctk.CTkFrame(main_frame)
        control_frame.pack(fill="x", padx=20, pady=10)
        
        # Voice typing controls
        voice_frame = ctk.CTkFrame(control_frame)
        voice_frame.pack(fill="x", padx=10, pady=10)
        
        voice_label = ctk.CTkLabel(voice_frame, text="ভয়েস টাইপিং:", font=ctk.CTkFont(size=14, weight="bold"))
        voice_label.pack(pady=5)
        
        button_frame = ctk.CTkFrame(voice_frame)
        button_frame.pack(pady=10)
        
        # Start/Stop listening button
        self.listen_button = ctk.CTkButton(
            button_frame,
            text="🎤 শুনতে শুরু করুন",
            command=self.toggle_listening,
            width=200,
            height=40,
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.listen_button.pack(side="left", padx=5)
        
        # Clear text button
        self.clear_button = ctk.CTkButton(
            button_frame,
            text="🗑️ টেক্সট মুছুন",
            command=self.clear_text,
            width=150,
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.clear_button.pack(side="left", padx=5)
        
        # Text-to-Speech button
        self.speak_button = ctk.CTkButton(
            button_frame,
            text="🔊 পড়ুন",
            command=self.speak_text,
            width=120,
            height=40,
            font=ctk.CTkFont(size=14)
        )
        self.speak_button.pack(side="left", padx=5)
        
        # Status label
        self.status_label = ctk.CTkLabel(
            voice_frame,
            text="প্রস্তুত - Ready",
            font=ctk.CTkFont(size=12)
        )
        self.status_label.pack(pady=5)
        
        # Text area frame
        text_frame = ctk.CTkFrame(main_frame)
        text_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        text_label = ctk.CTkLabel(text_frame, text="টেক্সট:", font=ctk.CTkFont(size=14, weight="bold"))
        text_label.pack(anchor="w", padx=10, pady=(10, 5))
        
        # Main text area
        self.text_area = ctk.CTkTextbox(
            text_frame,
            font=ctk.CTkFont(size=14),
            wrap="word"
        )
        self.text_area.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        # File operations frame
        file_frame = ctk.CTkFrame(main_frame)
        file_frame.pack(fill="x", padx=20, pady=10)
        
        file_label = ctk.CTkLabel(file_frame, text="ফাইল অপারেশন:", font=ctk.CTkFont(size=14, weight="bold"))
        file_label.pack(pady=5)
        
        file_button_frame = ctk.CTkFrame(file_frame)
        file_button_frame.pack(pady=10)
        
        # Save button
        self.save_button = ctk.CTkButton(
            file_button_frame,
            text="💾 সেভ করুন",
            command=self.save_text,
            width=120,
            height=35,
            font=ctk.CTkFont(size=12)
        )
        self.save_button.pack(side="left", padx=5)
        
        # Load button
        self.load_button = ctk.CTkButton(
            file_button_frame,
            text="📂 লোড করুন",
            command=self.load_text,
            width=120,
            height=35,
            font=ctk.CTkFont(size=12)
        )
        self.load_button.pack(side="left", padx=5)
        
        # Copy button
        self.copy_button = ctk.CTkButton(
            file_button_frame,
            text="📋 কপি করুন",
            command=self.copy_text,
            width=120,
            height=35,
            font=ctk.CTkFont(size=12)
        )
        self.copy_button.pack(side="left", padx=5)
        
        # Settings button
        self.settings_button = ctk.CTkButton(
            file_button_frame,
            text="⚙️ সেটিংস",
            command=self.open_settings,
            width=120,
            height=35,
            font=ctk.CTkFont(size=12)
        )
        self.settings_button.pack(side="left", padx=5)
        
        # Footer
        footer_label = ctk.CTkLabel(
            main_frame,
            text="বাংলা ভয়েস টাইপার - আপনার কণ্ঠস্বরকে টেক্সটে রূপান্তর করুন",
            font=ctk.CTkFont(size=10)
        )
        footer_label.pack(pady=10)
    
    def toggle_listening(self):
        """Toggle voice listening on/off"""
        if not self.is_listening:
            self.start_listening()
        else:
            self.stop_listening()
    
    def start_listening(self):
        """Start listening for voice input"""
        self.is_listening = True
        self.listen_button.configure(text="🛑 শুনা বন্ধ করুন")
        self.status_label.configure(text="শুনছি... - Listening...")
        
        # Start listening in a separate thread
        threading.Thread(target=self.listen_loop, daemon=True).start()
    
    def stop_listening(self):
        """Stop listening for voice input"""
        self.is_listening = False
        self.listen_button.configure(text="🎤 শুনতে শুরু করুন")
        self.status_label.configure(text="প্রস্তুত - Ready")
    
    def listen_loop(self):
        """Continuous listening loop"""
        while self.is_listening:
            try:
                with self.microphone as source:
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=10)
                
                if self.is_listening:  # Check again in case stopped during listening
                    self.process_audio(audio)
                    
            except sr.WaitTimeoutError:
                continue
            except Exception as e:
                print(f"Error in listening: {e}")
                continue
    
    def process_audio(self, audio):
        """Process the captured audio"""
        try:
            self.status_label.configure(text="প্রক্রিয়াকরণ... - Processing...")
            
            # Try to recognize speech
            text = self.recognizer.recognize_google(
                audio, 
                language='bn-BD'  # Bangla (Bangladesh)
            )
            
            if text:
                self.current_text += text + " "
                self.text_area.insert("end", text + " ")
                self.text_area.see("end")
                self.status_label.configure(text=f"শোনা হয়েছে: {text}")
                
                # Auto-scroll to bottom
                self.text_area.see("end")
                
        except sr.UnknownValueError:
            self.status_label.configure(text="কিছু শোনা যায়নি - Nothing heard")
        except sr.RequestError as e:
            self.status_label.configure(text=f"ইন্টারনেট সংযোগ প্রয়োজন - Internet required")
        except Exception as e:
            self.status_label.configure(text=f"ত্রুটি: {str(e)}")
    
    def speak_text(self):
        """Convert text to speech"""
        if self.is_speaking:
            return
            
        text = self.text_area.get("1.0", "end-1c").strip()
        if not text:
            messagebox.showwarning("সতর্কতা", "কোন টেক্সট নেই - No text to speak")
            return
        
        self.is_speaking = True
        self.speak_button.configure(text="🛑 বন্ধ করুন")
        
        def speak():
            try:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
            except Exception as e:
                print(f"TTS Error: {e}")
            finally:
                self.is_speaking = False
                self.speak_button.configure(text="🔊 পড়ুন")
        
        threading.Thread(target=speak, daemon=True).start()
    
    def clear_text(self):
        """Clear the text area"""
        if messagebox.askyesno("নিশ্চিত করুন", "সব টেক্সট মুছে ফেলতে চান?"):
            self.text_area.delete("1.0", "end")
            self.current_text = ""
    
    def save_text(self):
        """Save text to file"""
        text = self.text_area.get("1.0", "end-1c")
        if not text.strip():
            messagebox.showwarning("সতর্কতা", "কোন টেক্সট নেই - No text to save")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="টেক্সট সেভ করুন"
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(text)
                messagebox.showinfo("সফল", f"ফাইল সেভ হয়েছে: {filename}")
            except Exception as e:
                messagebox.showerror("ত্রুটি", f"ফাইল সেভ করতে পারেননি: {str(e)}")
    
    def load_text(self):
        """Load text from file"""
        filename = filedialog.askopenfilename(
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            title="টেক্সট লোড করুন"
        )
        
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    text = f.read()
                self.text_area.delete("1.0", "end")
                self.text_area.insert("1.0", text)
                messagebox.showinfo("সফল", f"ফাইল লোড হয়েছে: {filename}")
            except Exception as e:
                messagebox.showerror("ত্রুটি", f"ফাইল লোড করতে পারেননি: {str(e)}")
    
    def copy_text(self):
        """Copy text to clipboard"""
        text = self.text_area.get("1.0", "end-1c")
        if text.strip():
            self.root.clipboard_clear()
            self.root.clipboard_append(text)
            messagebox.showinfo("সফল", "টেক্সট কপি হয়েছে - Text copied")
        else:
            messagebox.showwarning("সতর্কতা", "কোন টেক্সট নেই - No text to copy")
    
    def open_settings(self):
        """Open settings window"""
        settings_window = ctk.CTkToplevel(self.root)
        settings_window.title("সেটিংস - Settings")
        settings_window.geometry("400x300")
        settings_window.transient(self.root)
        settings_window.grab_set()
        
        # Settings content
        settings_frame = ctk.CTkFrame(settings_window)
        settings_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        title_label = ctk.CTkLabel(settings_frame, text="সেটিংস", font=ctk.CTkFont(size=18, weight="bold"))
        title_label.pack(pady=10)
        
        # Speech rate setting
        rate_frame = ctk.CTkFrame(settings_frame)
        rate_frame.pack(fill="x", padx=10, pady=5)
        
        rate_label = ctk.CTkLabel(rate_frame, text="বক্তৃতার গতি:", font=ctk.CTkFont(size=12))
        rate_label.pack(anchor="w", padx=10, pady=5)
        
        rate_slider = ctk.CTkSlider(
            rate_frame,
            from_=50,
            to=300,
            number_of_steps=25,
            command=lambda value: self.tts_engine.setProperty('rate', int(value))
        )
        rate_slider.pack(fill="x", padx=10, pady=5)
        rate_slider.set(150)  # Default rate
        
        # Volume setting
        volume_frame = ctk.CTkFrame(settings_frame)
        volume_frame.pack(fill="x", padx=10, pady=5)
        
        volume_label = ctk.CTkLabel(volume_frame, text="ভলিউম:", font=ctk.CTkFont(size=12))
        volume_label.pack(anchor="w", padx=10, pady=5)
        
        volume_slider = ctk.CTkSlider(
            volume_frame,
            from_=0.0,
            to=1.0,
            number_of_steps=10,
            command=lambda value: self.tts_engine.setProperty('volume', value)
        )
        volume_slider.pack(fill="x", padx=10, pady=5)
        volume_slider.set(0.8)  # Default volume
        
        # Close button
        close_button = ctk.CTkButton(
            settings_frame,
            text="বন্ধ করুন",
            command=settings_window.destroy,
            width=100
        )
        close_button.pack(pady=20)
    
    def load_settings(self):
        """Load application settings"""
        try:
            if os.path.exists('settings.json'):
                with open('settings.json', 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading settings: {e}")
        
        return {
            'speech_rate': 150,
            'volume': 0.8,
            'language': 'bn-BD'
        }
    
    def save_settings(self):
        """Save application settings"""
        try:
            with open('settings.json', 'w', encoding='utf-8') as f:
                json.dump(self.settings, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Error saving settings: {e}")
    
    def run(self):
        """Start the application"""
        self.root.mainloop()
        self.save_settings()

def main():
    """Main function"""
    app = BanglaVoiceTyper()
    app.run()

if __name__ == "__main__":
    main() 