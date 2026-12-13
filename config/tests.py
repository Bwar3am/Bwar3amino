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
