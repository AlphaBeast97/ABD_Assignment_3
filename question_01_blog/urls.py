from django.urls import path

from . import views

app_name = "blog"

urlpatterns = [
    path("", views.post_list, name="post_list"),
    path("<int:year>/", views.posts_by_year, name="posts_by_year"),
    path(
        "<int:year>/<int:month>/",
        views.posts_by_month,
        name="posts_by_month",
    ),
    path("<slug:slug>/", views.post_detail, name="post_detail"),
]
