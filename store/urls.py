from django.urls import path
from . import views

app_name = "store"

urlpatterns = [
    path("", views.index, name="index"),

    path("products/", views.product_list, name="product_list"),

    # Product detail page
    path(
        "products/<int:id>/",
        views.product_reviews,
        name="product_detail"
    ),

    # Create a product reviews
    path(
        "products/<int:id>/review/",
        views.create_review,
        name="create_review"
    ),

    # Edit a review
    path(
        "reviews/<int:review_id>/edit/",
        views.edit_review,
        name="edit_review"
    ),

    # Delete a review
    path(
        "reviews/<int:review_id>/delete/",
        views.delete_review,
        name="delete_review"
    ),

    path("contact-us", views.contact_view, name="contact-us"),
    path("login/", views.customer_login, name="login"),
    path("logout/", views.customer_logout, name="logout"),
    path("wishlist/add/<int:id>/", views.add_to_wishlist, name="add_to_wishlist"),
    path("wishlist/", views.wishlist, name="wishlist"),
    path(
        "wishlist/remove/<int:id>/",
        views.remove_from_wishlist,
        name="remove_from_wishlist"
    ),
]
