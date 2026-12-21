from django.test import TestCase
from django.urls import reverse

from .models import ContactInquiry, NewsletterSubscriber, StudentRegistration, TeamMember


class ZestechSiteTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        from django.core.management import call_command
        call_command("seed_data")

    def test_home_renders_four_team_photos(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Jayy Parmar")
        self.assertContains(response, "Harsh Mehta")
        self.assertContains(response, "Vishvjeet Sinh")
        self.assertContains(response, "Vipul Shingala")
        self.assertEqual(TeamMember.objects.count(), 4)

    def test_subjects_excludes_school_classes(self):
        res = self.client.get(reverse("subjects"))
        self.assertEqual(res.status_code, 200)
        self.assertNotContains(res, "11th")
        self.assertNotContains(res, "12th")
        self.assertNotContains(res, "ICSE")

    def test_videos_and_tieups_render(self):
        vres = self.client.get(reverse("video"))
        self.assertEqual(vres.status_code, 200)
        self.assertContains(vres, "youtube.com/embed/xmMo-qBaK-g")
        pres = self.client.get(reverse("placement") + "?tab=tieups")
        self.assertEqual(pres.status_code, 200)
        self.assertContains(pres, "Amish Optical")
        self.assertContains(pres, "Orange Exim Pvt. Ltd.")

    def test_all_public_pages_return_200(self):
        urls = [
            reverse("home"),
            reverse("about"),
            reverse("services"),
            reverse("service_detail", args=["application-development"]),
            reverse("service_detail", args=["web-development"]),
            reverse("service_detail", args=["software-development"]),
            reverse("service_detail", args=["hire-remote-developer"]),
            reverse("video"),
            reverse("subjects"),
            reverse("placement"),
            reverse("careers"),
            reverse("register"),
            reverse("contact"),
            reverse("blog"),
            reverse("gallery"),
        ]
        for url in urls:
            res = self.client.get(url)
            self.assertEqual(res.status_code, 200, f"Failed for {url}")

    def test_contact_form_submission(self):
        res = self.client.post(
            reverse("contact"),
            {
                "name": "Test Client",
                "email": "client@example.com",
                "phone": "+91 9824218109",
                "subject": "Web Project",
                "message": "Need a Django website.",
            },
        )
        self.assertEqual(res.status_code, 302)
        self.assertEqual(ContactInquiry.objects.count(), 1)

    def test_registration_form_submission(self):
        res = self.client.post(
            reverse("register"),
            {
                "full_name": "Test Student",
                "email": "student@example.com",
                "phone": "9876543210",
                "course_or_service": "Core & Advanced Java",
                "education": "BCA",
                "city": "Rajkot",
                "notes": "Morning batch",
            },
        )
        self.assertEqual(res.status_code, 302)
        self.assertEqual(StudentRegistration.objects.count(), 1)

    def test_newsletter_subscribe(self):
        res = self.client.post(
            reverse("newsletter_subscribe"),
            {"email": "subscriber@example.com"},
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(NewsletterSubscriber.objects.count(), 1)
