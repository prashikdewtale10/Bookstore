from django.urls import path
from django.contrib.auth import views as auth_views

from .views import signup, login, logout, profile_edit

urlpatterns = [
    path("signup/", signup, name="accounts.signup"),
    path("login/", login, name="accounts.login"),
    path("logout/", logout, name="accounts.logout"),
    path("profile/edit/", profile_edit, name="profile.edit"),
    path(
        "password_change/",
        auth_views.PasswordChangeView.as_view(
            template_name="accounts/password_change.html"
        ),
        name="password.change",
    ),
    path(
        "password_change/done/",
        auth_views.PasswordChangeDoneView.as_view(
            template_name="accounts/password_change_done.html"
        ),
        name="password_change_done",
    ),
]
