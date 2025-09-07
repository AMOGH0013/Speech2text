from fastapi import UploadFile
from models.whisper_model import transcribe_audio
import aiofiles

async def save_upload_file(upload_file: UploadFile, destination: str) -> None:
    """Save uploaded file asynchronously."""
    async with aiofiles.open(destination, "wb") as out_file:
        content = await upload_file.read()
        await out_file.write(content)

def transcribe_file(file_path: str) -> str:
    """Transcribe a local audio file."""
    return transcribe_audio(file_path)
