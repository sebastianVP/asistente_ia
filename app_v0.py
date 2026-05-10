import os
from faster_whisper import WhisperModel
2
model = WhisperModel("base")

audio_file = open("audio.mp3","rb")
print(audio_file)
segments, info = model.transcribe(audio_file)

texto = " ".join(segment.text.strip() for segment in segments)

print(texto)


