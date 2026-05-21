import speech_recognition as sr
import pyttsx3
import datetime
import pywhatkit
import wikipedia
import webbrowser

# Initialize speech engine
engine = pyttsx3.init()

# Change voice (optional)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

# Speed of speaking
engine.setProperty('rate', 170)


# Function to make assistant speak
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


# Function to take voice command
def take_command():

    listener = sr.Recognizer()

    try:
        with sr.Microphone() as source:

            print("Listening...")

            # Remove background noise
            listener.adjust_for_ambient_noise(source, duration=1)

            # Listen to user voice
            voice = listener.listen(
                source,
                timeout=5,
                phrase_time_limit=5
            )

            print("Recognizing...")

            # Convert speech to text
            command = listener.recognize_google(voice)

            command = command.lower()

            print("You said:", command)

            return command

    except sr.UnknownValueError:
        print("Could not understand audio")
        return ""

    except sr.RequestError:
        print("Internet connection problem")
        return ""

    except Exception as e:
        print("Error:", e)
        return ""


# Main assistant function
def run_assistant():

    command = take_command()

    if command == "":
        return

    # TIME
    if 'time' in command:

        time = datetime.datetime.now().strftime('%I:%M %p')

        speak('Current time is ' + time)

    # DATE
    elif 'date' in command:

        today = datetime.date.today()

        speak("Today's date is " + str(today))

    # PLAY SONG ON YOUTUBE
    elif 'play' in command:

        song = command.replace('play', '')

        speak('Playing ' + song)

        pywhatkit.playonyt(song)

    # WIKIPEDIA SEARCH
    elif 'who is' in command:

        person = command.replace('who is', '')

        info = wikipedia.summary(person, 1)

        print(info)

        speak(info)

    # OPEN YOUTUBE
    elif 'open youtube' in command:

        speak("Opening YouTube")

        webbrowser.open('https://youtube.com')

    # OPEN GOOGLE
    elif 'open google' in command:

        speak("Opening Google")

        webbrowser.open('https://google.com')

    # OPEN CHATGPT
    elif 'open chatgpt' in command:

        speak("Opening ChatGPT")

        webbrowser.open('https://chat.openai.com')

    # GREETING
    elif 'hello' in command:

        speak("Hello, how can I help you?")

    # EXIT
    elif 'stop' in command or 'exit' in command:

        speak("Goodbye")

        exit()

    # UNKNOWN COMMAND
    else:

        speak("Please say the command again")


# Welcome message
speak("AI Voice Assistant Started")


# Run continuously
while True:

    run_assistant()