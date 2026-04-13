from django.shortcuts import redirect
from django.urls import path

from . import views

app_name = "blog"

urlpatterns = [
    path("", lambda request: redirect("post_list/")),
    path("post_list/", views.PostListView.as_view(), name="post_list"),
    path("create/", views.create_form, name="post_create"),
    path("<str:slug>/", views.PostDetailView.as_view(), name="post_detail"),
    path("<str:slug>/like/", views.like_post, name="like_post"),
    path("<str:slug>/comment/", views.add_comment, name="add_comment"),
]
