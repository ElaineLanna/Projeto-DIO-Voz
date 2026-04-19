import os
import sounddevice as sd
from scipy.io.wavfile import write
from openai import OpenAI
import pyttsx3



# Coloque sua API Key aquios.environ["OPENAI_API_KEY"] = " coloque a chave aqui"

client = OpenAI()


def gravar_audio(arquivo="audio.wav", duracao=5, fs=44100):
    print("🎤 Fale agora...")
    audio = sd.rec(int(duracao * fs), samplerate=fs, channels=1)
    sd.wait()
    write(arquivo, fs, audio)
    print("✅ Áudio gravado!")


def transcrever_audio(arquivo="audio.wav"):
    with open(arquivo, "rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            model="gpt-4o-transcribe",
            file=audio_file
        )
    texto = transcript.text
    print(f"📝 Você disse: {texto}")
    return texto


def perguntar_chatgpt(texto):
    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Você é um assistente útil e amigável."},
            {"role": "user", "content": texto}
        ]
    )
    resposta_texto = resposta.choices[0].message.content
    print(f"🤖 Resposta: {resposta_texto}")
    return resposta_texto


def falar(texto):
    engine = pyttsx3.init()
    engine.say(texto)
    engine.runAndWait()


def main():
    while True:
        try:
            input("\nPressione ENTER para falar (ou Ctrl+C para sair)...")

            gravar_audio()
            texto = transcrever_audio()
            resposta = perguntar_chatgpt(texto)
            falar(resposta)

        except KeyboardInterrupt:
            print("\n👋 Encerrando...")
            break


if __name__ == "__main__":
    main()