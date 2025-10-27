# 🔮 Genie - AI Assistant

A modern, intelligent voice and text assistant built with Flask and Ollama (Llama 3), featuring a beautiful web interface, comprehensive chatbot capabilities, and full mobile support.

## 📚 Core Libraries & Technologies

### Backend
- **Flask** (2.3.3): Web framework for serving the application
- **Ollama**: Local LLM server running Llama 3 for intelligent responses
- **pyttsx3** (2.90): Text-to-speech engine for voice responses
- **SpeechRecognition** (3.10.0): Voice command processing
- **pywhatkit** (5.4): YouTube integration and web automation
- **wikipedia** (1.4.0): Wikipedia article lookup and summaries
- **requests** (2.31.0): HTTP client for Ollama API communication

### Frontend
- **Web Speech API**: Browser-based speech recognition and synthesis
- **Fetch API**: Asynchronous HTTP requests to backend
- **CSS Grid/Flexbox**: Responsive layout and mobile optimization
- **FontAwesome**: Icons for improved UI/UX
- **LocalStorage**: Theme persistence and settings

## ✨ Features

### 🎯 Core Capabilities
- **Voice Commands**: Browser-based speech recognition with wake word detection ("Okay")
- **Text Interface**: Modern, responsive web-based chat interface with real-time responses
- **Smart Tasks**: Time telling (including relative time like "in 1 hour"), web search, Wikipedia lookup, YouTube playback
- **Local LLM**: Integrated Ollama/Llama 3 for intelligent responses with customizable personality
- **App Control**: Open system applications (Notepad, Calculator) with proper permissions
- **Website Access**: Quick access to YouTube, WhatsApp, Instagram, GitHub, Google, Facebook
- **Conversational AI**: Full chatbot with jokes, greetings, natural conversation, and graceful fallback to LLM
- **Dual TTS**: Server-side (pyttsx3) and client-side (Web Speech API) text-to-speech capabilities

### 🤖 AI Chatbot Features
- **Natural Conversation**: Greetings, farewells, and emotional responses
- **Entertainment**: Joke telling, music suggestions, boredom relief
- **Help & Support**: Comprehensive help system and guidance
- **Personal Questions**: Name, age, capabilities, and self-description
- **Context Awareness**: Intelligent responses based on conversation flow

## 📁 Project Structure

```
aiproj/
│
├── app.py                    # Flask backend server
├── assistant.py              # AI logic, task processing, and chatbot
├── voice_listener.py         # Continuous voice listening (optional)
├── setup_ollama.py          # Ollama/Llama3 setup helper
├── templates/
│   └── index.html           # Main web interface (Genie)
├── static/
│   ├── style.css            # CSS styling and animations
│   └── script.js            # Frontend JavaScript with voice support
├── requirements.txt         # Python dependencies
└── README.md               # This comprehensive guide
```

## 🛠️ Installation

### Prerequisites
- **Python 3.7+** (Python 3.8+ recommended)
- **Ollama**: Local LLM server with Llama 3 model (~4GB disk space)
- **Microphone**: For voice features (browser-based, no PyAudio needed)
- **Internet Connection**: For speech recognition, web features, and initial Ollama setup
- **Modern Browser**: Chrome/Edge (best support) or Safari (good support)
- **System Access**: For app control features (e.g., opening Notepad)

### Step 1: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On macOS/Linux:
# source .venv/bin/activate
```

### Step 2: Install Dependencies

```bash
# Install Python packages
pip install -r requirements.txt

# Install and configure Ollama (required for AI features)
python setup_ollama.py
```

**Notes:** 
- PyAudio is intentionally excluded from requirements.txt; voice features use browser-based recognition instead
- On Windows, Ollama installation requires manual steps (download from ollama.ai)
- First run of `setup_ollama.py` will download Llama 3 model (~4GB)

### Step 3: Run the Application

```bash
# Terminal 1: Ensure Ollama is running
# Windows: Start Ollama from Start Menu
# Linux/Mac: ollama serve

# Terminal 2: Start the Flask server
python app.py

# Optional Terminal 3: Start continuous voice listener
python voice_listener.py
```

The server will display:
- Local URL: `http://localhost:5000`
- AI status (Ollama/Llama availability)

## 🎯 Usage

### Web Interface
1. Open `http://localhost:5000` in your browser
2. Type commands or use voice input
3. Enjoy instant AI responses!

### Voice Commands
1. Click the microphone button
2. Allow microphone access when prompted
3. Speak your command clearly
4. AI will process and respond

## 💬 Complete Command Reference

### 🕐 Time & Date
- "What time is it?"
- "Tell me the time"
- "What's the date?"

### 🌐 Web Search & Navigation
- "Search for [topic]"
- "Open Google"
- "Open YouTube"
- "Open GitHub"
- "Open Instagram"
- "Open WhatsApp"
- "Open Facebook"

### 📚 Information & Learning
- "Wikipedia [topic]"
- "Tell me about [subject]"
- "What is [concept]?"

### 🎵 Entertainment
- "Play [song name] on YouTube"
- "Tell me a joke"
- "I'm bored" (suggests activities)
- "Can you sing?" (suggests YouTube music)

### 💻 System Control
- "Open notepad"
- "Open calculator"
- "Open [application]"

### 🤖 Conversational AI
- "Hello" / "Hi"
- "How are you?"
- "What's your name?"
- "Who are you?"
- "Thank you" / "Thanks"
- "Good morning" / "Good afternoon" / "Good evening"
- "Goodbye" / "Bye"
- "Help me" / "I need help"
- "What can you do?"
- "Tell me about yourself"
- "How old are you?"
- "Where are you from?"
- "What do you think?"
- "You're awesome" / "You're great"
- "I love you"

## 🎨 Interface Features

### Web Interface
- **Modern Design**: Beautiful gradient backgrounds and smooth animations
- **Responsive Layout**: Adapts to desktop, tablet, and mobile screens
- **Voice Input**: One-click voice recognition with visual feedback
- **Real-time Chat**: Instant messaging with the AI
- **Feature Showcase**: Visual display of all capabilities
- **Mobile Optimized**: Touch-friendly buttons and mobile-specific layouts

## 🔧 Customization

### Adding New Commands
Edit `assistant.py` to add new functionality:

```python
def perform_task(query):
    query = query.lower()
    
    # Add your custom commands here
    if "your command" in query:
        # Your custom logic
        return "Your response"
    
    # ... existing commands
```

### Adding New Websites
```python
elif "open [website]" in query:
    webbrowser.open("https://www.website.com")
    return "Opening [Website]..."
```

### Customizing Responses
```python
elif "custom greeting" in query:
    return "Your custom response here!"
```

### Styling Customization
Modify `static/style.css`:
- **Colors**: Change gradient backgrounds and accent colors
- **Typography**: Modify fonts and text styling
- **Layout**: Adjust spacing, padding, and component sizes
- **Animations**: Customize transitions and hover effects
- **Mobile**: Adjust mobile-specific styles

## 🐛 Troubleshooting

### Voice Recognition Issues

**Problem**: Voice button doesn't work
**Solutions**:
- Check browser console (F12) for error messages
- Allow microphone access when prompted
- Use Chrome, Edge, or Safari (best support)
- Ensure stable internet connection
- Try the test page: `http://localhost:5000/test_voice.html`

**Problem**: "Microphone access denied"
**Solutions**:
- Click microphone icon in browser address bar
- Allow microphone access
- Refresh the page
- Check browser permissions

**Problem**: "Voice recognition not supported"
**Solutions**:
- Use Chrome, Edge, or Safari
- Update your browser
- Use text input instead

### General Issues

**Problem**: Dependencies won't install
**Solutions**:
- Update pip: `pip install --upgrade pip`
- Use virtual environment
- Check Python version (3.7+)
- Install Visual C++ Build Tools (Windows)

**Problem**: Flask server won't start
**Solutions**:
- Check if port 5000 is available
- Try different port: `app.run(port=8080)`
- Check firewall settings
- Restart terminal/command prompt

## 🌐 Browser Compatibility

### ✅ Excellent Support
- **Chrome Desktop** - Best voice recognition
- **Edge Desktop** - Great overall support
- **Safari Desktop** - Good voice support

### ⚠️ Limited Support
- **Firefox** - Limited voice features
- **Older Browsers** - May not support modern features

## 🔒 Privacy & Security

- **Voice Data**: Processed by browser's speech recognition (Google/Apple)
- **No Data Storage**: No voice or conversation data stored locally
- **Local Processing**: All AI logic runs on your computer
- **Network Access**: Only for speech recognition and web searches
- **HTTPS**: Not required for local use, but recommended for production

## 🚀 Advanced Features

### Voice Listener (Optional)
For continuous voice listening with wake word detection:

```bash
# Terminal 1: Start Flask server
python app.py

# Terminal 2: Start voice listener
python voice_listener.py
```

**Wake Word**: Say "Okay" followed by your command
**Features**: Continuous listening, background operation, voice feedback

### Customization Options
- **Wake Word**: Change from "Okay" to any word
- **Response Style**: Modify AI personality and responses
- **UI Theme**: Customize colors, fonts, and layout
- **Commands**: Add unlimited custom commands
- **Integrations**: Connect to external APIs and services

## 📊 Performance Tips

### For Best Voice Recognition
- Use a good quality microphone
- Speak clearly and at moderate volume
- Ensure quiet environment
- Use Chrome or Edge browser
- Close unnecessary applications

### For General Performance
- Use virtual environment (strongly recommended)
- Keep dependencies updated (`pip install -r requirements.txt`)
- Close unnecessary browser tabs
- Restart server if issues persist
- Monitor Ollama memory usage (~4GB for Llama 3)
- Consider running `python setup_ollama.py` if AI responses are slow/failing

## 🔮 Future Enhancements

### Planned Features
- **Weather Integration**: Real-time weather data
- **Calendar Integration**: Schedule management
- **Email Integration**: Send and read emails
- **Smart Home Control**: IoT device integration
- **Multi-language Support**: Multiple language recognition
- **Custom Wake Words**: Train custom wake word models

### Advanced AI Features
- **Context Memory**: Improved conversation history with Llama 3
- **Learning Mode**: Fine-tuning options for Ollama models
- **Emotion Recognition**: Enhanced emotional response handling
- **Natural Language Processing**: Llama 3 understanding + rule-based patterns
- **Voice Cloning**: Custom TTS voices and response styles
- **AI Customization**: Ollama model parameters and system prompts
- **Hybrid Intelligence**: Seamless rule-based + LLM responses
- **Offline Operation**: Full functionality with local Llama 3

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Areas for contribution:
- New command implementations
- Mobile UI improvements
- Voice recognition enhancements
- Documentation updates
- Bug fixes and optimizations

## 📞 Support

## 🗄️ Archived / Removed Files

To keep the main project folder focused, some test and temporary files were moved to the `aiproj/archive/` folder. The following files were archived:

- `quick_ollama_test.py`
- `simple_ollama_test.py`
- `test_ollama.py`
- `test_fix.py`
- `test_voice.html`

If you need any of these files restored to the project root, you can copy them back from `aiproj/archive/`.


### Getting Help
1. **Check this README** - Most issues are covered here
2. **Use Mobile Test Page** - Diagnose mobile issues
3. **Check Browser Console** - Look for error messages
4. **Try Different Browsers** - Test compatibility
5. **Check Network Connection** - Ensure stable internet

### Common Solutions
- **Voice Issues**: Use Chrome, allow microphone, check internet
- **Mobile Issues**: Check WiFi, firewall, use correct IP
- **Performance Issues**: Close apps, use good browser, stable network

---

**Enjoy your Genie AI Assistant! 🔮✨**

*"A humble helper of the wise" - Your intelligent companion for tasks, conversations, and mobile assistance.*