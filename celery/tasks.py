from celery import Celery
from transcriber import transcribe_file
import os

app = Celery("tasks", broker="pyamqp://guest:guest@rabbitmq//")


@app.task
def transcribe_task(file_path: str):
    try:
        result = transcribe_file(file_path)
        return result
    finally:
        # Cleanup file after transcription
        if os.path.exists(file_path):
            os.remove(file_path)
