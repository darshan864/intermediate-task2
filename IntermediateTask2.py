import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime

# Initialize the recognizer and text-to-speech engine
listener = sr.Recognizer()
engine = pyttsx3.init()

# Set assistant voice (optional: 0 for male, 1 for female)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

def talk(text):
    engine.say(text)
    engine.runAndWait()

def listen_command():
    try:
        with sr.Microphone() as source:
            print("🎤 Listening...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            if 'assistant' in command:
                command = command.replace('assistant', '').strip()
                print(f"🗣️ You said: {command}")
                return command
    except:
        pass
    return ""

def run_assistant():
    command = listen_command()

    if 'play' in command:
        song = command.replace('play', '')
        talk(f'🎵 Playing {song}')
        pywhatkit.playonyt(song)

    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk(f'🕒 Current time is {time}')

    elif 'who is' in command:
        person = command.replace('who is', '')
        talk(f'Searching for {person}')
        pywhatkit.search(person)

    elif 'stop' in command or 'exit' in command:
        talk("👋 Goodbye!")
        exit()

    else:
        talk("❓ I didn't understand. Can you repeat that?")

# Main loop
while True:
    run_assistant()
