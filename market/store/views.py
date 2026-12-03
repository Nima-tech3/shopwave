from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, Http404
from . models import *
from .forms import ContactForm
from django.core.paginator import Paginator

# Create your views here.

def index(request):
    return HttpResponse("index")


def product_list(request):
    products = Product.available_products.all()
    paginator = Paginator(products, 2)
    page_number = request.GET.get('page', 1) # changed 'products' to 'page'
    products = paginator.page(page_number)

    context = {
        'products': products,
    }

    return render(request, 'store/list.html', context)


def product_detail(request, id):
    product = get_object_or_404(Product.available_products, id=id)
    context = {
            'product': product,
        }
    
    return render(request, 'store/detail.html', context)

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_obj = ContactMessage.objects.create()
            cd = form.cleaned_data
            contact_obj.name = cd['name']
            contact_obj.email = cd['email']
            contact_obj.phone = cd['phone']
            contact_obj.subject = cd['subject']
            contact_obj.message = cd['message']
            contact_obj.save()
            return redirect("store:contact-us")
    else:
        form = ContactForm()
    return render(request, "forms/contact.html", {'form':form})
