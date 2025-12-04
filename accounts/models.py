from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15, blank=True, null=True)
    bio = models.TextField(max_length=255)
    image = models.ImageField(upload_to="profiles/", default="default.png")

    def __str__(self):
        return f"{self.user.username}'s Profile"

    @property
    def initials(self):
        first_name_initial = (
            self.user.first_name[:1].upper() if self.user.first_name else ""
        )
        last_name_initial = (
            self.user.last_name[:1].upper() if self.user.last_name else ""
        )
        return first_name_initial + last_name_initial
