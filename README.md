# বাংলা ভয়েস টাইপার - Bangla Voice Typer

A modern voice typing application for Bangla language with a beautiful GUI interface. Convert your voice to text in real-time using advanced speech recognition technology.

## 🌟 Features

- **Real-time Voice Recognition**: Convert Bangla speech to text instantly
- **Text-to-Speech**: Listen to your typed text in Bangla
- **Modern Dark UI**: Beautiful and intuitive interface
- **File Operations**: Save, load, and copy text easily
- **Customizable Settings**: Adjust speech rate and volume
- **Bilingual Interface**: Both Bangla and English labels
- **Auto-scroll**: Automatically scrolls to show new text
- **Clipboard Support**: Copy text to clipboard with one click

## 📋 Requirements

- Windows 10/11
- Python 3.7 or higher
- Microphone (built-in or external)
- Internet connection (for speech recognition)

## 🚀 Installation

### Step 1: Install Python
Make sure you have Python 3.7+ installed on your system. Download from [python.org](https://python.org)

### Step 2: Install Dependencies
Open Command Prompt or PowerShell in the project directory and run:

```bash
pip install -r requirements.txt
```

### Step 3: Install PyAudio (if needed)
If you encounter issues with PyAudio, install it manually:

```bash
pip install pipwin
pipwin install pyaudio
```

Or download the appropriate wheel file from [here](https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio)

## 🎯 Usage

### Starting the Application
```bash
python bangla_voice_typer.py
```

### How to Use

1. **Start Voice Typing**:
   - Click the "🎤 শুনতে শুরু করুন" (Start Listening) button
   - Speak clearly in Bangla
   - The text will appear in the text area automatically

2. **Stop Voice Typing**:
   - Click the "🛑 শুনা বন্ধ করুন" (Stop Listening) button

3. **Text-to-Speech**:
   - Type or speak text
   - Click "🔊 পড়ুন" (Read) to hear the text

4. **File Operations**:
   - **Save**: Click "💾 সেভ করুন" to save text to file
   - **Load**: Click "📂 লোড করুন" to load text from file
   - **Copy**: Click "📋 কপি করুন" to copy text to clipboard

5. **Settings**:
   - Click "⚙️ সেটিংস" to adjust speech rate and volume

## 🎨 Interface Features

- **Dark Theme**: Easy on the eyes
- **Responsive Design**: Adapts to window size
- **Bilingual Labels**: Both Bangla and English
- **Status Indicators**: Real-time feedback
- **Modern Buttons**: Clear and intuitive controls

## 🔧 Troubleshooting

### Common Issues

1. **Microphone not working**:
   - Check microphone permissions in Windows
   - Ensure microphone is set as default device
   - Test microphone in Windows Sound settings

2. **Speech recognition not working**:
   - Check internet connection
   - Ensure you're speaking clearly in Bangla
   - Try adjusting microphone volume

3. **PyAudio installation issues**:
   - Use `pipwin install pyaudio` instead of `pip install pyaudio`
   - Download wheel file manually for your Python version

4. **Text-to-Speech not working**:
   - Check Windows text-to-speech settings
   - Install Bangla language pack in Windows

### Performance Tips

- Speak clearly and at a moderate pace
- Minimize background noise
- Use a good quality microphone
- Ensure stable internet connection

## 📁 Project Structure

```
BanglaVoiceType/
├── bangla_voice_typer.py    # Main application
├── requirements.txt          # Python dependencies
├── README.md               # This file
└── settings.json           # User settings (created automatically)
```

## 🛠️ Technical Details

- **Speech Recognition**: Google Speech Recognition API
- **Text-to-Speech**: pyttsx3 with Windows SAPI
- **GUI Framework**: CustomTkinter (modern tkinter)
- **Language**: Bangla (bn-BD)
- **Encoding**: UTF-8 for proper Bangla support

## 🤝 Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Improving the UI/UX
- Adding more language support

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Google Speech Recognition API
- CustomTkinter for the beautiful UI
- Python community for excellent libraries

## 📞 Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Ensure all dependencies are installed correctly
3. Verify your microphone and internet connection

---

**বাংলা ভয়েস টাইপার** - আপনার কণ্ঠস্বরকে টেক্সটে রূপান্তর করুন
*Bangla Voice Typer* - Transform your voice into text 