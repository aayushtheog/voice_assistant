#!/usr/bin/env python3
"""
Personal Voice Assistant
Uses speech-to-text for input and text-to-speech for output.
"""

import os
import sys
import json
import pyttsx3
from datetime import datetime
import webbrowser
import subprocess
from pathlib import Path

# Try to import speech recognition
try:
    import speech_recognition as sr
    HAS_SPEECH_RECOGNITION = True
except (ImportError, ModuleNotFoundError):
    HAS_SPEECH_RECOGNITION = False
    sr = None

# Initialize text-to-speech engine
try:
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  # Speed of speech
    engine.setProperty('volume', 0.9)  # Volume level
except Exception as e:
    print(f"[Warning] Text-to-speech initialization failed: {e}")
    engine = None

# Initialize speech recognizer
recognizer = sr.Recognizer() if HAS_SPEECH_RECOGNITION else None


ASSISTANT_NAME = "Chris"


class VoiceAssistant:
    def __init__(self):
        """Initialize the voice assistant."""
        self.running = True
        self.commands = self.load_commands()
        self.speak(f"{ASSISTANT_NAME} initialized successfully")

    def load_commands(self):
        """Load commands from configuration file."""
        try:
            config_path = Path(__file__).parent / 'commands.json'
            with open(config_path, 'r') as f:
                data = json.load(f)
                return data['commands']
        except Exception as e:
            self.speak(f"Error loading commands: {str(e)}")
            return []

    def speak(self, text):
        """Convert text to speech."""
        print(f"[{ASSISTANT_NAME}]: {text}")
        if engine is None:
            return
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"[Error] Text-to-speech error: {str(e)}")

    def listen(self):
        """Listen for voice input and convert to text."""
        if not HAS_SPEECH_RECOGNITION:
            print("[Listening...] (Text mode - type your command)")
            try:
                text = input("[You]: ").strip()
                return text.lower() if text else None
            except EOFError:
                return None

        try:
            with sr.Microphone() as source:
                print("[Listening...]")
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = recognizer.listen(source, timeout=10)
                
            try:
                text = recognizer.recognize_google(audio)
                print(f"[You]: {text}")
                return text.lower()
            except sr.UnknownValueError:
                self.speak("I couldn't understand what you said. Can you please repeat?")
                return None
            except sr.RequestError as e:
                self.speak(f"Error with the speech recognition service: {str(e)}")
                return None
        except sr.RequestError:
            self.speak("Microphone not available")
            return None
        except Exception as e:
            self.speak(f"Error occurred: {str(e)}")
            return None

    def process_command(self, text):
        """Process the recognized command."""
        if not text:
            return

        # Match command keywords
        for command in self.commands:
            for keyword in command['keywords']:
                if keyword in text:
                    action = command['action']
                    self.execute_action(action, text)
                    return

        # Fallback for unrecognized input
        self.speak("I'm not sure how to help with that. Try saying 'hello' or ask me to open an app, search the web, or tell you the time.")

    def execute_action(self, action, text):
        """Execute the appropriate action."""
        actions = {
            'open_app': self.open_app,
            'web_search': self.web_search,
            'tell_time': self.tell_time,
            'tell_date': self.tell_date,
            'get_weather': self.get_weather,
            'greet': self.greet,
            'show_commands': self.show_commands,
            'tell_name': self.tell_name,
            'exit_app': self.exit_app,
        }

        if action in actions:
            actions[action](text)
        else:
            self.speak("This command is not supported yet")

    def open_app(self, text):
        """Open an application."""
        apps = {
            'notepad': 'notepad.exe',
            'calculator': 'calc.exe',
            'chrome': 'chrome',
            'firefox': 'firefox',
            'word': 'winword',
            'excel': 'excel',
        }

        for app_name, app_path in apps.items():
            if app_name in text:
                try:
                    subprocess.Popen(app_path)
                    self.speak(f"Opening {app_name}")
                except Exception as e:
                    self.speak(f"Could not open {app_name}: {str(e)}")
                return

        self.speak("Application not found in available apps")

    def web_search(self, text):
        """Search the web."""
        search_query = text.replace('search', '').replace('find', '').replace('look up', '').strip()
        if search_query:
            search_url = f"https://www.google.com/search?q={search_query}"
            webbrowser.open(search_url)
            self.speak(f"Searching for {search_query}")
        else:
            self.speak("What would you like me to search for?")

    def tell_time(self, text):
        """Tell the current time."""
        current_time = datetime.now().strftime("%I:%M %p")
        self.speak(f"The current time is {current_time}")

    def tell_date(self, text):
        """Tell the current date."""
        current_date = datetime.now().strftime("%A, %B %d, %Y")
        self.speak(f"Today is {current_date}")

    def get_weather(self, text):
        """Get weather information."""
        self.speak("Weather feature requires API integration. Please set up an API key.")
        # This would require an API like OpenWeatherMap

    def greet(self, text):
        """Greet the user."""
        self.speak(f"Hello! I'm {ASSISTANT_NAME}. How can I help you today?")

    def tell_name(self, text):
        """Tell the assistant's name and developer."""
        # Use a friendly, concise reply
        self.speak(f"I am {ASSISTANT_NAME}. I was developed by Yush.")

    def show_commands(self, text):
        """Show available commands."""
        self.speak("Here are the commands I can help with. I can open applications, search the web, tell you the time and date, or provide weather information.")
        self.show_help()

    def exit_app(self, text):
        """Exit the application."""
        self.speak("Goodbye! Thank you for using the voice assistant.")
        self.running = False

    def show_help(self):
        """Display available commands."""
        print("\n" + "="*60)
        print("AVAILABLE COMMANDS")
        print("="*60)
        for cmd in self.commands:
            print(f"\n{cmd['action'].upper()}")
            print(f"  Keywords: {', '.join(cmd['keywords'])}")
            print(f"  Examples: {', '.join(cmd['examples'])}")
        print("\n" + "="*60 + "\n")

    def run(self):
        """Main loop for the voice assistant."""
        self.show_help()
        self.speak("Voice assistant ready. I'm listening for your commands.")

        while self.running:
            command_text = self.listen()
            if command_text:
                self.process_command(command_text)


def main():
    """Main entry point."""
    try:
        assistant = VoiceAssistant()
        assistant.run()
    except KeyboardInterrupt:
        print("\n[Info] Voice assistant stopped by user")
    except Exception as e:
        print(f"[Error] Critical error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
