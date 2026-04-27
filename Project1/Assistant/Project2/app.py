from flask import Flask, render_template, request, jsonify
import webview
import threading
import speech_recognition as sr
import pyttsx3
import datetime
import pyjokes
import time
import webbrowser
import os
import requests
from bs4 import BeautifulSoup
import wikipedia

app = Flask(__name__)

# 🔊 TEXT TO SPEECH (Stable version)
def speak(text):
    def run():
        try:
            engine = pyttsx3.init('sapi5')
            engine.setProperty('rate', 170)
            engine.setProperty('volume', 1)

            engine.say(text)
            engine.runAndWait()
            engine.stop()

        except Exception as e:
            print("Speech error:", e)

    threading.Thread(target=run).start()


# 🙋 GREETING FUNCTION
def wishMe(start=True):
    hour = int(datetime.datetime.now().hour)

    if start:
        if 0 <= hour < 12:
            speak("Good Morning!")
        elif 12 <= hour < 18:
            speak("Good Afternoon!")
        else:
            speak("Good Evening!")

        speak("I am Surya. Good to see you, how can I help you?")
    else:
        speak("Goodbye sir")


# 🎤 VOICE INPUT
def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except:
            return "Listening timeout"

    try:
        print("Recognizing...")
        return r.recognize_google(audio)
    except:
        return "Sorry, I could not understand"


# 🧠 COMMAND PROCESSOR
def process_query(query):
    query = query.lower()

    # TIME
    if "time" in query:
        return f"The time is {datetime.datetime.now().strftime('%H:%M:%S')}"

    # JOKE
    elif "joke" in query:
        return pyjokes.get_joke()

    # GREETING
    elif "hello" in query:
        return "Hello! I am Surya Assistant."

    # YOUTUBE
    elif "youtube" in query:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube"

    # GOOGLE
    elif "google" in query:
        webbrowser.open("https://google.com")
        return "Opening Google"

    # AMAZON
    elif "amazon" in query:
        webbrowser.open("https://amazon.in")
        return "Opening Amazon"

    # STACK OVERFLOW
    elif "stack overflow" in query:
        webbrowser.open("https://stackoverflow.com")
        return "Opening Stack Overflow"

    # SPOTIFY
    elif "spotify" in query:
        webbrowser.open("https://spotify.com")
        return "Opening Spotify"

    # MUSIC
    elif "play music" in query:
        try:
            music_path = os.path.join(os.path.expanduser("~"), "Music")
            os.startfile(music_path)
            return "Playing music"
        except:
            return "Music not found"

    # WEATHER
    elif "weather" in query or "temperature" in query:
        try:
            city = "latur"
            url = f"https://www.google.com/search?q=temperature in {city}"
            r = requests.get(url)
            data = BeautifulSoup(r.text, "html.parser")
            temp = data.find("div", class_="BNeawe").text
            return f"Current temperature in {city} is {temp}"
        except:
            return "Unable to fetch weather"

    # WIKIPEDIA
    elif "wikipedia" in query:
        try:
            topic = query.replace("wikipedia", "")
            return wikipedia.summary(topic, sentences=2)
        except:
            return "No result found"

    # EXIT
    elif "exit" in query or "sleep" in query:
        wishMe(False)
        os._exit(0)

    # DEFAULT
    else:
        return "I didn't understand that."


# 🌐 WEB PAGE
@app.route("/", methods=["GET", "POST"])
def home():
    response = ""

    if request.method == "POST":
        query = request.form.get("query")
        response = process_query(query)

        print("Speaking:", response)
        speak(response)

    return render_template("index.html", response=response)


# 🎤 VOICE ROUTE
@app.route("/voice")
def voice():
    try:
        query = listen()
        response = process_query(query)

        print("Speaking:", response)
        speak(response)

        return jsonify({
            "query": query,
            "response": response
        })

    except Exception as e:
        print("Voice error:", e)
        return jsonify({
            "query": "",
            "response": "Error occurred"
        })


# 🚀 RUN FLASK
def run_flask():
    app.run(debug=False, port=5000, threaded=True)


# 🚀 MAIN START
if __name__ == "__main__":

    wishMe(True)   # ✅ GREETING ON START

    threading.Thread(target=run_flask).start()
    time.sleep(2)

    webview.create_window("Surya Assistant", "http://127.0.0.1:5000/")
    webview.start()