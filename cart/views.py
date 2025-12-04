import os
from django.shortcuts import (
    render,
    get_object_or_404,
    redirect,
)
from django.contrib.auth.decorators import login_required
from django.template.loader import get_template
from django.http import HttpResponse
from django.conf import settings
from xhtml2pdf import pisa

from movies.models import Movie
from .models import Order, Item
from .utils import calculate_cart_price


def index(request):
    cart_total = 0
    movies_in_cart = []
    cart = request.session.get("cart", {})
    movies_ids = list(cart.keys())
    if movies_ids != []:
        movies_in_cart = Movie.objects.filter(id__in=movies_ids)
        cart_total = calculate_cart_price(cart, movies_in_cart)

    context = {
        "movies_in_cart": movies_in_cart,
        "cart_total": cart_total,
    }

    return render(
        request,
        "cart/index.html",
        context,
    )


def add_to_card(request, id):
    get_object_or_404(Movie, id=id)
    cart = request.session.get("cart", {})
    cart[id] = request.POST["quantity"]
    request.session["cart"] = cart
    return redirect("cart.index")


def clear_cart(request):
    request.session["cart"] = {}
    return redirect("cart.index")


@login_required
def place_purchase_order(request):
    cart = request.session.get("cart", {})
    movies_id = list(cart.keys())
    if movies_id == []:
        return redirect("cart.index")

    movies_objects = Movie.objects.filter(id__in=movies_id)
    cart_total = calculate_cart_price(cart, movies_objects)

    order = Order.objects.create(user=request.user, total=cart_total)

    item_objects = [
        Item(
            order=order,
            movie=movie,
            price=movie.price,
            quantity=cart[str(movie.id)],
        )
        for movie in movies_objects
    ]

    Item.objects.bulk_create(item_objects)

    request.session["cart"] = {}

    return render(
        request,
        "cart/purchase.html",
        {"order_id": order.id},
    )


def link_callback(uri, rel):
    # Convert static URL to absolute path
    if uri.startswith(settings.STATIC_URL):
        path = os.path.join(
            settings.STATICFILES_DIRS[0], uri.replace(settings.STATIC_URL, "")
        )
        return path

    return uri


@login_required
def generate_invoice(request, order_id):
    order = Order.objects.get(id=order_id, user=request.user)
    template = get_template("cart/invoice.html")
    html = template.render({"order": order})
    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="invoice_{order.id}.pdf"'
    pisa_status = pisa.CreatePDF(
        html,
        dest=response,
        link_callback=link_callback,
    )
    if pisa_status.err:
        return HttpResponse("Error generating PDF")
    return response
