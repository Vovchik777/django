import re
import uuid

from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from .models import Profile


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    nickname = forms.CharField(max_length=255, required=True, label="Ник")

    def clean_nickname(self):
        nickname = self.cleaned_data["nickname"]
        if not nickname:
            raise forms.ValidationError("Никнейм обязателен.")
        if not re.match(r"^[a-zA-Zа-яА-Я0-9_ ]+$", nickname):
            raise ValidationError("ник только из английских и русских букв и чисел")

        return nickname

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Этот email уже зарегистрирован.")
        return email

    class Meta:
        model = User
        fields = ["email", "nickname", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["nickname"].widget.attrs.update(
            {
                "placeholder": "Ваш псевдоним",
            }
        )
        self.fields["email"].widget.attrs.update(
            {
                "placeholder": "Ваш e-mail",
            }
        )

        self.fields["password1"].widget.attrs.update(
            {
                "placeholder": "Ваш пароль",
            }
        )
        self.fields["password2"].widget.attrs.update(
            {
                "placeholder": "Подтверждение пароля",
            }
        )

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]

        user.username = uuid.uuid4().hex[:16]

        if commit:
            user.save()
            Profile.objects.create(user=user, nickname=self.cleaned_data["nickname"])
        return user


class CustomLoginForm(AuthenticationForm):
    username = forms.EmailField(label="Почта", widget=forms.EmailInput)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["username"].widget.attrs.update({"placeholder": "Ваш e-mail"})
        self.fields["password"].widget.attrs.update({"placeholder": "Ваш пароль"})
