from io import BytesIO
from tempfile import TemporaryDirectory

from PIL import Image
from django.core.files.uploadedfile import SimpleUploadedFile
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AccountTests(TestCase):
    password = "x-Strong-pass-123"
    data = {"job": "engineer", "country": "Iran", "city": "Babol", "bio": "hi"}

    def setUp(self):
        self.user = User.objects.create_user("first", password=self.password)
        self.other = User.objects.create_user("second", password=self.password)

    def test_anonymous_cannot_edit_profile(self):
        for name in ("updateprofile", "profile", "displaying"):
            response = self.client.post(reverse(name), self.data)
            self.assertEqual(response.status_code, 302)
            self.assertIn(reverse("login"), response.url)

    def test_user_edits_only_own_profile(self):
        self.client.force_login(self.user)
        self.client.post(reverse("updateprofile"), self.data)
        self.user.userinfo.refresh_from_db()
        self.other.userinfo.refresh_from_db()
        self.assertEqual(self.user.userinfo.job, "engineer")
        self.assertEqual(self.other.userinfo.job, "")

    def test_login_page_and_login(self):
        self.assertContains(self.client.get(reverse("login")), 'type="password"')
        response = self.client.post(reverse("login"), {"username": "first", "password": self.password})
        self.assertRedirects(response, reverse("home"))

    def test_pages_render_for_logged_in_user(self):
        self.client.force_login(self.user)
        for name in ("home", "about", "displaying", "profile", "updateprofile", "change_password"):
            self.assertEqual(self.client.get(reverse(name)).status_code, 200, name)

    def test_signup(self):
        self.assertEqual(self.client.get(reverse("signup")).status_code, 200)
        self.client.post(reverse("signup"), {"username": "third", "password1": self.password, "password2": self.password})
        self.assertTrue(User.objects.filter(username="third").exists())

    def test_picture_alone_can_be_changed(self):
        self.client.force_login(self.user)
        buffer = BytesIO()
        Image.new("RGB", (8, 8)).save(buffer, "PNG")
        picture = SimpleUploadedFile("me.png", buffer.getvalue(), "image/png")
        with TemporaryDirectory() as folder, self.settings(MEDIA_ROOT=folder):
            self.client.post(reverse("updateprofile"), {"profile_image": picture})
        self.user.userinfo.refresh_from_db()
        self.assertIn("me", self.user.userinfo.profile_image.name)
