import json
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import ContactInquiry, JobApplication, NewsletterSubscriber, StudentRegistration, TeamMember


class ZestechSPATests(TestCase):
    @classmethod
    def setUpTestData(cls):
        from django.core.management import call_command
        call_command("seed_data")
        User.objects.create_user(username="staffadmin", password="TestPassword123!", is_staff=True)

    def test_single_url_home_renders_all_sections_and_no_topbar_links(self):
        res = self.client.get(reverse("home"))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "Jayy Parmar")
        self.assertContains(res, "Zestech AI Assistant")
        self.assertNotContains(res, "Udhyog Aadhar")
        self.assertNotContains(res, "11th")
        self.assertEqual(TeamMember.objects.count(), 4)

    def test_chatbot_api(self):
        res = self.client.post(
            reverse("api_chatbot"),
            data=json.dumps({"message": "What courses do you offer?"}),
            content_type="application/json",
        )
        self.assertEqual(res.status_code, 200)
        self.assertIn("Microsoft .NET", res.json()["reply"])

    def test_api_register_contact_apply_newsletter(self):
        r1 = self.client.post(reverse("api_register"), {
            "full_name": "Test User", "email": "u@example.com", "phone": "9876543210",
            "course_or_service": "Core & Advanced Java", "city": "Rajkot",
        })
        self.assertEqual(r1.status_code, 200)
        self.assertTrue(r1.json().get("otp_required"))
        reg_otp = self.client.session.get("pending_reg_otp")
        r1_verify = self.client.post(reverse("api_register"), {"step": "verify_otp", "otp": reg_otp})
        self.assertEqual(r1_verify.status_code, 200)
        self.assertEqual(StudentRegistration.objects.count(), 1)

        r2 = self.client.post(reverse("api_contact"), {
            "name": "Client", "email": "c@example.com", "phone": "9824218109",
            "subject": "Web", "message": "Hello",
        })
        self.assertEqual(r2.status_code, 200)
        self.assertEqual(ContactInquiry.objects.count(), 1)

        r3 = self.client.post(reverse("api_apply"), {
            "applicant_name": "Dev", "email": "d@example.com", "phone": "9999999999",
        })
        self.assertEqual(r3.status_code, 200)
        self.assertEqual(JobApplication.objects.count(), 1)

        r4 = self.client.post(reverse("newsletter_subscribe"), {"email": "n@example.com"})
        self.assertEqual(r4.status_code, 200)
        self.assertEqual(NewsletterSubscriber.objects.count(), 1)

    def test_admin_panel_login_and_dashboard(self):
        res = self.client.post(reverse("admin_panel_login"), {"username": "staffadmin", "password": "TestPassword123!"})
        self.assertEqual(res.status_code, 200)
        otp = self.client.session.get("pending_admin_otp")
        self.assertIsNotNone(otp)
        verify = self.client.post(reverse("admin_panel_login"), {"step": "verify_otp", "otp": otp})
        self.assertEqual(verify.status_code, 302)
        dash = self.client.get(reverse("admin_panel"))
        self.assertEqual(dash.status_code, 200)
        self.assertContains(dash, "01. Dashboard Overview")
        self.assertContains(dash, "06. Careers &amp; Opportunities")
