from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("blog/", include("question_01_blog.urls")),
    path("", include("question_02_bookstore.urls")),
]
