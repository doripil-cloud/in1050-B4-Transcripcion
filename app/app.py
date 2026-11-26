import gradio as gr
from transformers import pipeline
# Cargar el modelo Whisper Small
transcriptor = pipeline(
   "automatic-speech-recognition",
   model="openai/whisper-small"
)
def transcribir(audio):
   if audio is None:
       return "Por favor, sube un archivo de audio."
   resultado = transcriptor(audio)
   return resultado["text"]
demo = gr.Interface(
   fn=transcribir,
   inputs=gr.Audio(type="filepath", label="Sube tu audio"),
   outputs=gr.Textbox(label="Transcripción"),
   title="Transcriptor de audio con Whisper Small",
   description="Sube un audio y obtén su transcripción en texto."
)
demo.launch()