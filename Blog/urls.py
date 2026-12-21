"""URL 配置：admin 后台、Django 自带登录/退出、博客页面。"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),
    path("", include("blogs.urls")),
]