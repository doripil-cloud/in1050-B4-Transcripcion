# Proyecto integrador: Transcripción de audio con Whisper Small

**Materia:** IN1050 · Herramientas de Procesamiento para IA  
**Institución:** Ibero León  
**Periodo:** Otoño 2026  
**Equipo:** B4

## 1. Descripción del proyecto

Este proyecto consiste en desarrollar una aplicación capaz de convertir archivos de audio en texto utilizando **Whisper Small**, un modelo de inteligencia artificial desarrollado por OpenAI para el reconocimiento automático del habla.

La aplicación permite subir un archivo de audio y obtener su transcripción de manera automática, facilitando la conversión de información hablada a texto.

## 2. Objetivo

Desarrollar una herramienta sencilla que permita transformar audio en texto mediante un modelo de reconocimiento de voz, con el propósito de explorar cómo funcionan los modelos de inteligencia artificial aplicados al procesamiento del lenguaje natural.

## 3. Modelo utilizado

**Whisper Small**

Whisper es un modelo de reconocimiento automático del habla que puede procesar audio y generar una transcripción escrita.

Se eligió la versión Small para trabajar con un modelo que permita realizar transcripciones sin utilizar una versión de mayor tamaño.

- **Modelo:** `openai/whisper-small`
- **Tipo de tarea:** Reconocimiento automático del habla (Automatic Speech Recognition).
- **Biblioteca:** Transformers.
- **Interfaz:** Gradio.
- **Plataforma de publicación:** Hugging Face Spaces.

## 4. ¿Cómo funciona?

1. El usuario carga un archivo de audio.
2. La aplicación recibe el archivo.
3. Whisper Small procesa el audio y reconoce las palabras.
4. El modelo genera el texto correspondiente.
5. La aplicación muestra la transcripción al usuario.

## 5. Diagrama de funcionamiento

```mermaid
flowchart TD
    A(["Archivo de audio"]) --> B["Carga del archivo"]
    B --> C["Whisper Small"]
    C --> D["Procesamiento y reconocimiento del habla"]
    D --> E["Conversión de voz a texto"]
    E --> F(["Transcripción final"])
```

## 6. Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| Python | Lenguaje de programación |
| Whisper Small | Reconocimiento de voz |
| Transformers | Carga y ejecución del modelo |
| Gradio | Interfaz de usuario |
| Hugging Face Spaces | Publicación de la aplicación |
| ZeroGPU | Acceso a recursos de GPU para procesar audio |

## 7. Aplicación

La aplicación permite cargar un archivo de audio y obtener su contenido en texto.

**Enlace a la aplicación:** [https://huggingface.co/spaces/doripil/whisper-small-transcriptor]

## 8. Estructura del repositorio

```text
in1050-B4-Transcripcion/
│
├── app/
│   ├── app.py
│   └── requirements.txt
│
├── docs/
│   └── Documentación e investigación
│
├── equipo/
│   └── Información de los integrantes
│
└── README.md
```

## 9. Consideraciones y riesgos

Aunque la herramienta facilita la conversión de audio a texto, las transcripciones pueden contener errores, especialmente cuando existen ruidos de fondo, varias personas hablando o pronunciaciones poco claras.

También es importante considerar la privacidad de los audios, ya que pueden contener información personal o conversaciones que requieren autorización para ser procesadas.

## 10. Integrantes y colaboración

En esta sección se describen las actividades y aportaciones de cada integrante durante el desarrollo del proyecto.

## 11. Próximos pasos

- Realizar pruebas con diferentes archivos de audio.
- Revisar la precisión de las transcripciones.
- Documentar los resultados obtenidos.
- Identificar posibles mejoras para la aplicación.

## 12. Referencias

- [Whisper – OpenAI](https://openai.com/index/whisper/)
- [Whisper Small – Hugging Face](https://huggingface.co/openai/whisper-small)
- [Documentación de Transformers](https://huggingface.co/docs/transformers/index)
- [Documentación de Gradio](https://www.gradio.app/docs)
