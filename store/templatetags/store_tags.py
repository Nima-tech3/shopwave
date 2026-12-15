from django import template
from ..models import Product, Review
from django.db.models import Count, Q
from markdown import markdown
from django.utils.safestring import mark_safe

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

@register.simple_tag
def get_popular_products():
    return Product.objects.filter(
        status='available'
    ).annotate(
        review_count=Count(
            'reviews',
            filter=Q(reviews__is_approved=True)
        )
    ).filter(
        review_count__gt=0
    ).order_by('-review_count')

@register.filter(name="markdown")
def to_markdown(text):
    return mark_safe(markdown(text))


