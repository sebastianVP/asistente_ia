// static/script.js

let mediaRecorder;

let audioChunks = [];

const button =
    document.getElementById("recordButton");

const statusText =
    document.getElementById("status");

const resultado =
    document.getElementById("resultado");

button.addEventListener("click", async () => {

    // iniciar grabación
    if (!button.classList.contains("recording")) {

        const stream =
            await navigator.mediaDevices.getUserMedia({
                audio:true
            });

        mediaRecorder =
            new MediaRecorder(stream);

        audioChunks = [];

        mediaRecorder.start();

        button.classList.add("recording");

        button.innerText = "Detener";

        statusText.innerText = "Grabando...";

        mediaRecorder.ondataavailable = event => {
            audioChunks.push(event.data);
        };

        mediaRecorder.onstop = async () => {

            const audioBlob =
                new Blob(audioChunks, {
                    type:"audio/webm"
                });

            const formData =
                new FormData();

            formData.append(
                "audio",
                audioBlob,
                "grabacion.webm"
            );

            const response =
                await fetch("/upload", {
                    method:"POST",
                    body:formData
                });

            const data =
                await response.json();

            statusText.innerText =
                data.mensaje;

            resultado.innerText =
                data.texto;
        };

    }

    // detener grabación
    else {

        mediaRecorder.stop();

        button.classList.remove("recording");

        button.innerText = "Grabar";

        statusText.innerText = "Procesando...";
    }

});