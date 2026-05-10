from flask import Flask, render_template, request, jsonify
import os
from faster_whisper import WhisperModel
from openai import OpenAI
from dotenv import load_dotenv
import json
from gtts import gTTS
from playsound import playsound


model = WhisperModel("base")

app = Flask(__name__)

UPLOAD_FOLDER = "audios"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)



load_dotenv()

print("Mi primer agente de IA")

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url=os.getenv("DEEPSEEK_BASE_URL")
)




@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():

    audio = request.files.get("audio")

    if not audio:
        return jsonify({
            "error": "No se recibió audio"
        }), 400

    ruta = os.path.join(
        UPLOAD_FOLDER,
        "audio.mp3"
    )

    audio.save(ruta)

    audio_file = open(ruta,"rb")
    print(audio_file)
    segments, info = model.transcribe(audio_file)

    texto = " ".join(segment.text.strip() for segment in segments)
    print(texto)

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages= [
                {"role":"system","content":"Eres un asistente amistoso, hablas en español, eres de Peru, brinda respuestas cortas, tienes voz incorporada"},
                {"role":"user","content":texto}
        ]
    )

    message = response.choices[0].message
    texto   = message.content

    tts = gTTS(text=texto, lang="es")

    enviado=     os.path.join(
        UPLOAD_FOLDER,
        "response.mp3"
    )
    tts.save(enviado)
    playsound(enviado)


    return jsonify({
        "mensaje": "Audio grabado",
        "texto": texto
    })

if __name__ == "__main__":
    app.run(debug=True)