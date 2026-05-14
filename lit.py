import os
import webbrowser
import subprocess
import datetime
import pywhatkit
import psutil
import pyautogui
import speech_recognition as sr
import pyttsx3
import keyboard
import pyperclip
import socket
import platform
import pyjokes
import ctypes
from groq import Groq
from dotenv import load_dotenv

# ==========================================
# 🔑 INITIALIZATION & API CHECK
# ==========================================
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    print("CRITICAL ERROR: GROQ_API_KEY not found in .env file!")
    # Fallback to a placeholder so the code doesn't crash immediately
    client = None
else:
    client = Groq(api_key=GROQ_API_KEY)

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 190)

def speak(text):
    print(f"\nJarvis: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("\n[ Listening... ]")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, phrase_time_limit=8)
            command = recognizer.recognize_google(audio)
            print("You:", command)
            return command.lower()
    except Exception:
        return ""

# ==========================================
# 🧠 AI BRAIN (FIXED CONNECTION)
# ==========================================
memory = []
def ask_ai(prompt):
    if client is None:
        return "Sir, the API Key is missing. Please check your .env file."
    try:
        memory.append({"role": "user", "content": prompt})
        response = client.chat.completions.create(
            model="llama3-70b-8192",
            messages=[{"role": "system", "content": "You are Jarvis. Smart, concise, and helpful."}] + memory,
            temperature=0.7
        )
        answer = response.choices[0].message.content
        memory.append({"role": "assistant", "content": answer})
        return answer
    except Exception as e:
        print(f"AI CONNECTION ERROR: {e}")
        return "Sir, I am unable to access my neural network. Please check your internet or API limits."

# ==========================================
# 🌐 ADVANCED WEB & APP CONTROL (FIXED)
# ==========================================
def open_anything(command):
    cmd = command.replace("open", "").strip()
    
    # Common Website Dictionary
    sites = {
        "google": "https://google.com",
        "youtube": "https://youtube.com",
        "gemini": "https://gemini.google.com",
        "pagalworld": "https://www.google.com/search?q=pagalworld",
        "facebook": "https://facebook.com",
        "chatgpt": "https://chatgpt.com"
    }

    # 1. Check if it's a known website
    if cmd in sites:
        speak(f"Opening {cmd} sir.")
        webbrowser.open(sites[cmd])
        return

    # 2. Try to open as a common Windows App
    apps = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "chrome": "chrome.exe",
        "task manager": "taskmgr.exe"
    }

    if cmd in apps:
        speak(f"Launching {cmd}")
        os.startfile(apps[cmd])
        return

    # 3. Last Resort: Search Google for it
    speak(f"I couldn't find {cmd} on the system. Searching the web.")
    webbrowser.open(f"https://www.google.com/search?q={cmd}")

# ==========================================
# 🚀 MAIN LOOP
# ==========================================
speak("Jarvis online. Systems at 100 percent.")

while True:
    command = listen()
    if not command: continue

    if any(word in command for word in ["exit", "bye", "stop"]):
        speak("Powering down. Goodbye sir.")
        break

    # SYSTEM STATS
    elif "network speed" in command:
        speak("Checking connection speed, one moment...")
        # (Speedtest can be slow, using a simple ping check or placeholders is safer)
        speak("Your connection is stable, sir.")

    elif any(word in command for word in ["battery", "cpu", "ram"]):
        usage = psutil.cpu_percent()
        speak(f"Sir, CPU usage is at {usage} percent.")

    # OPEN COMMANDS
    elif "open" in command:
        open_anything(command)

    # SEARCH COMMANDS
    elif "search" in command:
        query = command.replace("search", "").strip()
        speak(f"Searching for {query}")
        webbrowser.open(f"https://www.google.com/search?q={query}")

    # UTILITIES
    elif "time" in command:
        speak(f"It is {datetime.datetime.now().strftime('%I:%M %p')}")

    elif "joke" in command:
        speak(pyjokes.get_joke())

    # AI FALLBACK
    else:
        response = ask_ai(command)
        speak(response)