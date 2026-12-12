from django import template
from ..models import Product, Review

register = template.Library()

@register.simple_tag()
def total_products():
    return Product.available_products.count()


@register.simple_tag
def total_reviews():
    return Review.objects.filter(is_approved=True).count()

@register.simple_tag
def last_product_date():
    return Product.available_products.last().created
