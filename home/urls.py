from django.urls import path
from .views import index, about

urlpatterns = [
    path("", index, name="home.index"),
    path("about", about, name="home.about"),
]
