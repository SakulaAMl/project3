from django import forms

from .models import BlogPost


class BlogPostForm(forms.ModelForm):
    """新增和编辑共用的表单：只填标题和正文，作者由视图绑定为当前登录用户。"""

    class Meta:
        model = BlogPost
        fields = ["title", "text"]
        labels = {
            "title": "标题",
            "text": "正文",
        }
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "给这篇文章起个标题",
                    "maxlength": 200,
                }
            ),
            "text": forms.Textarea(
                attrs={
                    "rows": 12,
                    "placeholder": "写下你想分享的内容……",
                }
            ),
        }