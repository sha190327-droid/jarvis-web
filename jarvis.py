import tkinter as tk
import threading
import asyncio
import sounddevice as sd
import speech_recognition as sr
import edge_tts
import tempfile
import subprocess
import os
import webbrowser
import urllib.parse
from datetime import datetime
from gtts import gTTS

LANG = "bn"
running = False
busy = False
pending_action = None

BG = "#07121e"
CYAN = "#00d9ff"

root = tk.Tk()
root.title("JARVIS")
root.geometry("700x480")
root.configure(bg=BG)
root.resizable(False, False)

title = tk.Label(root, text="J.A.R.V.I.S", font=("Helvetica", 32, "bold"),
                 fg=CYAN, bg=BG)
title.pack(pady=22)

status = tk.Label(root, text="SYSTEM STANDBY",
                  font=("Helvetica", 14), fg="white", bg=BG)
status.pack(pady=8)

orb = tk.Label(root, text="◉", font=("Helvetica", 90),
               fg=CYAN, bg=BG)
orb.pack(pady=12)

message = tk.Label(root, text="Voice system ready",
                   font=("Helvetica", 12), fg="#9dbacb", bg=BG)
message.pack(pady=8)

def ui(text, state=None):
    def update():
        message.config(text=text[:90])
        if state:
            status.config(text=state)
    root.after(0, update)

def speak(text):
    ui(text, "JARVIS SPEAKING")
    async def edge():
        voice = "bn-BD-NabanitaNeural" if LANG == "bn" else "en-US-AriaNeural"
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
            path = f.name
        try:
            await edge_tts.Communicate(text, voice).save(path)
            subprocess.run(["afplay", path], check=True)
        finally:
            if os.path.exists(path):
                os.remove(path)

    try:
        asyncio.run(edge())
    except Exception:
        try:
            with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as f:
                path = f.name
            gTTS(text=text, lang="bn" if LANG == "bn" else "en").save(path)
            subprocess.run(["afplay", path], check=True)
            os.remove(path)
        except Exception:
            ui("Voice playback failed. Check internet and audio.")

def listen():
    global running, busy, pending_action

    while running:
        if busy:
            threading.Event().wait(0.2)
            continue

        try:
            ui("Listening...", "LISTENING")
            orb.config(fg=CYAN)

            audio = sd.rec(
                int(5 * 16000),
                samplerate=16000,
                channels=1,
                dtype="int16"
            )
            sd.wait()

            data = sr.AudioData(audio.tobytes(), 16000, 2)
            recognizer = sr.Recognizer()

            language = "bn-BD" if LANG == "bn" else "en-US"
            text = recognizer.recognize_google(data, language=language).lower()

            ui("Heard: " + text, "PROCESSING")
            handle(text)

        except sr.UnknownValueError:
            ui("I could not understand. Try again.", "READY")
        except sr.RequestError:
            ui("Speech service unavailable. Check internet.", "ERROR")
            threading.Event().wait(2)
        except Exception as e:
            ui("Microphone or system error: " + str(e)[:45], "ERROR")
            threading.Event().wait(2)

def handle(text):
    global pending_action, busy

    if pending_action:
        if any(x in text for x in ["হ্যাঁ", "জি", "yes", "confirm", "ঠিক আছে"]):
            action = pending_action
            pending_action = None
            if action == "youtube":
                webbrowser.open("https://www.youtube.com")
            elif action == "google":
                webbrowser.open("https://www.google.com")
            elif action == "safari":
                subprocess.Popen(["open", "-a", "Safari"])
            speak("কাজটি সম্পন্ন হয়েছে।" if LANG == "bn" else "Done.")
        else:
            pending_action = None
            speak("ঠিক আছে, কাজটি বাতিল করা হলো।" if LANG == "bn" else "Cancelled.")
        return

    if any(x in text for x in ["বন্ধ", "stop listening", "জার্ভিস বন্ধ"]):
        speak("ঠিক আছে।")
        stop()
        return

    if any(x in text for x in ["সময়", "সময়", "কটা বাজে", "কয়টা বাজে", "কয়টা বাজে", "এখন কয়টা", "এখন কয়টা", "সময় বলো", "সময় বলো", "সময় কত", "সময় কত", "ঘড়িতে কয়টা", "ঘড়িতে কয়টা", "time"]):
        now = datetime.now().strftime("%I:%M %p")
        speak("এখন সময় " + now if LANG == "bn" else "The time is " + now)
        return

    if any(x in text for x in ["তারিখ", "আজ কত", "আজকের তারিখ", "আজ কত তারিখ", "তারিখ কত", "আজ তারিখ কত", "date"]):
        today = datetime.now().strftime("%d %B %Y")
        speak("আজ " + today if LANG == "bn" else "Today is " + today)
        return

    if any(x in text for x in ["ইউটিউব", "youtube"]):
        pending_action = "youtube"
        speak("ইউটিউব খুলব? হ্যাঁ অথবা না বলো।" if LANG == "bn" else "Open YouTube? Say yes or no.")
        return

    if any(x in text for x in ["গুগল", "google"]):
        pending_action = "google"
        speak("গুগল খুলব? হ্যাঁ অথবা না বলো।" if LANG == "bn" else "Open Google? Say yes or no.")
        return

    if "safari" in text:
        pending_action = "safari"
        speak("সাফারি খুলব? হ্যাঁ অথবা না বলো।" if LANG == "bn" else "Open Safari? Say yes or no.")
        return

    if any(x in text for x in ["হ্যালো", "হাই", "hello", "hi"]):
        speak("হ্যালো। আমি জার্ভিস। কীভাবে সাহায্য করতে পারি?" if LANG == "bn" else "Hello. I am JARVIS. How can I help?")
        return

    speak("এই কমান্ডটি এখনো আমার জানা নেই।" if LANG == "bn" else "I do not know that command yet.")

def start():
    global running
    if running:
        return
    running = True
    status.config(text="SYSTEM ONLINE")
    message.config(text="JARVIS is listening")
    threading.Thread(target=listen, daemon=True).start()
    threading.Thread(target=lambda: speak(
        "জার্ভিস অনলাইন। আমি প্রস্তুত।" if LANG == "bn" else "JARVIS online. I am ready."
    ), daemon=True).start()

def stop():
    global running
    running = False
    status.config(text="SYSTEM STANDBY")
    message.config(text="Voice system stopped")

def toggle_language():
    global LANG
    LANG = "en" if LANG == "bn" else "bn"
    lang_button.config(text="Language: " + ("English" if LANG == "en" else "বাংলা"))
    speak("English mode activated" if LANG == "en" else "বাংলা মোড চালু হয়েছে")

buttons = tk.Frame(root, bg=BG)
buttons.pack(pady=18)

start_button = tk.Button(buttons, text="START JARVIS", command=start,
                         bg="#087c91", fg="white", font=("Helvetica", 12, "bold"),
                         relief="flat", padx=18, pady=10)
start_button.pack(side="left", padx=7)

stop_button = tk.Button(buttons, text="STOP", command=stop,
                        bg="#8b2635", fg="white", font=("Helvetica", 12, "bold"),
                        relief="flat", padx=18, pady=10)
stop_button.pack(side="left", padx=7)

lang_button = tk.Button(buttons, text="Language: বাংলা", command=toggle_language,
                        bg="#18394b", fg="white", font=("Helvetica", 10),
                        relief="flat", padx=10, pady=10)
lang_button.pack(side="left", padx=7)

root.protocol("WM_DELETE_WINDOW", lambda: (stop(), root.destroy()))
root.mainloop()
