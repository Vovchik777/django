from django.shortcuts import redirect
from django.urls import path

from . import views

app_name = "blog"

urlpatterns = [
    path("", lambda request: redirect("post_list/")),
    path("post_list/", views.PostListView.as_view(), name="post_list"),
    path("<int:pk>/", views.PostDetailView.as_view(), name="post_detail"),
    path("create/", views.create_form, name="post_create"),
]
