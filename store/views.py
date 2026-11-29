from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, Http404
from . models import Product
from django.core.paginator import Paginator
from django.views.generic import ListView, DetailView

# Create your views here.

def index(request):
    return HttpResponse("index")


# def product_list(request):
#     products = Product.available_products.all()
#     paginator = Paginator(products, 2)
#     page_number = request.GET.get('page', 1) # changed 'products' to 'page'
#     products = paginator.page(page_number)

#     context = {
#         'products': products,
#     }

#     return render(request, 'store/list.html', context)

class ProductListView(ListView):
    queryset = Product.available_products.all()
    context_object_name = "products"
    paginate_by = 3
    template_name = "store/list.html"





# def product_detail(request, id):
#     product = get_object_or_404(Product.available_products, id=id)
#     context = {
#             'product': product,
#         }
    
#     return render(request, 'store/detail.html', context)


class ProductDetailView(DetailView):
    model = Product
    template_name = "store/detail.html"
