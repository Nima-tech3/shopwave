from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, Http404
from . models import *
from .forms import ContactForm
from django.core.paginator import Paginator
from django.db.models import Avg, Count
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import ReviewForm







# Create your views here.

def index(request):
    return HttpResponse("index")



def product_list(request):
    products = Product.available_products.all()

    paginator = Paginator(products, 2)

    page_number = request.GET.get('page', 1)

    products = paginator.get_page(page_number)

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
            return redirect("store:index")
    else:
        form = ContactForm()
    return render(request, "forms/contact.html", {'form':form})



def product_reviews(request, id):
    product = get_object_or_404(
        Product,
        id=id
    )

    reviews = product.reviews.filter(
        is_approved=True
    ).select_related("user")

    rating_data = reviews.aggregate(
        average=Avg("rating"),
        total=Count("id")
    )

    user_review = None

    if request.user.is_authenticated:
        user_review = Review.objects.filter(
            product=product,
            user=request.user
        ).first()

    context = {
        "product": product,
        "reviews": reviews,
        "average_rating": rating_data["average"] or 0,
        "total_reviews": rating_data["total"],
        "review_form": ReviewForm(),
        "user_review": user_review,
    }

    return render(
        request,
        "store/detail.html",
        context
    )


@login_required
def create_review(request, id):
    product = get_object_or_404(
        Product,
        id=id
    )

    existing_review = Review.objects.filter(
        product=product,
        user=request.user
    ).first()

    if existing_review:
        messages.warning(
            request,
            "You have already reviewed this product."
        )
        return redirect(
            "store:product_detail",
            id=product.id
        )

    if request.method == "POST":
        form = ReviewForm(request.POST)

        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.user = request.user
            review.save()

            messages.success(
                request,
                "Your review has been submitted!"
            )

            return redirect(
                "store:product_detail",
                id=product.id
            )

    else:
        form = ReviewForm()

    return render(
        request,
        "store/review_form.html",
        {
            "form": form,
            "product": product,
            "page_title": "Write a Review",
        }
    )


@login_required
def edit_review(request, review_id):
    review = get_object_or_404(
        Review.objects.select_related("product"),
        id=review_id,
        user=request.user
    )

    if request.method == "POST":
        form = ReviewForm(
            request.POST,
            instance=review
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your review has been updated!"
            )

            return redirect(
                "product_detail",
                id=review.product.id
            )

    else:
        form = ReviewForm(instance=review)

    return render(
        request,
        "store/review_form.html",
        {
            "form": form,
            "product": review.product,
            "page_title": "Edit Your Review",
        }
    )


@login_required
def delete_review(request, review_id):
    review = get_object_or_404(
        Review.objects.select_related("product"),
        id=review_id,
        user=request.user
    )

    product_slug = review.product.slug

    if request.method == "POST":
        review.delete()

        messages.success(
            request,
            "Your review has been deleted."
        )

        return redirect(
            "product_detail",
            id=product_slug
        )

    return render(
        request,
        "store/review_confirm_delete.html",
        {"review": review}
    )
