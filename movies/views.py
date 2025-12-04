from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import Movie, Review, Franchise


# Create your views here.
def index(request):
    search_text = request.GET.get("search")
    if search_text:
        movies = Movie.objects.filter(name__icontains=search_text)
    else:
        movies = Movie.objects.all()
    return render(
        request,
        "movies/index.html",
        context={"movies": movies},
    )


def show_movie(request, id):
    movie = Movie.objects.get(id=id)
    reviews = Review.objects.filter(movie=movie)
    return render(
        request,
        "movies/show.html",
        context={"movie": movie, "reviews": reviews},
    )


@login_required
def create_review(request, id):
    if request.method == "POST" and request.POST["comment"] != "":
        movie = Movie.objects.get(id=id)
        user = request.user
        comment = request.POST["comment"]
        try:
            Review.objects.create(comment=comment, movie=movie, user=user)
            return redirect("movies.show", id=id)
        except Exception as e:
            print(f"Exception occurred while creating review: {e}")
    else:
        return redirect("movies.show", id=id)


@login_required
def edit_review(request, id, review_id):
    review = get_object_or_404(Review, id=review_id)
    if review.user != request.user:
        return redirect("movies.show", id=id)
    if request.method == "GET":
        return render(request, "movies/edit_review.html", {"review": review})
    elif request.method == "POST" and request.POST["comment"]:
        review.comment = request.POST["comment"]
        review.save()
        return redirect("movies.show", id=id)
    else:
        return redirect("movies.show", id=id)


@login_required
def delete_review(request, id, review_id):
    review = get_object_or_404(
        Review,
        id=review_id,
        user=request.user,
    )
    review.delete()
    return redirect("movies.show", id=id)


def show_franchise(request, slug):
    franchise = get_object_or_404(Franchise, slug=slug)
    return render(
        request,
        "movies/franchise_detail.html",
        {
            "franchise": franchise,
        },
    )
