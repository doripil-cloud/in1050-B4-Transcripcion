import gradio as gr
from transformers import pipeline

# 1. Cargar ambos pipelines una sola vez al iniciar la app
transcriptor = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-small",
)

resumidor = pipeline(
    "summarization",
    model="MHkhan50/newssum-bart-base-bbc",
)


def procesar_audio(audio):
    if audio is None:
        return "Por favor, sube un archivo de audio.", ""

    # Paso 1: Audio -> Texto
    transcripcion = transcriptor(audio)["text"].strip()
    if not transcripcion:
        return "No se detectó voz en el audio.", ""

    # Paso 2: Texto -> Resumen
    # Ajustamos max_new_tokens según la longitud para evitar advertencias en textos cortos
    palabras = len(transcripcion.split())
    max_tokens = min(320, max(30, palabras * 2))

    resumen = resumidor(
        transcripcion,
        num_beams=4,
        max_new_tokens=max_tokens,
        no_repeat_ngram_size=3,
    )[0]["summary_text"]

    return transcripcion, resumen


demo = gr.Interface(
    fn=procesar_audio,
    inputs=gr.Audio(type="filepath", label="Sube tu audio"),
    outputs=[
        gr.Textbox(label="Transcripción completa", lines=6),
        gr.Textbox(label="Resumen", lines=5),
    ],
    title="Transcriptor y Resumidor de Audio",
    description="Transcribe el audio con Whisper Small y resume el texto con BART.",
)

demo.launch()
