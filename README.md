# NexusBot

A bilingual AI voice assistant built with GPT-4o-mini and Azure Cognitive Services. Supports real-time conversation in both **English and Greek**, with automatic language detection and text-to-speech audio responses.

## Features

- Conversational AI powered by OpenAI GPT-4o-mini
- Text-to-speech responses via Azure Neural Voices
- Automatic Greek / English language detection
- Per-session conversation memory
- Clean web interface — no frameworks, no dependencies
- Smart code-block handling (code is shown in chat, not read aloud)

## Tech Stack

- **Backend:** Python, Flask
- **AI:** OpenAI API (GPT-4o-mini)
- **TTS:** Azure Cognitive Services (en-US-JasonNeural / el-GR-NestorasNeural)
- **Frontend:** Vanilla HTML/CSS/JS

## Setup

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/nexusbot.git
cd nexusbot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

> **Note:** Audio playback requires [ffmpeg](https://ffmpeg.org/download.html). Add the ffmpeg binaries to your system PATH or place them in the project root.

### 3. Configure environment variables
```bash
cp .env.example .env
```
Edit `.env` and fill in your API keys:
```
OPENAI_API_KEY=your_openai_api_key
AZURE_SPEECH_KEY=your_azure_speech_key
AZURE_REGION=your_azure_region
FLASK_SECRET_KEY=any_random_string
```

### 4. Run the app
```bash
python app.py
```

Open your browser at `http://localhost:5000`

## Project Structure

```
nexusbot/
├── app.py              # Flask server and routes
├── main.py             # AI response and TTS logic
├── templates/
│   └── index.html      # Frontend interface
├── requirements.txt
├── .env.example
└── .gitignore
```

## Notes

- The `.env` file is excluded from version control. Never commit your API keys.
- Session data is stored locally in `flask_sessions/` and is excluded from git.
- Audio files (`response.wav`) are generated temporarily and overwritten on each response.
