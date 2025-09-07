import whisper

# Load model once
model = whisper.load_model("base")  # "small", "medium", "large" if needed

def transcribe_audio(audio_path: str) -> str:
    """Transcribe given audio file path."""
    result = model.transcribe(audio_path)
    return result["text"]
