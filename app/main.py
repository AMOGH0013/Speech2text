from fastapi import FastAPI, UploadFile, File
from fastapi.responses import HTMLResponse
from celery.result import AsyncResult
from transcriber import save_upload_file
from .tasks import transcribe_task
import uuid
import os

app = FastAPI()


@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <html>
        <head>
            <title>Whisper Transcriber</title>
        </head>
        <body style="font-family: sans-serif; padding: 2em;">
            <h2>Upload an Audio File for Transcription</h2>
            <form action="/transcribe/" enctype="multipart/form-data" method="post">
                <input type="file" name="file" accept="audio/*" required><br><br>
                <input type="submit" value="Transcribe">
            </form>
        </body>
    </html>
    """


@app.post("/transcribe/", response_class=HTMLResponse)
async def transcribe_audio(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())
    file_path = f"temp_{file_id}_{file.filename}"
    await save_upload_file(file, file_path)

    task = transcribe_task.delay(file_path)

    return f"""
    <html>
        <head><title>Transcription Submitted</title></head>
        <body style="font-family: sans-serif; padding: 2em;">
            <h2>Transcription Submitted!</h2>
            <p>Task ID: <code>{task.id}</code></p>
            <p>Check status at: <a href="/status/{task.id}">/status/{task.id}</a></p>
        </body>
    </html>
    """


@app.get("/status/{task_id}", response_class=HTMLResponse)
def check_status(task_id: str):
    result = AsyncResult(task_id)
    if result.state == "PENDING":
        return f"<h3>Status: {result.state}</h3><p>Try again in a moment...</p>"
    elif result.state == "SUCCESS":
        return f"""
        <html>
            <head><title>Transcription Result</title></head>
            <body style="font-family: sans-serif; padding: 2em;">
                <h2>Transcription:</h2>
                <p style="white-space: pre-wrap;">{result.result}</p>
                <a href="/">← Transcribe another</a>
            </body>
        </html>
        """
    else:
        return f"<h3>Status: {result.state}</h3><p>{result.info}</p>"
