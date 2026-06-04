import os
import re
import time
import warnings
from dotenv import load_dotenv
import azure.cognitiveservices.speech as speechsdk
from openai import OpenAI

warnings.filterwarnings("ignore", category=SyntaxWarning)

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Azure Speech Configuration — English and Greek voices
speech_config_en = speechsdk.SpeechConfig(
    subscription=os.getenv("AZURE_SPEECH_KEY"),
    region=os.getenv("AZURE_REGION")
)
speech_config_en.speech_synthesis_voice_name = "en-US-JasonNeural"

speech_config_gr = speechsdk.SpeechConfig(
    subscription=os.getenv("AZURE_SPEECH_KEY"),
    region=os.getenv("AZURE_REGION")
)
speech_config_gr.speech_synthesis_voice_name = "el-GR-NestorasNeural"

audio_config = speechsdk.audio.AudioOutputConfig(use_default_speaker=True)


def remove_code_snippets(text: str) -> str:
    """Strip code blocks from text before passing to TTS."""
    text = re.sub(r"```[\s\S]+?```", "[See chat for code snippet]", text)
    text = re.sub(r"`[\s\S]+?`", "[See chat for code snippet]", text)
    return text


def detect_language(text: str) -> str:
    """Detect Greek vs English based on character set."""
    if re.search(r"[α-ωΑ-Ω]", text):
        return "gr"
    return "en"


def get_response(user_input: str, chat_log: list) -> tuple[str, str | None]:
    """
    Send user input to GPT-4o-mini, synthesize the response via Azure TTS,
    and return the response text along with the audio filename (if generated).
    """
    language = detect_language(user_input)
    speech_config = speech_config_gr if language == "gr" else speech_config_en
    speech_synthesizer = speechsdk.SpeechSynthesizer(
        speech_config=speech_config,
        audio_config=audio_config
    )

    chat_log.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=chat_log
    )
    assistant_response = response.choices[0].message.content.strip()
    chat_log.append({"role": "assistant", "content": assistant_response})

    tts_text = remove_code_snippets(assistant_response)

    audio_filename = None
    if tts_text.strip():
        time.sleep(0.3)
        result = speech_synthesizer.speak_text_async(tts_text).get()
        if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
            audio_filename = "response.wav"
            with open(audio_filename, "wb") as f:
                f.write(result.audio_data)
        else:
            print(f"TTS error: {result.error_details}")

    return assistant_response, audio_filename
