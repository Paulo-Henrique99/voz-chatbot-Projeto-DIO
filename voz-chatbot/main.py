import whisper
import wave
import numpy as np
from gtts import gTTS

# Carrega modelo Whisper mais preciso
model = whisper.load_model("small")

# Abre áudio WAV manualmente
with wave.open("audio.wav", "rb") as wf:
    frames = wf.readframes(wf.getnframes())

# Converte áudio para array numérico
audio = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0

# Transcreve áudio em português
resultado = model.transcribe(audio, language="pt")

# Texto capturado
texto_usuario = resultado["text"]

print("Você disse:", texto_usuario)

# Gera resposta simulada
texto_resposta = f"Você falou: {texto_usuario}"

print("Resposta:", texto_resposta)

# Converte resposta para voz
tts = gTTS(text=texto_resposta, lang="pt")
tts.save("resposta.mp3")

print("Áudio resposta gerado com sucesso!")