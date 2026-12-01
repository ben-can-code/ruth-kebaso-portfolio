from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage, Profile, Project


class PortfolioPageTests(TestCase):
    def test_homepage_renders_with_empty_content(self):
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ruth Kebaso")
        self.assertContains(response, "Projects with")
        self.assertContains(response, "New projects are in the works.")

    def test_homepage_renders_profile_and_projects(self):
        Profile.objects.create(
            name="Ruth Kebaso",
            title="Product Designer",
            seo_title="Ruth Kebaso | Product Designer",
        )
        Project.objects.create(
            title="Portfolio project",
            description="A focused project description.",
            technologies="Django, Python",
        )

        response = self.client.get(reverse("home"))

        self.assertContains(response, "Ruth Kebaso | Product Designer")
        self.assertContains(response, "Product Designer")
        self.assertContains(response, "Portfolio project")
        self.assertContains(response, "Django, Python")

    def test_contact_form_saves_message_and_redirects(self):
        response = self.client.post(
            reverse("home"),
            {
                "name": "Alex",
                "email": "alex@example.com",
                "subject": "Hello",
                "message": "I would like to connect.",
            },
        )

        self.assertRedirects(response, f"{reverse('home')}#contact")
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(ContactMessage.objects.get().email, "alex@example.com")

    def test_invalid_contact_form_does_not_save(self):
        response = self.client.post(
            reverse("home"),
            {"name": "", "email": "not-an-email", "subject": "", "message": ""},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactMessage.objects.count(), 0)
        self.assertContains(response, "This field is required.")
