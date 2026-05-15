import speech_recognition as sr
import pyttsx3
import pywhatkit
import wikipedia
import datetime
import webbrowser

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Function to speak text
def talk(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Function to take voice command
def take_command():
    listener = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        listener.adjust_for_ambient_noise(source)
        voice = listener.listen(source)

    try:
        command = listener.recognize_google(voice)
        command = command.lower()
        print("You said:", command)
        return command

    except:
        return ""

# Main assistant function
def run_assistant():

    talk("Hello, I am your voice assistant")

    while True:

        command = take_command()

        # Time command
        if "time" in command:
            time = datetime.datetime.now().strftime('%I:%M %p')
            talk("Current time is " + time)

        # Open YouTube
        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            talk("Opening YouTube")

        # Open Google
        elif "open google" in command:
            webbrowser.open("https://www.google.com")
            talk("Opening Google")

        # Search command
        elif "search" in command:
            search_query = command.replace("search", "")
            pywhatkit.search(search_query)
            talk("Searching for " + search_query)

        # Wikipedia search
        elif "who is" in command:
            person = command.replace("who is", "")
            info = wikipedia.summary(person, 1)
            talk(info)

        # Exit command
        elif "exit" in command or "stop" in command:
            talk("Goodbye")
            break

        # Unknown command
        else:
            talk("Please say the command again")

# Run assistant
run_assistant()