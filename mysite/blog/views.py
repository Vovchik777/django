from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin

from django.views.generic import DetailView, ListView
from .forms import PostForm
from .models import Post


class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"

    def get_queryset(self):
        return Post.objects.filter(deleted_at__isnull=True).order_by("-created_at")


class PostDetailView(LoginRequiredMixin, DetailView):
    model = Post
    template_name = "blog/post_detail.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_author"] = self.request.user == self.object.author
        return context


@login_required
def create_form(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid() and request.user.is_authenticated:
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            form.save_m2m()  # сохраняем ManyToMany поля (categories)
            return redirect("blog:post_list")
    else:
        form = PostForm()

    return render(request, "blog/post_form.html", {"form": form})


def custom_404(request, exception):
    return render(request, "404.html", status=404)
