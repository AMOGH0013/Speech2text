import whisper

def load_model():
    model = whisper.load_model("base")  # You can change the model size if needed (e.g., "small", "large")
    return model

def transcribe_audio(model, audio_path):
    result = model.transcribe(audio_path)
    return result["text"]
