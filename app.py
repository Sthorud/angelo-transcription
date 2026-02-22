import gradio as gr
from faster_whisper import WhisperModel
from docx import Document
import tempfile

model = WhisperModel("base", compute_type="int8")

def transcribe(audio):
    segments, info = model.transcribe(audio)
    text = ""
    for segment in segments:
        text += segment.text + " "

    # Création du document Word
    doc = Document()
    doc.add_heading("PROCES-VERBAL D'AUDITION", level=1)
    doc.add_paragraph(text)

    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".docx")
    doc.save(temp_file.name)

    return text, temp_file.name

interface = gr.Interface(
    fn=transcribe,
    inputs=gr.Audio(type="filepath"),
    outputs=["text", "file"],
    title="Outil de Transcription - Cabinet",
)

interface.launch()