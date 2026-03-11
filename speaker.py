import torch
import numpy as np
import sounddevice as sd
import time
import ssl

# Отключаем проверку сертификатов (говорим Python: "Всё ок, я доверяю этому сайту")
ssl._create_default_https_context = ssl._create_unverified_context

device = torch.device('cpu')
torch.set_num_threads(4)
local_file = 'model.pt'

# Скачиваем модель, если её нет
import os
if not os.path.isfile(local_file):
    torch.hub.download_url_to_file('https://models.silero.ai/models/tts/ru/v4_ru.pt', local_file)

model = torch.package.PackageImporter(local_file).load_pickle("tts_models", "model")
model.to(device)

def speak(text):
    sample_rate = 48000
    speaker = 'kseniya' # 'kseniya' - самый качественный женский голос, похожий на Алису

    audio = model.apply_tts(text=text,
                            speaker=speaker,
                            sample_rate=sample_rate)

    sd.play(audio, sample_rate)
    time.sleep(len(audio) / sample_rate)
    sd.stop()

