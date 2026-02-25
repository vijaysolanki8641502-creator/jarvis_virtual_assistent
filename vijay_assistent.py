import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio)
        print("You said:", query)
    except Exception:
        print("Say that again...")
        return "None"
    return query.lower()

def wish_me():
    hour = int(datetime.datetime.now().hour)

    if hour < 12:
        speak("Good Morning!")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")

    speak("I am your assistant.")
    speak("Vijay is the founder of me.")
    speak("How can I help you?")

wish_me()

while True:
    query = take_command()

    if "wikipedia" in query:
        speak("Searching Wikipedia...")
        result = wikipedia.summary(query, sentences=2)
        speak(result)

    elif "open youtube" in query:
        webbrowser.open("https://youtube.com")

    elif "time" in query:
        strTime = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {strTime}")

    elif "exit" in query:
        speak("Goodbye!")
        break
