from django import forms
from .models import ContactInquiry, NewsletterSubscriber, StudentRegistration


class ContactInquiryForm(forms.ModelForm):
    class Meta:
        model = ContactInquiry
        fields = ["name", "email", "phone", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your full name", "class": "form-input"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com", "class": "form-input"}),
            "phone": forms.TextInput(attrs={
                "placeholder": "10-digit mobile number (digits only)",
                "class": "form-input",
                "inputmode": "numeric",
                "pattern": "[0-9]{10}",
                "maxlength": "10",
                "oninput": "this.value = this.value.replace(/[^0-9]/g, '').slice(0, 10)",
            }),
            "subject": forms.TextInput(attrs={"placeholder": "How can we help you?", "class": "form-input"}),
            "message": forms.Textarea(attrs={"rows": 4, "placeholder": "Tell us about your project, course, or inquiry...", "class": "form-input"}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get("phone", "").strip()
        if phone and (not phone.isdigit() or len(phone) != 10):
            raise forms.ValidationError("Please enter a valid 10-digit mobile number (digits 0-9 only).")
        return phone


class StudentRegistrationForm(forms.ModelForm):
    COURSE_CHOICES = [
        ("Application Development", "Service: Application Development"),
        ("Web Development", "Service: Web Development"),
        ("Software Development", "Service: Software Development"),
        ("Hire Remote Developer", "Service: Hire Remote Developer"),
        ("Microsoft .NET (ASP.Net / C#.Net)", "Course: Microsoft .NET (ASP.Net / C#.Net)"),
        ("Database & SQL (DBMS / SQL Server / MySQL)", "Course: Database & SQL"),
        ("Core & Advanced Java", "Course: Core & Advanced Java"),
        ("C / C++ / XML Programming", "Course: C / C++ / XML"),
        ("Artificial Intelligence & Machine Learning", "Course: AI & Machine Learning"),
        ("Business & Entrepreneurship Courses", "Course: Business & Interview Prep"),
        ("Placement & Career Program", "Placement Assistance"),
    ]
    course_or_service = forms.ChoiceField(
        choices=COURSE_CHOICES,
        widget=forms.Select(attrs={"class": "form-input"}),
    )

    class Meta:
        model = StudentRegistration
        fields = ["full_name", "email", "phone", "course_or_service", "education", "city", "notes"]
        widgets = {
            "full_name": forms.TextInput(attrs={"placeholder": "Full name", "class": "form-input"}),
            "email": forms.EmailInput(attrs={"placeholder": "Email address", "class": "form-input"}),
            "phone": forms.TextInput(attrs={
                "placeholder": "10-digit mobile number (digits only)",
                "class": "form-input",
                "inputmode": "numeric",
                "pattern": "[0-9]{10}",
                "maxlength": "10",
                "oninput": "this.value = this.value.replace(/[^0-9]/g, '').slice(0, 10)",
            }),
            "education": forms.TextInput(attrs={"placeholder": "e.g., B.Tech / BCA", "class": "form-input"}),
            "city": forms.TextInput(attrs={"placeholder": "Rajkot", "class": "form-input"}),
            "notes": forms.Textarea(attrs={"rows": 3, "placeholder": "Preferred batch timing or project details (optional)", "class": "form-input"}),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get("phone", "").strip()
        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError("Please enter a valid 10-digit mobile number (digits 0-9 only).")
        return phone


class NewsletterForm(forms.ModelForm):
    class Meta:
        model = NewsletterSubscriber
        fields = ["email"]
        widgets = {
            "email": forms.EmailInput(attrs={"placeholder": "Enter your email address", "class": "newsletter-input"}),
        }
