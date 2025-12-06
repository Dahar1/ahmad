from celery import shared_task

@shared_task
def check_products():
    print("🕒 Checking new products...")
