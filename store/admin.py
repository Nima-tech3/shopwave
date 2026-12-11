from django.contrib import admin
from .models import *

# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'created', 'status', 'price']
    ordering = ['name', 'created']
    list_filter = ['status', 'created', 'category']
    search_fields = ['name', 'description']
    raw_id_fields = ['category']
    date_hierarchy = 'created'
    prepopulated_fields = {"slug": ['name']}
    list_editable = ['status', 'price']

@admin.register(ContactMessage)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject', 'phone']


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
        "product",
        "user",
        "rating",
        "is_approved",
        "created_at"
    )

    list_filter = ("is_approved", "rating", "created_at")
    search_fields = (
        "product_name",
        "user_username",
        "comment"
    )

    list_editable = ["is_approved"]
