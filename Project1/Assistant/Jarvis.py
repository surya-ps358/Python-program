import datetime
import pyjokes
import requests
import speech_recognition as sr
import pyttsx3
import wikipedia
import webbrowser
import os
from time import sleep
from bs4 import BeautifulSoup
import pyautogui
import threading
# from googletrans import Translator
from deep_translator import GoogleTranslator


# Initialize Text-to-Speech
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def wishMe(start):
    hour = int(datetime.datetime.now().hour)
    if start:
        if hour >= 0 and hour < 12:
            speak("Good Morning!")
        elif hour >= 12 and hour < 18:
            speak("Good Afternoon!")
        else:
            speak("Good Evening!")
        speak("I am Surya. Good to see you, how can i help you?.")
    else:
        speak("Goodbye sir")
        if hour >= 0 and hour < 12:
            speak("Have a good day!")
        elif hour >= 18 and hour < 24:
            speak("Have a good night!")


def command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening.....")
        r.pause_threshold = 1
        try:
            audio = r.listen(source, 0, 10)
        except Exception:
            return "None"

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language="en-in")
        print(f"User said: {query}\n")
    except Exception:
        print("Say that again please?")
        return "None"
    return query


def set_voice(gender="male"):
    global engine
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')

    if gender.lower() == "male":
        engine.setProperty('voice', voices[0].id)
    elif gender.lower() == "female":
        engine.setProperty('voice', voices[1].id)

    speak(f"Voice has been changed to {gender}.")


def translate(text, lang="es"):
    translator = Translator()
    result = translator.translate(text, dest=lang)
    return result.text


# ---------- Reminders ----------
reminders = []


def add_reminder(reminder_time, task):
    reminders.append({"time": reminder_time, "task": task})
    speak(f"Reminder set for {reminder_time} to {task}")


def check_reminders():
    while True:
        now = datetime.datetime.now().strftime("%H:%M")
        for reminder in reminders[:]:
            if reminder["time"] == now:
                speak(f"Reminder: {reminder['task']}")
                print(f"Reminder: {reminder['task']}")
                reminders.remove(reminder)
        sleep(30)


# Background thread for reminders
threading.Thread(target=check_reminders, daemon=True).start()


# ---------------- MAIN PROGRAM -----------------
if __name__ == "__main__":
    wishMe(True)

    while True:
        query = command().lower()

        if query == "none":
            continue

        # ---------------------------- WIKIPEDIA ----------------------------
        if "open wikipedia" in query:
            speak("What would you like to search on Wikipedia?")
            search_query = command()

            if search_query == "None":
                speak("Please type the search query.")
                search_query = input("Type here: ").strip()

            if search_query:
                speak("Searching Wikipedia...")
                try:
                    results = wikipedia.summary(search_query, sentences=3)
                    speak("According to Wikipedia")
                    print(results)
                    speak(results)
                except wikipedia.exceptions.DisambiguationError as e:
                    speak("Your query is ambiguous. Please specify further.")
                    print(f"Suggestions: {e.options}")
                except wikipedia.exceptions.PageError:
                    speak("No Wikipedia page found for your query.")
                except Exception as e:
                    speak("An error occurred.")
                    print(e)

        # ---------------------------- OPEN WEBSITES ----------------------------
        elif "youtube" in query or "open youtube" in query or "play youtube" in query:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "open google" in query:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        elif "open amazon" in query:
            speak("Opening Amazon")
            webbrowser.open("https://amazon.in")

        elif "open stack overflow" in query:
            speak("Opening Stack Overflow")
            webbrowser.open("https://stackoverflow.com")

        elif "open spotify" in query:
            speak("Opening Spotify")
            webbrowser.open("https://spotify.com")

        # ---------------------------- TIME ----------------------------
        elif "time" in query:
            time_now = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The time is {time_now}")
            print(time_now)

        # ---------------------------- MUSIC ----------------------------
        elif "play music" in query:
            speak("Playing music...")
            musicPath = "c:/Users/pandu/OneDrive/Music/has has"
            try:
                os.startfile(musicPath)
            except:
                speak("Music file not found.")

        # ---------------------------- VS CODE ----------------------------
        elif "open vs code" in query:
            path = "C:/Users/123so/OneDrive/Desktop/Visual Studio Code.lnk"
            os.startfile(path)

        # ---------------------------- NEWS (external module) ----------------------------
        elif "get news" in query:
            try:
                from NewsRead import latestnews
                latestnews()
            except:
                speak("News module not found.")

        # ---------------------------- CREATORS ----------------------------
        elif "your creators" in query:
            creators = "I was created by Amar Nelwade, Pandurang Suryawanshi, and Shivam Shinde and their mentors."
            print(creators)
            speak(creators)

        # ---------------------------- CHAT RESPONSES ----------------------------
        elif "hello assistant" in query:
            speak("Hello Pandurang !")

        elif "how are you" in query:
            speak("I am doing great, thanks for asking!")

        elif "how was your day" in query:
            speak("It's going great Sir, thanks for asking!")

        elif "great job" in query or "well done" in query:
            speak("Thank you Sir!")

        elif "thank you" in query or "thanks" in query:
            speak("You're welcome Sir!")

        # ---------------------------- WHATSAPP MODULE ----------------------------
        elif "whatsapp message" in query:
            try:
                from whatsapp import sendMessage
                sendMessage()
                speak("Sending the message!")
            except:
                speak("WhatsApp module not found.")

        # ---------------------------- WEATHER ----------------------------
        elif "weather" in query or "temperature" in query:
            city = "latur"
            search = f"temperature in {city}"
            url = f"https://www.google.com/search?q={search}"

            r = requests.get(url)
            data = BeautifulSoup(r.text, "html.parser")
            temp = data.find("div", class_="BNeawe").text

            speak(f"Current temperature in {city} is {temp}")

        # ---------------------------- PHOTO ----------------------------
        elif "photo" in query or "take a photo" in query:
            pyautogui.press("super")
            pyautogui.typewrite("camera")
            pyautogui.press("enter")
            sleep(2)
            speak("Smile!")
            sleep(2)
            pyautogui.press("enter")

        # ---------------------------- JOKE ----------------------------
        elif "joke" in query:
            joke = pyjokes.get_joke()
            print(joke)
            speak(joke)

        # ---------------------------- REMINDER ----------------------------
        elif "set a reminder" in query:
            speak("What time should I remind you? Say in HH:MM format.")
            reminder_time = command().strip()

            speak("What should I remind you about?")
            task = command()

            add_reminder(reminder_time, task)

        # ---------------------------- CHANGE VOICE ----------------------------
        elif "change voice" in query:
            speak("Which voice do you want? Male or Female?")
            gender = command()
            set_voice(gender)

        # ---------------------------- TRANSLATION ----------------------------
        elif "translate" in query:
            speak("Say the text you want to translate.")
            text_to_translate = command()

            speak("Enter language code like 'es' for Spanish:")
            lang_code = input("Language code: ")

            translated_text = translate(text_to_translate, lang_code)
            speak(f"Translated text is: {translated_text}")
            print("Translated:", translated_text)

        # ---------------------------- EXIT ----------------------------
        elif "sleep" in query or "end program" in query:
            speak("Ok sir, going to sleep!")
            break
