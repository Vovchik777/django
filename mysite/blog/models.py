import os
import uuid

from django.db import models
from django.contrib.auth.models import User
from uuslug import uuslug


# Create your models here.
class Category(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


def post_image_path(instance, filename):
    ext = filename.split(".")[-1]
    filename = f"{uuid.uuid4().hex}.{ext}"
    return os.path.join("post_images", filename)


class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    slug = models.SlugField(blank=True)
    image = models.ImageField(upload_to=post_image_path, null=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    categories = models.ManyToManyField(Category)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(
                fields=['-created_at'],
                name='active_posts_created_idx',
                condition=models.Q(deleted_at__isnull=True),
            ),
        ]
        verbose_name = "Пост"
        verbose_name_plural = "Посты"

    def save(self, *args, **kwargs):
        if not self.slug or self.slug == '':  # проверяем и на None, и на пустую строку
            self.slug = uuslug(self.title, instance=self)
        
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
