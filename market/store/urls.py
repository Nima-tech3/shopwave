from django.urls import path
from . import views

app_name = "store"

urlpatterns = [
    path('', views.index, name='index'),
    # path('products/', views.product_list, name='product_list'),
    path('products/', views.ProductListView.as_view(), name='product_list'),
    # path('products/<int:id>', views.product_detail, name='product_detail'),
    path('products/<pk>', views.ProductDetailView.as_view(), name='product_detail'),
]

