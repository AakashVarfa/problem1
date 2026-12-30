import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import requests

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty("rate", 165)
engine.setProperty("volume", 1.0)


# Speak the response
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


# Listen to voice commands
def listen():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("\nListening...")
            recognizer.adjust_for_ambient_noise(
                source, duration=0.5
            )
            audio = recognizer.listen(
                source, timeout=5, phrase_time_limit=8
            )

        command = recognizer.recognize_google(audio)
        print("You:", command)
        return command.lower()

    except sr.WaitTimeoutError:
        return ""

    except sr.UnknownValueError:
        speak("Sorry, I did not understand.")
        return ""

    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
        return ""


# Get current time
def get_time():
    now = datetime.datetime.now()
    time = now.strftime("%I:%M %p")
    speak("The current time is " + time)


# Get current date
def get_date():
    today = datetime.datetime.now()
    date = today.strftime("%B %d, %Y")
    speak("Today's date is " + date)


# Search Wikipedia
def search_wikipedia(command):
    topic = command.replace("wikipedia", "").strip()

    if not topic:
        speak("Please tell me a topic.")
        return

    try:
        result = wikipedia.summary(topic, sentences=2)
        speak(result)

    except wikipedia.exceptions.DisambiguationError:
        speak("Please provide a more specific topic.")

    except wikipedia.exceptions.PageError:
        speak("Sorry, I could not find that topic.")

    except Exception:
        speak("Wikipedia is currently unavailable.")


# Get weather using a free weather service
def get_weather(command):
    city = command.replace("weather in", "")
    city = city.replace("weather", "").strip()

    if not city:
        speak("Please say weather in followed by a city name.")
        return

    try:
        response = requests.get(
            f"https://wttr.in/{city}",
            params={"format": "%C, temperature %t"},
            timeout=15
        )
        response.raise_for_status()
        speak(f"Weather in {city} is {response.text}")

    except requests.RequestException:
        speak("Sorry, I could not get weather information.")


# Process user commands
def process_command(command):

    if "time" in command:
        get_time()

    elif "date" in command:
        get_date()

    elif "weather" in command:
        get_weather(command)

    elif "wikipedia" in command:
        search_wikipedia(command)

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif command.startswith("search for"):
        topic = command.replace("search for", "").strip()
        speak("Searching Google for " + topic)
        webbrowser.open(
            "https://www.google.com/search?q=" + topic
        )

    elif "hello" in command:
        speak("Hello! How can I help you?")

    else:
        speak("Sorry, I do not know that command.")


# Main program
if __name__ == "__main__":

    speak("Hello! I am your personal voice assistant.")

    while True:
        command = listen()

        if not command:
            continue

        if "stop" in command or "exit" in command:
            speak("Goodbye!")
            break

        process_command(command)