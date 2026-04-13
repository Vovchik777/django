from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import redirect, render, get_object_or_404
from django.views.generic import DetailView, ListView

from .forms import PostForm, CommentForm
from .models import Like, Post, Comment


class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"
    slug_field = "slug"  # поле модели, по которому ищем
    slug_url_kwarg = "slug"  # имя параметра в URL

    paginate_by = 10

    def get_queryset(self):
        return Post.objects.filter(deleted_at__isnull=True).order_by("-created_at")


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_author"] = self.request.user == self.object.author
        # Получаем комментарии для этого поста
        context["comments"] = self.object.comments.all()
        likes = self.object.likes.all()
        context["likes"] = likes
        # Проверяем, лайкнул ли текущий пользователь пост
        user_has_liked = False
        if self.request.user.is_authenticated:
            user_has_liked = likes.filter(user=self.request.user).exists()
        context["user_has_liked"] = user_has_liked
        return context

    def get_object(self, queryset=None):
        post = super().get_object(queryset=queryset)
        if self.request.user.is_authenticated:

            if self.request.user != post.author and self.request.user not in post.views.all():
                post.views.add(self.request.user)
                post.save()
        return post


@login_required
def create_form(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid() and request.user.is_authenticated:
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            form.save_m2m()  # сохраняем ManyToMany поля (categories)

            messages.success(request, "Пост успешно создан!")

            return redirect("blog:post_list")

    else:
        form = PostForm()

    return render(request, "blog/post_form.html", {"form": form})


@login_required
def add_comment(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            messages.success(request, "Комментарий успешно добавлен!")
            return redirect("blog:post_detail", slug=post.slug)
    else:
        form = CommentForm()
    # Если GET запрос или форма невалидна, вернемся на страницу поста
    return redirect("blog:post_detail", slug=post.slug)


@login_required
def like_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()
    return redirect("blog:post_detail", slug=post.slug)


def custom_404(request, exception):
    return render(request, "404.html", status=404)
