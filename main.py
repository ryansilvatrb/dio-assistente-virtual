import speech_recognition as sr
import pyttsx3
import webbrowser

# Inicializa o motor de voz
engine = pyttsx3.init()

def speak(text):
    """Converte texto em fala (Text-to-Speech)."""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Escuta o microfone e converte fala em texto (Speech-to-Text)."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Fale algo...")
        audio = recognizer.listen(source)
    try:
        command = recognizer.recognize_google(audio, language="pt-BR")
        print(f"👉 Você disse: {command}")
        return command.lower()
    except sr.UnknownValueError:
        speak("Desculpe, não entendi o que você disse.")
        return ""
    except sr.RequestError:
        speak("Erro de conexão com o serviço de reconhecimento.")
        return ""

def process_command(command):
    """Executa ações com base no comando de voz."""
    if "youtube" in command:
        speak("Abrindo o YouTube...")
        webbrowser.open("https://www.youtube.com")
    elif "wikipedia" in command:
        speak("Abrindo a Wikipédia...")
        webbrowser.open("https://www.wikipedia.org")
    elif "farmácia" in command:
        speak("Mostrando farmácias próximas...")
        webbrowser.open("https://www.google.com/maps/search/farmácia+perto+de+mim/")
    elif "sair" in command:
        speak("Encerrando o assistente. Até logo!")
        exit()
    else:
        speak("Comando não reconhecido. Tente novamente.")

def main():
    speak("Olá! Sou seu assistente virtual. Diga um comando.")
    while True:
        command = listen()
        if command:
            process_command(command)

if __name__ == "__main__":
    main()
