from django.shortcuts import render,redirect,get_object_or_404
from .form import productForm
from .models import product
# Create your views here.
#create views for product 
def home_view(request):
    return render(request,'invapp/home.html')
def product_create(request):
    form=productForm()
    if request.method == 'POST':
        form = productForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    
    return render(request, 'invapp/product_form.html', {'form':form})
#read view for product
def product_list_view(request):
    products=product.objects.all()
    return render(request,'invapp/product_list.html',{'products':products})
#update view for product

def product_update_view(request, product_id):
    produc = product.objects.get(product_id=product_id)
    form = productForm()
    if request.method == "POST":
        form = productForm(request.POST,instance=produc)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    return render(request, 'invApp/product_form.html', {'form':form})


#delete view for product
def delete_product_view(request, product_id):
    produc = product.objects.get(product_id = product_id)
    if request.method == 'POST':
        product.delete(produc)
        return redirect('product_list')
    return render(request,'invapp/product_confirm_delete.html',{'prod':produc})
        