from celery import Celery

celery_app = Celery(
    "invoice_tasks",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

celery_app.autodiscover_tasks(['app.tasks'])
