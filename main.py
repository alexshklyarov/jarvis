import subprocess

from voice import listen
from speaker import speak
from grok import jarvis_brain

def open_app(app_name):
    speak(f"Открываю {app_name}")
    subprocess.run(["open", "-a", app_name])
    speak("Готово")

def start():
    speak("Я готов к работе сэр")

    while True:
        print("Жду команду")
        user_text = listen()
        #user_text = input('Пиши')
        
        if not user_text or "error" in user_text:
            continue
        data = jarvis_brain(user_text)
        if not data:
            continue

        action = data.get("action")

        if action == "open":
            target = data.get("target")
            open_app(target)
        elif action == "chat":
            response_text = data.get("text", "Я тебя понял")
            speak(response_text)

if __name__ == "__main__":
    start()
