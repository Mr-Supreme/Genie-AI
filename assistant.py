import pyttsx3
import datetime
import os
import wikipedia
import webbrowser
import pywhatkit
import requests
import re

AI_MODE = True  # Set to False to disable Llama 3 and use only rule-based responses

def is_ai_available():
    """Check if Ollama (Llama 3) is running and responsive"""
    if not AI_MODE:
        return False
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=3)
        if response.status_code == 200:
            models = response.json().get("models", [])
            return any("llama3.1:8b" in model.get("name", "") for model in models)
        return False
    except:
        return False

def get_llama3_response(prompt):
    """Send prompt to Llama 3 via Ollama and return response"""
    if not AI_MODE:
        return "AI mode is disabled."

    system_prompt = (
        "You are Genie, a humble, wise, and helpful AI assistant. "
        "Respond in a friendly, clear, and concise manner. "
        "Never say you're an AI unless directly asked. "
        "If you don't know something, admit it politely. "
        "Keep responses under 3 sentences unless asked for more detail."
    )

    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "llama3",
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "num_predict": 256
                }
            },
            timeout=30
        )

        if response.status_code == 200:
            return response.json()["message"]["content"].strip()
        else:
            return "I'm having trouble thinking clearly right now. Can you rephrase that?"

    except requests.exceptions.ConnectionError:
        return "Llama 3 is not running. Please start Ollama to enable smart responses."
    except Exception as e:
        return "Sorry, I ran into an issue while processing your request."


def _parse_time_offset(query: str) -> int:
    """Parse a query for relative time offsets and return total minutes.

    Supports patterns like:
      - "in 1 hour"
      - "after 90 minutes"
      - "in 1 hour and 30 minutes"

    Returns total minutes (int). If nothing is found, returns 0.
    """
    total_minutes = 0
    try:
        # Hours (allow decimal like 1.5)
        for m in re.finditer(r"(\d+(?:\.\d+)?)\s*(?:hours|hour|hrs|hr)", query):
            total_minutes += int(float(m.group(1)) * 60)

        # Minutes
        for m in re.finditer(r"(\d+(?:\.\d+)?)\s*(?:minutes|minute|mins|min)", query):
            total_minutes += int(float(m.group(1)))

        # If no explicit units but 'in X' or 'after X' appears, don't assume units to avoid mistakes.
    except Exception:
        return 0
    return total_minutes

# ==============================
# 🎙️ Text-to-Speech
# ==============================
engine = pyttsx3.init()

def speak(text):
    """Convert text to speech"""
    engine.say(text)
    engine.runAndWait()

# ==============================
# 🧠 Main Task Processor
# ==============================
def perform_task(query, speak_enabled=True):
    """Process user query and perform appropriate task.

    speak_enabled: bool -- if True, server-side TTS will be used where present.
    """
    query = query.lower().strip()

    # === System & Utility Commands ===
    if "open notepad" in query:
        os.system("notepad")
        return "Opening Notepad..."
    
    elif "open calculator" in query:
        os.system("calc")
        return "Opening Calculator..."
    
    # === Relative time queries (e.g. "in 1 hour", "after 30 minutes") ===
    elif ("after" in query or query.startswith("in ") or " in " in query) and any(u in query for u in ["hour","hours","minute","minutes","hr","hrs","min","mins"]):
        minutes = _parse_time_offset(query)
        if minutes > 0:
            future = datetime.datetime.now() + datetime.timedelta(minutes=minutes)
            future_str_ampm = future.strftime("%I:%M %p").lstrip("0")
            future_str_24 = future.strftime("%H:%M")
            try:
                if speak_enabled:
                    speak(f"In {minutes} minutes, it will be {future_str_ampm}")
            except Exception:
                # speaking is optional; swallow any TTS errors
                pass
            return f"In {minutes} minutes, it will be {future_str_ampm} ({future_str_24})"

    elif "time" in query:
        now_dt = datetime.datetime.now()
        now_str_ampm = now_dt.strftime("%I:%M %p").lstrip("0")
        now_str_24 = now_dt.strftime("%H:%M")
        resp = f"The time is {now_str_ampm} ({now_str_24})"
        try:
            if speak_enabled:
                speak(f"The time is {now_str_ampm}")
        except Exception:
            pass
        # Also print to server console so it's visible in terminal logs
        try:
            print(resp)
        except Exception:
            pass
        return resp
    
    elif "wikipedia" in query:
        try:
            topic = query.replace("wikipedia", "").strip()
            summary = wikipedia.summary(topic, sentences=2)
            if speak_enabled:
                speak(summary)
            return summary
        except:
            return "Sorry, I could not find that on Wikipedia."
    
    elif "search" in query:
        search_term = query.replace("search", "").strip()
        url = f"https://www.google.com/search?q={search_term}"
        webbrowser.open(url)
        return f"Searching Google for '{search_term}'"
    
    elif "play" in query:
        song = query.replace("play", "").strip()
        pywhatkit.playonyt(song)
        return f"Playing {song} on YouTube"
    
    # === Website Shortcuts ===
    elif "youtube" in query:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube..."
    elif "whatsapp" in query:
        webbrowser.open("https://web.whatsapp.com")
        return "Opening WhatsApp Web..."
    elif "instagram" in query:
        webbrowser.open("https://www.instagram.com")
        return "Opening Instagram..."
    elif "github" in query:
        webbrowser.open("https://github.com")
        return "Opening GitHub..."
    elif "google" in query:
        webbrowser.open("https://www.google.com")
        return "Opening Google..."
    elif "facebook" in query:
        webbrowser.open("https://www.facebook.com")
        return "Opening Facebook..."

    # === Built-in Conversational Responses ===
    elif any(word == query.strip() or query.strip().startswith(word + " ") for word in ["hello", "hi", "hey"]):
        return "Hello! How can I help you today?"
    elif "how are you" in query:
        return "I'm doing great! How can I assist you?"
    elif "what can you do" in query:
        return "I can open apps, tell time, search the web, play YouTube videos, open websites, tell jokes, and answer questions using my smart AI brain!"
    elif "your name" in query or "who are you" in query:
        return "I'm Genie—your humble helper of the wise! 🧞‍♂️"
    elif "thank" in query:
        return "You're very welcome! I'm always happy to help."
    elif any(greeting in query for greeting in ["good morning", "good afternoon", "good evening"]):
        return "Good day to you too! How can I assist you today?"
    elif any(bye in query for bye in ["bye", "goodbye", "see you"]):
        return "Goodbye! Feel free to come back anytime!"
    elif "joke" in query:
        import random
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "What do you call a fake noodle? An impasta!",
            "Why did the scarecrow win an award? He was outstanding in his field!"
        ]
        return random.choice(jokes)
    elif "weather" in query:
        return "I don't have live weather data, but I can search Google for you!"
    elif "help" in query:
        return "I can help with apps, web searches, time, jokes, and more! Just ask."
    elif "date" in query:
        now = datetime.datetime.now().strftime("%B %d, %Y")
        return f"Today's date is {now}"
    elif "bored" in query:
        return "I can play music, tell jokes, or search for fun facts! What would you like?"
    elif "love you" in query:
        return "That's very kind! I'm here to help you every step of the way."
    elif "awesome" in query or "great" in query:
        return "Thank you! I aim to be useful and wise."
    elif "how old" in query:
        return "I'm timeless—born from code and wisdom!"
    elif "from" in query and "where" in query:
        return "I dwell in the digital realm, ready to assist!"
    elif "sing" in query:
        return "I can't sing, but I can play your favorite song on YouTube! Just say 'play [song name]'."
    elif "tell me about yourself" in query:
        return "I'm Genie—your humble, wise, and helpful AI companion. I assist with tasks, answer questions, and keep things light-hearted!"

    # === Fallback to Llama 3 for everything else ===
    else:
        if AI_MODE and is_ai_available():
            return get_llama3_response(query)
        else:
            return "I didn't understand that. Try asking something like 'What is photosynthesis?' or 'Open calculator'."

# Make sure these are accessible to app.py
__all__ = ['perform_task', 'AI_MODE', 'is_ai_available']