from celery import shared_task

@shared_task
def notify_new_product(product_name):
    print(f"New product added: {product_name}")
    return f"Notification sent for {product_name}"


