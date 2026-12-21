from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import BlogPost


class BlogPublicAndAuthTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.mina = User.objects.create_user(username="mina", password="pw-mina-123")
        self.kai = User.objects.create_user(username="kai", password="pw-kai-123")
        self.post = BlogPost.objects.create(
            title="Original title",
            text="Original body",
            owner=self.mina,
        )

    # ---------- 公开页面 ----------
    def test_index_is_public_and_lists_posts(self):
        response = self.client.get(reverse("blogs:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Original title")
        self.assertContains(response, "作者 mina")

    def test_detail_is_public(self):
        response = self.client.get(reverse("blogs:post_detail", args=[self.post.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Original title")
        self.assertContains(response, "Original body")

    def test_index_orders_newest_first(self):
        old = BlogPost.objects.create(title="Oldest article", text="x", owner=self.mina)
        BlogPost.objects.filter(pk=old.pk).update(date_added=timezone.now() - timedelta(days=5))
        response = self.client.get(reverse("blogs:index"))
        html = response.content.decode()
        self.assertLess(html.find("Original title"), html.find("Oldest article"))

    # ---------- 游客需要登录 ----------
    def test_guest_is_redirected_from_new_post(self):
        response = self.client.get(reverse("blogs:post_new"))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/accounts/login/", response["Location"])

    def test_guest_cannot_create_post(self):
        response = self.client.post(
            reverse("blogs:post_new"),
            {"title": "Should not exist", "text": "no"},
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(BlogPost.objects.filter(title="Should not exist").exists())

    def test_guest_is_redirected_from_edit_post(self):
        response = self.client.get(reverse("blogs:post_edit", args=[self.post.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertIn("/accounts/login/", response["Location"])

    def test_guest_cannot_edit_post(self):
        response = self.client.post(
            reverse("blogs:post_edit", args=[self.post.pk]),
            {"title": "Hacked", "text": "Hacked"},
        )
        self.assertEqual(response.status_code, 302)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Original title")

    # ---------- 登录 / 退出 ----------
    def test_login_and_logout_flow(self):
        response = self.client.post(
            reverse("login"),
            {"username": "mina", "password": "pw-mina-123"},
        )
        self.assertRedirects(response, "/")
        self.assertEqual(self.client.get(reverse("blogs:index")).status_code, 200)
        self.assertContains(self.client.get(reverse("blogs:index")), "mina")

        response = self.client.post(reverse("logout"))
        self.assertRedirects(response, "/")

    # ---------- 作者新增 ----------
    def test_author_creates_post_and_owner_is_current_user(self):
        self.client.force_login(self.mina)
        response = self.client.post(
            reverse("blogs:post_new"),
            {"title": "New post", "text": "New body"},
        )
        self.assertEqual(response.status_code, 302)
        new_post = BlogPost.objects.get(title="New post")
        self.assertEqual(new_post.owner, self.mina)
        self.assertEqual(new_post.text, "New body")
        self.assertEqual(BlogPost.objects.count(), 2)

    def test_new_post_form_is_empty(self):
        self.client.force_login(self.mina)
        response = self.client.get(reverse("blogs:post_new"))
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "Original title")

    # ---------- 作者编辑 ----------
    def test_edit_form_is_prefilled_with_existing_values(self):
        self.client.force_login(self.mina)
        response = self.client.get(reverse("blogs:post_edit", args=[self.post.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Original title")
        self.assertContains(response, "Original body")

    def test_author_edits_same_post(self):
        self.client.force_login(self.mina)
        response = self.client.post(
            reverse("blogs:post_edit", args=[self.post.pk]),
            {"title": "Updated title", "text": "Updated body"},
        )
        self.assertEqual(response.status_code, 302)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Updated title")
        self.assertEqual(self.post.text, "Updated body")
        self.assertEqual(BlogPost.objects.count(), 1)

    # ---------- 另一个账号不能编辑 ----------
    def test_other_user_can_read_but_sees_no_edit_button(self):
        self.client.force_login(self.kai)
        detail = self.client.get(reverse("blogs:post_detail", args=[self.post.pk]))
        self.assertEqual(detail.status_code, 200)
        self.assertNotContains(detail, "编辑这篇文章")
        index = self.client.get(reverse("blogs:index"))
        self.assertNotContains(index, reverse("blogs:post_edit", args=[self.post.pk]))

    def test_other_user_get_edit_is_forbidden(self):
        self.client.force_login(self.kai)
        response = self.client.get(reverse("blogs:post_edit", args=[self.post.pk]))
        self.assertEqual(response.status_code, 403)
        self.assertContains(response, "无权修改", status_code=403)

    def test_other_user_post_edit_is_forbidden_and_post_unchanged(self):
        self.client.force_login(self.kai)
        response = self.client.post(
            reverse("blogs:post_edit", args=[self.post.pk]),
            {"title": "Hacked title", "text": "Hacked body"},
        )
        self.assertEqual(response.status_code, 403)
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Original title")
        self.assertEqual(self.post.text, "Original body")