from django.urls import path
from . import views

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('create/', views.create_product, name='create_product'),
]



# User opens the website → Django shows product list.

# User adds a new product → Django saves it in the database.

# Django tells Celery: “Run this task in the background.”

# Celery worker runs the task → prints message.

# User sees updated product list immediately → no waiting for the task.