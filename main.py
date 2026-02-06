import speech_recognition as sr
from datetime import datetime
import pyttsx3
import webbrowser
import os
import subprocess
import time

# ---------------------------
# Text to Speech (Assistant bole)
# ---------------------------
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# ---------------------------
# Speech to Text (Assistant sune)
# ---------------------------
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎙️ Sun raha hoon bhai...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio, language="en-in")
        print("🗣️ Tum bole:", command)
        return command.lower()
    except:
        return ""

# ---------------------------
# Main Assistant Logic
# ---------------------------
def run_assistant():
    speak("Hello bhai, main ready hoon")

    while True:
        command = listen()

        if command == "":
            continue

        # hello / hi
        if "hello" in command or "hi" in command:
            speak("Hello bhai, kya kaam hai")

        # youtube
        elif "youtube" in command:
            speak("YouTube khol raha hoon")
            webbrowser.open("https://www.youtube.com")

        # google
        elif "google" in command:
            speak("Google khol raha hoon")
            webbrowser.open("https://www.google.com")

        elif "date" in command or "aaj date" in command:
            today = datetime.now().strftime("%d %B %Y")
            speak(f"Aaj ki date hai {today}")


        elif "chrome" in command:
            speak("Chrome open kar raha hoon")
            webbrowser.open("https://www.google.com")

        elif "instagram" in command or "insta" in command:
           speak("Instagram khol raha hoon")
           webbrowser.open("https://www.instagram.com")
        
        elif "facebook" in command or "fackboo" in command:
            speak("facebook khol raha hu")
            webbrowser.open("https://www.facebook.com/")



        # song
        elif "song" in command or "gana" in command or "music" in command:
            speak("Kaunsa gana chahiye bhai")
            song = listen()
            if song:
                speak(f"{song} play kar raha hoon")
                webbrowser.open(f"https://www.youtube.com/results?search_query={song}")

        # chrome
        elif "chrome" in command:
            speak("Chrome open kar raha hoon")
            subprocess.Popen("chrome")

        # shutdown
        elif "shutdown" in command or "band" in command:
            speak("Bhai laptop band kar doon? yes ya no bolo")
            confirm = listen()
            if "yes" in confirm:
                speak("Laptop band ho raha hai")
                os.system("shutdown /s /t 5")
            else:
                speak("Theek hai bhai, cancel kar diya")

        # exit
        elif "exit" in command or "bye" in command or "band kar" in command:
            speak("Bye bhai, milte hain")
            break

        else:
            speak("Samajh nahi aaya bhai")

# ---------------------------
# Program Start
# ---------------------------
run_assistant()
