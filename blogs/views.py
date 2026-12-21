from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BlogPostForm
from .models import BlogPost


def index(request):
    """首页：所有人可见，按日期从新到旧列出全部文章。"""
    posts = BlogPost.objects.select_related("owner").all()
    return render(request, "blogs/index.html", {"posts": posts})


def post_detail(request, pk):
    """文章详情：所有人可见。"""
    post = get_object_or_404(BlogPost.objects.select_related("owner"), pk=pk)
    return render(request, "blogs/post_detail.html", {"post": post})


@login_required
def post_new(request):
    """新增文章：必须登录；作者自动设为当前登录用户。"""
    if request.method == "POST":
        form = BlogPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)  # 先不写库，补上 owner 再保存
            post.owner = request.user
            post.save()
            messages.success(request, "文章已发布。")
            return redirect("blogs:post_detail", pk=post.pk)
    else:
        form = BlogPostForm()
    return render(request, "blogs/post_form.html", {"form": form, "mode": "new"})


@login_required
def post_edit(request, pk):
    """编辑文章：必须登录，且当前用户必须是这篇文章的作者。"""
    post = get_object_or_404(BlogPost.objects.select_related("owner"), pk=pk)

    # 权限检查放在处理表单之前：不是作者就直接拒绝，GET 和 POST 都一样。
    if post.owner != request.user:
        return render(request, "blogs/403.html", {"post": post}, status=403)

    if request.method == "POST":
        form = BlogPostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "文章已保存。")
            return redirect("blogs:post_detail", pk=post.pk)
    else:
        form = BlogPostForm(instance=post)
    return render(request, "blogs/post_form.html", {"form": form, "post": post, "mode": "edit"})