
import datetime
import webbrowser
import urllib.parse

import pyttsx3
import speech_recognition as sr


# 1. Initialize the voice engine
engine = pyttsx3.init()
engine.setProperty("rate", 170)
engine.setProperty("volume", 1.0)


# 2. Speak and print the assistant's response
def speak(message):
    """Print and speak the assistant's response."""
    print("Assistant:", message)
    engine.say(message)
    engine.runAndWait()


# 3. Listen to the user's voice
def listen():
    """Capture voice and convert it into text."""

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("\nListening... Speak now.")

            recognizer.adjust_for_ambient_noise(
                source, duration=0.6
            )

            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )

        command = recognizer.recognize_google(audio)

        print("You:", command)

        return command.lower().strip()

    except sr.UnknownValueError:
        speak("Sorry, I did not understand. Please repeat.")

    except sr.RequestError:
        speak(
            "Speech service is unavailable. "
            "Please check your internet connection."
        )

    except sr.WaitTimeoutError:
        speak("I did not hear anything. Please try again.")

    return ""


# 4. Process the user's command
def handle_command(command):

    if not command:
        return True

    if "hello" in command or command == "hi":
        speak("Hello! How can I help you?")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime(
            "%I:%M %p"
        )
        speak("The current time is " + current_time)

    elif "date" in command or "today" in command:
        today = datetime.datetime.now().strftime(
            "%d %B %Y"
        )
        speak("Today's date is " + today)

    elif command.startswith("search "):

        query = command[len("search "):].strip()

        if query:
            search_url = (
                "https://www.google.com/search?q="
                + urllib.parse.quote_plus(query)
            )

            webbrowser.open(search_url)
            speak("Searching the web for " + query)

        else:
            speak("Please tell me what to search for.")

    elif "open youtube" in command or command == "youtube":
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.")

    elif command in ("exit", "quit", "stop", "goodbye"):
        speak("Goodbye!")
        return False

    else:
        speak(
            "I do not have that command yet. "
            "Try hello, time, date, search, or open YouTube."
        )

    return True


# 5. Main function
def main():

    speak("Voice assistant is ready. Say a command.")

    running = True

    while running:

        try:
            command = listen()
            running = handle_command(command)

        except OSError as error:
            speak(
                "Microphone problem. "
                "Check microphone connection and permissions."
            )

            print("Microphone details:", error)
            break

        except KeyboardInterrupt:
            speak("Goodbye!")
            break


# 6. Start the program
if __name__ == "__main__":
    main()
