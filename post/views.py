from django.shortcuts import render , redirect
from post.models import Post
from django.http.response import HttpResponse
from django.http.request import HttpRequest
from post.form import PostForm , PostModelForm



def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def post_list(request):
    posts = Post.objects.all()

    return render(request, 'posts/post_list.html', context={'posts': posts})

def post_detail(request, pk):
    post = Post.objects.get(pk=pk)

    return render(request, 'posts/post_detail.html',context={'post': post})

def post_create(request: HttpRequest):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            cleaned_data = form.cleaned_data

            post = Post(
                title=cleaned_data.get('title'),
                content=cleaned_data.get('content'),
                image=cleaned_data.get('image'),
                rate=cleaned_data.get('rate')
            )
            post.save()

            return redirect("post_list")
        return render(request, 'posts/post_create.html', context ={"errors": form.errors})
    return render(request, 'posts/post_create.html')

def post_update(request, pk):
    post = Post.objects.get(pk=pk)

    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')
        rate = request.POST.get('rate')

        if request.FILES.get('image'):
            post.image = request.FILES.get('image')

        post.save()

        return redirect("post_detail", pk=post.pk)

    return render(request, 'posts/post_update.html', {"post": post})

def post_delete(request, pk):
    post = Post.objects.get(pk=pk)

    if request.method == "POST":
        post.delete()

        return redirect("post_list")

    return render(request, 'posts/post_delete.html', {"post": post})





# HTTP-методы и их назначение:
# GET	Получение данных	Открыть страницу со статьями
# POST	Отправка данных на сервер	Отправить форму регистрации
# PUT	Полное обновление данных	Изменить профиль пользователя
# PATCH	Частичное обновление данных	Изменить только email
# DELETE	Удаление данных	Удалить статью
# HEAD	Получить только заголовки ответа	Проверка существования страницы
# OPTIONS	Узнать поддерживаемые методы	API-запросы
