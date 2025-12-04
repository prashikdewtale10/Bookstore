from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin
from .models import Profile


# Inline profile model
class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name_plural = "Profile"


# Updated User admin


class CustomUserAdmin(UserAdmin):
    inlines = [ProfileInline]


# Unregister default user admin
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
