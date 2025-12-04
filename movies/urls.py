from django.urls import path
from .views import (
    index,
    show_movie,
    create_review,
    edit_review,
    delete_review,
    show_franchise,
)

urlpatterns = [
    path(
        "",
        index,
        name="movies.index",
    ),
    path(
        "<int:id>/",
        show_movie,
        name="movies.show",
    ),
    path(
        "<int:id>/review/create",
        create_review,
        name="movies.create_review",
    ),
    path(
        "<int:id>/review/<int:review_id>/edit/",
        edit_review,
        name="movies.edit_review",
    ),
    path(
        "<int:id>/review/<int:review_id>/delete/",
        delete_review,
        name="movies.delete_review",
    ),
    path(
        "franchise/<str:slug>",
        show_franchise,
        name="franchise.detail",
    ),
]
