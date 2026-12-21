from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from blogs.models import BlogPost

DEMO_POSTS = [
    {
        "title": "开学第一周：为什么我决定开始写博客",
        "text": (
            "这学期给自己定了一个小目标：把学习过程写下来。\n\n"
            "以前学 Python 的时候，笔记总是散落在各个文件里，过一阵子就找不到了。"
            "开这个博客，一是为了逼自己把知识点讲清楚，二是希望能和同样在学编程的同学交流。\n\n"
            "接下来我会主要写三类内容：Python 基础与踩坑记录、Django 学习笔记，还有校园里的观察和随手记。"
        ),
        "days_ago": 3,
    },
    {
        "title": "Django 入门笔记：从请求到页面",
        "text": (
            "今天把 Django 的请求流程重新梳理了一遍。\n\n"
            "浏览器访问一个地址，Django 先根据 urls.py 找到对应的视图函数；"
            "视图负责准备数据，再交给模板渲染成 HTML 返回给浏览器。"
            "数据则通过模型（Model）保存到数据库里。\n\n"
            "我印象最深的是模板里的循环和条件判断，它们让页面可以跟着数据变化。"
            "下一步准备把用户登录和文章的作者权限也加上，这样每个人就只能修改自己写的文章了。"
        ),
        "days_ago": 1,
    },
]


class Command(BaseCommand):
    help = "创建演示账号（mina 超级用户 / kai 普通用户）和两篇示例文章；可重复执行。"

    def handle(self, *args, **options):
        User = get_user_model()

        mina, mina_created = User.objects.get_or_create(
            username="mina",
            defaults={"is_staff": True, "is_superuser": True},
        )
        if mina_created:
            mina.set_password("mina123456")
            mina.save()
            self.stdout.write(self.style.SUCCESS("已创建超级用户 mina（密码 mina123456）"))
        else:
            self.stdout.write("账号 mina 已存在，跳过创建")

        kai, kai_created = User.objects.get_or_create(
            username="kai",
            defaults={"is_staff": False, "is_superuser": False},
        )
        if kai_created:
            kai.set_password("kai123456")
            kai.save()
            self.stdout.write(self.style.SUCCESS("已创建普通用户 kai（密码 kai123456）"))
        else:
            self.stdout.write("账号 kai 已存在，跳过创建")

        if BlogPost.objects.filter(owner=mina).exists():
            self.stdout.write("mina 的文章已存在，跳过创建示例文章")
            return

        now = timezone.now()
        for item in DEMO_POSTS:
            post = BlogPost.objects.create(
                title=item["title"],
                text=item["text"],
                owner=mina,
            )
            # auto_now_add 会自动写入当前时间，这里再改成几天前，方便展示日期倒序
            BlogPost.objects.filter(pk=post.pk).update(
                date_added=now - timedelta(days=item["days_ago"])
            )
            self.stdout.write(self.style.SUCCESS(f"已创建文章：{item['title']}"))