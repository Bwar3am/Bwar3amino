from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import blog


class BlogPageTests(TestCase):
    def make_post(self):
        return blog.objects.create(title="hello", body="text", time_created=timezone.localtime().time())

    def test_home_without_posts(self):
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)

    def test_home_with_post(self):
        self.make_post()
        self.assertContains(self.client.get(reverse("home")), "hello")

    def test_missing_post_is_404(self):
        self.assertEqual(self.client.get(reverse("content", args=[999])).status_code, 404)

    def test_view_is_counted(self):
        post = self.make_post()
        self.client.get(reverse("content", args=[post.pk]))
        post.refresh_from_db()
        self.assertEqual(post.view_count, 1)


class BlogFeatureTests(TestCase):
    def setUp(self):
        self.post = blog.objects.create(title="arduino", body="## Head\n<script>bad()</script>", time_created=timezone.localtime().time())

    def test_markdown_is_rendered_and_cleaned(self):
        response = self.client.get(reverse("content", args=[self.post.pk]))
        self.assertContains(response, "<h2>Head</h2>", html=True)
        self.assertNotContains(response, "bad()")

    def test_comment_waits_for_approval(self):
        url = reverse("content", args=[self.post.pk])
        self.client.post(url, {"name": "a", "email": "a@example.com", "body": "secret words"})
        self.assertFalse(self.post.comments.get().active)
        self.assertNotContains(self.client.get(url), "secret words")

    def test_search(self):
        self.assertContains(self.client.get(reverse("home"), {"q": "ardu"}), "arduino")
        self.assertContains(self.client.get(reverse("home"), {"q": "zzz"}), "Nothing found")

    def test_only_staff_can_write(self):
        data = {"title": "new one", "body": "text"}
        self.client.force_login(User.objects.create_user("normal"))
        self.client.post(reverse("write"), data)
        self.assertFalse(blog.objects.filter(title="new one").exists())
        self.client.force_login(User.objects.create_user("boss", is_staff=True))
        self.client.post(reverse("write"), data)
        self.assertTrue(blog.objects.filter(title="new one").exists())
