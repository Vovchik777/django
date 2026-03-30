from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User


from .models import Profile
from blog.models import Post


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    editable = ("nickname",)
    list_display = ("user", "nickname")


admin.site.register(Post)
