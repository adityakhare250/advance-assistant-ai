# ==========================================
# 🔥 ULTRA ADVANCED JARVIS AI (GROQ VERSION)
# ==========================================

import os
import webbrowser
import subprocess
import datetime
import random
import requests
import wikipedia
import pywhatkit
import psutil
import pyautogui
import speech_recognition as sr
import pyttsx3
import feedparser
import speedtest

from groq import Groq
from dotenv import load_dotenv

# ==========================================
# 🔑 LOAD API KEY
# ==========================================

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

client = Groq(api_key=GROQ_API_KEY)

# ==========================================
# 🔊 VOICE ENGINE
# ==========================================

engine = pyttsx3.init()

voices = engine.getProperty('voices')

engine.setProperty('voice', voices[0].id)

engine.setProperty('rate', 180)

# ==========================================
# 🗣️ SPEAK FUNCTION
# ==========================================

def speak(text):

    print(f"\nJarvis: {text}")

    engine.say(text)

    engine.runAndWait()

# ==========================================
# 🎤 LISTEN FUNCTION
# ==========================================

recognizer = sr.Recognizer()

def listen():

    try:

        with sr.Microphone() as source:

            print("\n[ Listening... ]")

            recognizer.adjust_for_ambient_noise(source)

            audio = recognizer.listen(source)

            command = recognizer.recognize_google(audio)

            print("You:", command)

            return command.lower()

    except Exception as e:

        print("ERROR:", e)

        return ""

# ==========================================
# 🤖 AI CHAT
# ==========================================

memory = []

def ask_ai(prompt):

    try:

        memory.append({
            "role": "user",
            "content": prompt
        })

        response = client.chat.completions.create(

            model="llama-3.1-8b-instant",

            messages=[
                {
                    "role": "system",
                    "content": """
                    You are Jarvis AI.
                    Be smart, short, helpful, funny and advanced.
                    """
                }
            ] + memory,

            temperature=0.7,

            max_tokens=500
        )

        answer = response.choices[0].message.content

        memory.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    except Exception as e:

        print("AI ERROR:", e)

        return "Groq AI error"

# ==========================================
# 🌐 OPEN WEBSITES
# ==========================================

def open_website(command):

    sites = {

        "youtube": "https://youtube.com",
        "google": "https://google.com",
        "github": "https://github.com",
        "instagram": "https://instagram.com",
        "facebook": "https://facebook.com",
        "linkedin": "https://linkedin.com",
        "chatgpt": "https://chat.openai.com",
        "gmail": "https://mail.google.com",
        "whatsapp": "https://web.whatsapp.com",
        "amazon": "https://amazon.in",
        "flipkart": "https://flipkart.com",
        "netflix": "https://netflix.com",
        "spotify": "https://spotify.com",
        "hotstar": "https://hotstar.com",
        "leetcode": "https://leetcode.com",
        "geeksforgeeks": "https://www.geeksforgeeks.org",
        "stackoverflow": "https://stackoverflow.com"

    }

    for site in sites:

        if site in command:

            speak(f"Opening {site}")

            webbrowser.open(sites[site])

            return True

    return False

# ==========================================
# 💻 OPEN APPLICATIONS
# ==========================================

def open_apps(command):

    apps = {

        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "paint": "mspaint.exe",
        "cmd": "cmd.exe",
        "powershell": "powershell.exe",

        "chrome":
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",

        "edge":
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",

        "vscode":
        r"C:\Users\ADITYA\AppData\Local\Programs\Microsoft VS Code\Code.exe",

        "spotify":
        r"C:\Users\ADITYA\AppData\Roaming\Spotify\Spotify.exe",

        "telegram":
        r"C:\Users\ADITYA\AppData\Roaming\Telegram Desktop\Telegram.exe"

    }

    for app in apps:

        if app in command:

            try:

                subprocess.Popen(apps[app])

                speak(f"Opening {app}")

                return True

            except Exception as e:

                print("APP ERROR:", e)

                speak("Unable to open application")

                return True

    return False

# ==========================================
# 🔎 GOOGLE SEARCH
# ==========================================

def google_search(command):

    query = command.replace("search", "")

    speak(f"Searching {query}")

    webbrowser.open(
        f"https://www.google.com/search?q={query}"
    )

# ==========================================
# ▶️ PLAY YOUTUBE
# ==========================================

def play_youtube(command):

    song = command.replace("play", "")

    speak(f"Playing {song}")

    pywhatkit.playonyt(song)

# ==========================================
# 📚 WIKIPEDIA SEARCH
# ==========================================

def wikipedia_search(command):

    try:

        query = command.replace("who is", "")
        query = query.replace("what is", "")

        result = wikipedia.summary(query, sentences=2)

        speak(result)

    except:

        speak("No result found")

# ==========================================
# 📰 NEWS
# ==========================================

def get_news():

    try:

        news_feed = feedparser.parse(
            "https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en"
        )

        speak("Here are today's headlines")

        for entry in news_feed.entries[:5]:

            print(entry.title)

            speak(entry.title)

    except Exception as e:

        print("NEWS ERROR:", e)

        speak("Unable to fetch news")

# ==========================================
# 🔋 BATTERY STATUS
# ==========================================

def battery():

    battery = psutil.sensors_battery()

    speak(f"Battery is {battery.percent} percent")

# ==========================================
# 📸 SCREENSHOT
# ==========================================

def screenshot():

    image = pyautogui.screenshot()

    image.save("jarvis_screenshot.png")

    speak("Screenshot saved")

# ==========================================
# 📅 TIME
# ==========================================

def tell_time():

    time = datetime.datetime.now().strftime("%I:%M %p")

    speak(f"The time is {time}")

# ==========================================
# 📅 DATE
# ==========================================

def tell_date():

    date = datetime.datetime.now().strftime("%d %B %Y")

    speak(f"Today's date is {date}")

# ==========================================
# 😂 JOKES
# ==========================================

def joke():

    jokes = [

        "Why do programmers hate nature? Too many bugs.",

        "Why was the computer cold? It forgot to close windows.",

        "Why do Java developers wear glasses? Because they cannot C."

    ]

    speak(random.choice(jokes))

# ==========================================
# 🌐 INTERNET SPEED
# ==========================================

def internet_speed():

    st = speedtest.Speedtest()

    download = st.download() / 1000000

    upload = st.upload() / 1000000

    speak(f"Download speed is {download:.2f} Mbps")

    speak(f"Upload speed is {upload:.2f} Mbps")

# ==========================================
# 🚀 START JARVIS
# ==========================================

speak("Jarvis online sir. How can I help you?")

# ==========================================
# 🔁 MAIN LOOP
# ==========================================

while True:

    command = listen()

    if command == "":
        continue

    # EXIT

    if "exit" in command or "bye" in command:

        speak("Goodbye sir")

        break

    # TIME

    elif "time" in command:

        tell_time()

    # DATE

    elif "date" in command:

        tell_date()

    # NEWS

    elif "news" in command:

        get_news()

    # BATTERY

    elif "battery" in command:

        battery()

    # SCREENSHOT

    elif "screenshot" in command:

        screenshot()

    # JOKE

    elif "joke" in command:

        joke()

    # INTERNET SPEED

    elif "internet speed" in command:

        internet_speed()

    # PLAY SONG

    elif "play" in command:

        play_youtube(command)

    # GOOGLE SEARCH

    elif "search" in command:

        google_search(command)

    # WIKIPEDIA

    elif "who is" in command or "what is" in command:

        wikipedia_search(command)

    # OPEN WEBSITE / APPS

    elif "open" in command:

        opened = open_website(command)

        if not opened:

            opened = open_apps(command)

        if not opened:

            answer = ask_ai(command)

            speak(answer)

    # SHUTDOWN

    elif "shutdown" in command:

        speak("Shutting down system")

        os.system("shutdown /s /t 5")

    # RESTART

    elif "restart" in command:

        speak("Restarting system")

        os.system("shutdown /r /t 5")

    # LOCK

    elif "lock" in command:

        speak("Locking computer")

        os.system("rundll32.exe user32.dll,LockWorkStation")

    # VOLUME UP

    elif "volume up" in command:

        pyautogui.press("volumeup")

    # VOLUME DOWN

    elif "volume down" in command:

        pyautogui.press("volumedown")

    # MUTE

    elif "mute" in command:

        pyautogui.press("volumemute")

    # CAMERA

    elif "camera" in command:

        speak("Opening camera")

        os.system("start microsoft.windows.camera:")

    # DOWNLOADS

    elif "downloads" in command:

        speak("Opening downloads folder")

        os.startfile(r"C:\Users\ADITYA\Downloads")

    # AI CHAT

    else:

        answer = ask_ai(command)

        speak(answer)