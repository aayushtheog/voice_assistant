# Personal Voice Assistant

A Python-based voice assistant that uses speech-to-text and text-to-speech capabilities to respond to user commands.

## Features

- **Speech-to-Text**: Converts voice input to text using Google Speech Recognition API
- **Command Mapping**: Maps recognized commands to specific actions
- **Text-to-Speech**: Responds to user commands using pyttsx3
- **Robust Error Handling**: Handles microphone issues, network errors, and unrecognized speech
- **Extensible Command System**: Easy to add new commands via `commands.json`

## Supported Commands

### Open Applications
- "open notepad", "launch chrome", "open calculator"

### Web Search
- "search python tutorial", "find weather", "look up latest news"

### Time & Date
- "what time is it", "tell me the time"
- "what is the date", "tell me today's date"

### Weather
- "what is the weather", "weather today"

### Greeting
- "hello", "hi there", "hey assistant"

### Exit
- "goodbye", "exit", "quit"

## Requirements

- Python 3.7+
- Microphone
- Internet connection (for speech recognition)

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. **(Optional) For full speech-to-text support**, install audio packages:

**Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

**Linux:**
```bash
sudo apt-get install portaudio19-dev python3-dev
pip install pyaudio
```

### Note
If you skip the audio installation, the assistant will fall back to **text input mode** where you type commands instead of speaking them.

## Usage

Run the voice assistant:
```bash
python voice_assistant.py
```

The assistant will display available commands and then start listening for voice input.

## Configuration

Edit `commands.json` to add or modify commands. Each command entry should include:
- `keywords`: List of words that trigger the command
- `action`: The action to execute
- `examples`: Example phrases for the user

## Error Handling

The assistant includes error handling for:
- Microphone not available
- Network connectivity issues
- Unrecognized speech
- Unknown commands
- Application launch failures

## Extending Functionality

To add new commands:

1. Add the command to `commands.json`
2. Add a corresponding method in the `VoiceAssistant` class
3. Add the action mapping in the `execute_action` method

## Future Enhancements

- Weather API integration (OpenWeatherMap)
- Email functionality
- Calendar integration
- Task management
- Smart home control
- Natural language processing improvements
- Multi-language support

## License

MIT

## Author

Voice Assistant Project

## Support

For issues or feature requests, please open an issue in the project repository.
