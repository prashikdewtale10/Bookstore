from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Franchise(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    established_year = models.IntegerField(blank=True, null=True)
    origin_country = models.CharField(max_length=100, blank=True, null=True)
    type = models.CharField(
        max_length=20,
        choices=[
            ("universe", "Universe"),
            ("studio", "Studio"),
            ("series", "Series"),
        ],
        default="universe",
    )
    logo = models.ImageField(upload_to="franchise_logos/", blank=True, null=True)
    banner = models.ImageField(upload_to="franchise_banners/", blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    official_site = models.URLField(blank=True, null=True)
    instagram = models.URLField(blank=True, null=True)
    twitter = models.URLField(blank=True, null=True)
    youtube = models.URLField(blank=True, null=True)
    tags = models.CharField(max_length=255, blank=True)
    average_rating = models.FloatField(default=0.0)

    def __str__(self):
        return self.name


class Genre(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Movie(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    price = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to="movies_images/")

    # Recently added fields
    genre = models.ForeignKey(
        Genre,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    director = models.CharField(max_length=255, blank=True)
    cast = models.TextField(blank=True)
    language = models.CharField(max_length=50, default="English")
    franchise = models.ForeignKey(
        Franchise,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    release_year = models.DateField(
        blank=True,
        null=True,
    )
    rating = models.FloatField(default=0)
    stock = models.PositiveIntegerField(default=1)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("movies.show", {"id": self.pk})


class Review(models.Model):
    id = models.AutoField(primary_key=True)
    comment = models.CharField(max_length=255)
    date = models.DateTimeField(auto_now_add=True)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(
        default=5, choices=[(i, i) for i in range(1, 6)]
    )

    class Meta:
        unique_together = ("movie", "user")

    def __str__(self):
        return self.movie.name
