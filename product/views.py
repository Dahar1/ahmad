from django.shortcuts import render, redirect
from .models import Product
from .forms import ProductForm
from .tasks import notify_new_product

def product_list(request):
    products = Product.objects.all()
    return render(request, 'product/product_list.html', {'products': products})

def create_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save()
            # trigger celery task
            notify_new_product.delay(product.name)
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'product/create_product.html', {'form': form})


