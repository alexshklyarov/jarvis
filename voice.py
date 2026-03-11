import io
import speech_recognition as sr
from groq import Groq
from config import grok_key

client = Groq(api_key=grok_key)
recognizer = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        print("\n[Слушаю...]")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        audio_data = audio.get_wav_data()
        audio_file = io.BytesIO(audio_data)
        audio_file.name = "audio.wav"

        transcription = client.audio.transcriptions.create(
            file=audio_file,
            model="whisper-large-v3",
            language="ru",         
            response_format="text"
        )
        
        return transcription

    except Exception as e:
        print(f"Ошибка Whisper: {e}")
        return None