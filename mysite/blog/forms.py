from django import forms
from django.core.exceptions import ValidationError
from .models import Post, Comment


class PostForm(forms.ModelForm):  # форма для создания поста
    def clean_title(self):
        title = self.cleaned_data["title"]
        if "спам" in title.lower():
            raise ValidationError('Заголовок не должен содержать слово "спам"')
        if len(title) > 200:
            raise ValidationError("Заголовок не может содержать более 200 символов")
        return title

    def clean_content(self):
        content = self.cleaned_data["content"]
        if "жопа" in content.lower():
            raise ValidationError("сам ты жопа")
        return content

    class Meta:
        model = Post
        fields = ["title", "content", "image"]


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["content"]
        widgets = {"content": forms.Textarea(attrs={"rows": 4, "placeholder": "Напишите ваш комментарий...", "class": "comment-textarea"})}
