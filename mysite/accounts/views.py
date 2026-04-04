from django.shortcuts import redirect, render
from .forms import RegistrationForm, CustomLoginForm
from django.contrib.auth.views import LoginView
from django.contrib.auth import login, logout
from django.contrib import messages


def register(request):
    if request.user.is_authenticated:
        return redirect("blog:post_list")
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Добро пожаловать, {user.profile.nickname}! Вы успешно зарегистрировались.')
            return redirect("blog:post_list")
    else:
        form = RegistrationForm()
    return render(request, "accounts/register.html", {"form": form})


def logout_view(request):
    if request.method == "POST":
        logout(request)
        messages.success(request, "Вы успешно вышли")

        return redirect("accounts:login")
    return redirect("blog:post_list")


class CustomLoginView(LoginView):
    form_class = CustomLoginForm
    template_name = "accounts/login.html"

    def form_valid(self, form):
        user = form.get_user()
        messages.success(self.request, f'Добро пожаловать, {user.profile.nickname}!')
        return super().form_valid(form)


# Create your views here.
