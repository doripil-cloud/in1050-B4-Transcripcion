# Transcriptor y Resumidor Inteligente de Audio

**Proyecto integrador · Herramientas de IA**  
**Grupo:** B1 · **Equipo:** 4

## Problemática

Los estudiantes que graban clases extensas suelen invertir mucho tiempo en volver a escuchar las grabaciones para localizar información importante. Esto dificulta el repaso rápido de los contenidos y el estudio previo a exámenes.

Nuestro proyecto busca resolver esta situación mediante inteligencia artificial. La aplicación permite subir un archivo de audio, generar automáticamente una transcripción completa y posteriormente crear un resumen de los puntos más importantes, reduciendo significativamente el tiempo necesario para revisar una grabación.

Para conocer más sobre el problema, consulta nuestra [investigación completa](docs/investigacion.md).

---

## Integrantes

| Nombre | Función en el equipo |
|----------|----------|
| Fernanda Narahi Rayas Flores | Desarrollo del modelo de transcripción |
| Paulina Alejandra Ramírez Olmos | Desarrollo colaborativo del procesamiento de audio |
| Luciano Nery Reynoso Orozco | Integración de modelos y despliegue |
| Jorge Andrés Ruiz López | Desarrollo y publicación de la aplicación |

---

# 1. Caso de uso

La aplicación está dirigida principalmente a estudiantes que graban clases largas o con gran cantidad de contenido teórico y posteriormente necesitan consultar la información de forma rápida.

### Entrada

- Archivo de audio (MP3, WAV o M4A).

### Salida

- Transcripción completa del audio.
- Resumen automático de los puntos más importantes.

## Cómo funciona

```mermaid
flowchart TD
    A[Archivo de audio] --> B[Whisper Small]
    B --> C[Transcripción completa]
    C --> D[BART Summarizer]
    D --> E[Resumen automático]
```

---

# 2. Modelo abierto elegido

## Modelo 1: Whisper Small

| Dato | Respuesta |
|--------|----------|
| Identificador | openai/whisper-small |
| Tarea (pipeline tag) | automatic-speech-recognition |
| Número de parámetros | 244 M |
| Licencia | Apache 2.0 |
| Función | Conversión de voz a texto |

## Modelo 2: BART Summarizer

| Dato | Respuesta |
|--------|----------|
| Identificador | MHkhan50/newssum-bart-base-bbc |
| Tarea (pipeline tag) | summarization |
| Arquitectura | BART |
| Función | Generación automática de resúmenes |

---

# 3. Viabilidad de hardware

## Whisper Small

Memoria aproximada necesaria:

244,000,000 × 2 bytes ≈ 0.488 GB

### Infraestructura utilizada

- Google Colab
- GPU Tesla T4 (~15 GB VRAM)

La memoria requerida por el modelo es considerablemente menor que la memoria disponible en la GPU utilizada.

---

# 4. Riesgo ético

### Riesgos identificados

- Las grabaciones pueden contener información personal o conversaciones privadas.
- Los resúmenes automáticos pueden omitir información relevante.
- El modelo puede cometer errores de transcripción.

### Medidas de mitigación

- Solicitar autorización para procesar grabaciones.
- No almacenar los audios enviados por los usuarios.
- Utilizar la transcripción completa como referencia principal.
- Emplear el resumen únicamente como apoyo al estudio.

---

# 5. Implementación

La aplicación utiliza dos modelos de inteligencia artificial ejecutados de manera secuencial.

### Paso 1

Whisper Small convierte el audio en texto.

### Paso 2

El texto generado es enviado al modelo BART.

### Paso 3

BART genera un resumen automático conservando los puntos clave de la transcripción.

### Resultado

La aplicación devuelve:

1. La transcripción completa.
2. Un resumen de los contenidos principales.

---

# 6. Cambios realizados desde la Fase 1

Inicialmente el proyecto únicamente realizaba transcripción automática mediante Whisper Small.

Durante el desarrollo final se incorporó un segundo modelo basado en BART para generar resúmenes automáticos a partir de las transcripciones obtenidas.

Esta modificación amplió el alcance del proyecto, permitiendo no solamente convertir voz a texto sino también sintetizar la información más importante para facilitar el estudio.

---

# 7. Próximos pasos

- [ ] Mejorar la calidad del resumen.
- [ ] Incorporar soporte multilingüe.
- [ ] Permitir audios de mayor duración.
- [ ] Evaluar distintos modelos de resumen.
- [ ] Agregar exportación a PDF o Word.
- [ ] Implementar almacenamiento temporal seguro.

---

# 8. Referencias

- https://huggingface.co/openai/whisper-small
- https://github.com/openai/whisper
- https://huggingface.co/MHkhan50/newssum-bart-base-bbc
- https://arxiv.org/abs/2212.04356
- https://arxiv.org/abs/1910.13461
