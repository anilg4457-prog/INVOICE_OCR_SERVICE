import os
from fastapi import FastAPI, UploadFile, File
from celery.result import AsyncResult
from app.celery_worker import celery_app
from app.tasks.ocr_tasks import process_invoice_task

app = FastAPI(title="Invoice OCR Service", version="0.1.0")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/upload-invoice")
async def upload_invoice(file: UploadFile = File(...)):
    # Save uploaded file to disk
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    # Send file path to Celery
    task = process_invoice_task.delay(file_path)
    return {"message": "Processing started", "task_id": task.id}


@app.get("/task-status/{task_id}")
async def get_task_status(task_id: str):
    task_result = AsyncResult(task_id, app=celery_app)
    result_data = task_result.result if task_result.ready() else None
    return {"task_id": task_id, "status": task_result.status, "result": result_data}
