from django.shortcuts import render , redirect
from post.models import Post
from django.http.response import HttpResponse
from django.http.request import HttpRequest
from post.form import PostForm , PostModelForm
from django.views.generic import DetailView, UpdateView, DeleteView, ListView , CreateView
from django.urls import reverse, reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin


def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

# def post_list(request):
#     posts = Post.objects.all()

#     return render(request, 'posts/post_list.html', context={'posts': posts})


class PostListView(ListView):
    model = Post
    template_name = 'posts/post_list.html'
    context_object_name = 'posts'


# def post_detail(request, pk):
#     post = Post.objects.get(pk=pk)
#  return render(request, 'posts/post_detail.html',context={'post': post})


class PostDetailView(DetailView):
    model = Post
    template_name = "posts/post_detail.html"
    context_object_name ="post"

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    template_name = "posts/post_create.html"
    form_class = PostModelForm
    success_url = reverse_lazy("post_list")

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)


# def post_create(request: HttpRequest):
#     if request.method == "POST":
#         form = PostForm(request.POST, request.FILES)
#         if form.is_valid():
#             cleaned_data = form.cleaned_data

#             post = Post(
#                 title=cleaned_data.get('title'),
#                 content=cleaned_data.get('content'),
#                 image=cleaned_data.get('image'),
#                 rate=cleaned_data.get('rate')
#             )
#             post.save()

#             return redirect("post_list")
#         return render(request, 'posts/post_create.html', context ={"errors": form.errors})
#     return render(request, 'posts/post_create.html')


class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    template_name = "posts/post_update.html"
    form_class = PostModelForm
    context_object_name = "post"

    def get_success_url(self):
        return reverse("post_detail", kwargs={"pk": self.object.pk})  # type: ignore

# def post_update(request, pk):
#     post = Post.objects.get(pk=pk)

#     if request.method == "POST":
#         title = request.POST.get('title')
#         content = request.POST.get('content')
#         rate = request.POST.get('rate')

#         if request.FILES.get('image'):
#             post.image = request.FILES.get('image')

#         post.save()

#         return redirect("post_detail", pk=post.pk)

#     return render(request, 'posts/post_update.html', {"post": post})


# def post_delete(request, pk):
#     post = Post.objects.get(pk=pk)

#     if request.method == "POST":
#         post.delete()

#         return redirect("post_list")

#     return render(request, 'posts/post_delete.html', {"post": post})


class PostDeleteView(DeleteView):
    model = Post
    template_name = "posts/post_delete.html"
    success_url = reverse_lazy("post_list")


# HTTP-методы и их назначение:
# GET	Получение данных	Открыть страницу со статьями
# POST	Отправка данных на сервер	Отправить форму регистрации
# PUT	Полное обновление данных	Изменить профиль пользователя
# PATCH	Частичное обновление данных	Изменить только email
# DELETE	Удаление данных	Удалить статью
# HEAD	Получить только заголовки ответа	Проверка существования страницы
# OPTIONS	Узнать поддерживаемые методы	API-запросы
