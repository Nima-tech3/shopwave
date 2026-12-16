from django import template
from django.utils.safestring import mark_safe
import markdown

register = template.Library()

@register.filter
def markdown_format(value):
    return mark_safe(markdown.markdown(value or ""))