"""
This module is created for automatically creating profiles of newly registered users.
"""

from django.db.models import signals
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile


# This get triggered every time user object get created.
@receiver(signal=signals.post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


# This runs every time when user model get saved
@receiver(signal=signals.post_save, sender=User)
def save_profile(sender, instance, **kwargs):
    instance.profile.save()
