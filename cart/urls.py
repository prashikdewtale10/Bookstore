from django.urls import path
from .views import (
    index,
    add_to_card,
    clear_cart,
    place_purchase_order,
    generate_invoice,
)

urlpatterns = [
    path("", index, name="cart.index"),
    path("<int:id>/add/", add_to_card, name="cart.add"),
    path("clear/", clear_cart, name="cart.clear"),
    path("purchase", place_purchase_order, name="cart.purchase"),
    path(
        "order/<uuid:order_id>/invoice/",
        generate_invoice,
        name="invoice.download",
    ),
]
