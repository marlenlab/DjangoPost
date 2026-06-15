from django import forms
from django.shortcuts import render , redirect
from django.http.request import HttpRequest
from django.urls import is_valid_path
from User.form import LoginForm, UserForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.db.utils import IntegrityError
from django.contrib.auth import logout
from post.models import Post
from django.contrib.auth.decorators import login_required

def register_user(request: HttpRequest):
    form = UserForm()

    if request.method == "POST":
        form = UserForm(request.POST)

        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"],
            )

            login(request, user)
            return redirect("post_list")

    return render(request, "users/register.html", {"form": form})

def login_user(request: HttpRequest):
    form = LoginForm()

    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            cleaned_data =form.cleaned_data

            user = authenticate(request,
                    username=cleaned_data["username"],
                    password=cleaned_data["password"]
                )
            if user is not None:
                login(request, user)
                return redirect("post_list")

        form.add_error(None, "Wrong username or password")

    return render(request,"users/login.html", context={"form" :form} )


def logout_user(request: HttpRequest):
    if request.user.is_authenticated:
        logout(request)
        return redirect('post_list')


@login_required
def my_posts(request):
    posts = Post.objects.filter(user=request.user)
    return render(request, "posts/my_posts.html", {"posts": posts})
