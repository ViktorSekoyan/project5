from django.shortcuts import render
from .models import (
    Indexform,Contactform,ContactIndexform,Aboutindex,ContactIndex,Productindex,ProductsingleIndex,Indexindex
)
# Create your views here.

def index(request):
    Index = Indexindex.objects.first()
    if request.method == 'POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        Indexform.objects.create(
            name=name,
            email=email,
        )
        return render(request, 'success.html')
    return render(request, 'index.html',{
        'Index': Index,
    })

def about(request):
    About = Aboutindex.objects.first()
    return render(request, 'about.html',{
        'About': About
    })

def contact(request):
    Contact =  ContactIndex.objects.first()
    if request.method == 'POST': 
        name=request.POST.get('name')
        email=request.POST.get('email')
        cname=request.POST.get('name')
        cemail=request.POST.get('email')
        message=request.POST.get('message')
        ContactIndexform.objects.create(
            cname=cname,
            cemail=cemail,
        )
        Contactform.objects.create(
            name=name,
            email=email,
            message=message
        )
    return render(request, 'contact.html',{
        'Contact': Contact,
    })

def products(request):
    Product = Productindex.objects.first()
    return render(request, 'products.html',{
        'Product': Product,
    })

def single_product(request):
    Productsingle = ProductsingleIndex.objects.first()
    return render(request, 'single-product.html',{
        'Productsingle': Productsingle,
    })