from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login, authenticate, logout as auth_logout
from django.contrib.auth.decorators import login_required

from .forms import CustomUserCreationForm, CustomErrorList, ProfileForm


def signup(request):
    if request.method == "GET":
        form = CustomUserCreationForm()
        return render(
            request,
            "accounts/signup.html",
            {"form": form},
        )
    elif request.method == "POST":
        form = CustomUserCreationForm(
            request.POST,
            error_class=CustomErrorList,
        )
        if form.is_valid():
            form.save()
            return redirect("accounts.login")
        else:
            return render(
                request,
                "accounts/signup.html",
                {"form": form},
            )


def login(request):
    if request.method == "GET":
        return render(request, "accounts/login.html")
    elif request.method == "POST":
        user = authenticate(
            request,
            username=request.POST["username"],
            password=request.POST["password"],
        )
        if user is None:
            error = "The username or password is incorrect."
            return render(request, "accounts/login.html", {"error": error})
        else:
            auth_login(request, user)
            return redirect("home.index")


@login_required
def logout(request):
    auth_logout(request)
    return redirect("home.index")


# User Profile View
@login_required
def profile_edit(request):
    profile = request.user.profile

    if request.method == "POST":
        profile_form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile,
        )
        if profile_form.is_valid():
            profile_form.save()
            return redirect("profile.edit")
    else:
        profile_form = ProfileForm(instance=profile)
    return render(
        request,
        "accounts/profile_edit.html",
        {"form": profile_form},
    )
