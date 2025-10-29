from app.celery_worker import celery_app
from app.ocr import extract_text

@celery_app.task(bind=True)
def process_invoice_task(self, file_path: str):
    text = extract_text(file_path)
    # Optional: save to DB or file
    os.remove(file_path)  # Remove temp file after processing
    return {"invoice_text": text}
