from django.db import models
from django.templatetags.static import static


class SiteSettings(models.Model):
    hero_badge = models.CharField(
        max_length=200,
        default="Business Courses • IT, Finance, Interview Facing, Technology & Entrepreneurship",
    )
    hero_title = models.CharField(max_length=200, default="We craft ecosystems that grow businesses.")
    hero_subtitle = models.TextField(
        default="We're a full-service digital agency that believes being a Favorite brand is more valuable than just being a Famous one. We craft beautifully useful, connected ecosystems that grow businesses and build enduring relationships between brands and humans."
    )
    hero_cta_text = models.CharField(max_length=60, default="Contact Us")
    about_title = models.CharField(max_length=200, default="Building Connected Digital Ecosystems & Skilled Programmers")
    about_description = models.TextField(
        default="An initiative founded by Jayy Parmar in Rajkot, Gujarat — combining full-service software engineering with a global developer learning community."
    )
    about_mission = models.TextField(
        default="To empower 25,000+ programmers and businesses with practical software engineering, remote talent, and career-ready training."
    )
    about_vision = models.TextField(
        default="To be a Favorite technology partner known for quality, transparency, and lasting human-brand relationships."
    )
    seo_title = models.CharField(max_length=160, default="Zestech Inc — Initiative By Jayy Parmar")
    seo_description = models.TextField(
        default="Zestech Inc — Software, Web & Mobile App Development, Remote Developers, IT & Business Courses, and Placement Solutions in Rajkot, Gujarat."
    )
    phone_primary = models.CharField(max_length=40, default="+91 98242 18109")
    phone_secondary = models.CharField(max_length=40, default="+91 63533 77895")
    email_primary = models.EmailField(default="jayyparmar@zestechinc.com")
    address = models.TextField(
        default="93, Panchvati Park Society, Near Jalaram Raghukul Hospital, Nr. Panchvati Hall, Street No - 3, Behind Shreenathji Tower, Rajkot - 360001, Gujarat, India"
    )
    footer_text = models.CharField(max_length=200, default="Copyright © Zestech Inc. All rights reserved.")

    def __str__(self):
        return "Zestech Inc Site Settings"


class TeamMember(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to="team/", blank=True, null=True)
    static_photo = models.CharField(
        max_length=255,
        default="images/team/team-1.png",
        help_text="Fallback static path inside static/ (e.g. images/team/team-1.png)",
    )
    email = models.EmailField(blank=True)
    linkedin_url = models.URLField(blank=True)
    display_order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return f"{self.name} ({self.role})"

    @property
    def photo_url(self):
        if self.photo:
            try:
                return self.photo.url
            except ValueError:
                pass
        return static(self.static_photo)


class Service(models.Model):
    title = models.CharField(max_length=140)
    slug = models.SlugField(unique=True)
    tagline = models.CharField(max_length=220)
    description = models.TextField()
    icon = models.CharField(max_length=50, default="code")
    highlights = models.TextField(help_text="One feature/highlight per line", blank=True)
    display_order = models.PositiveIntegerField(default=1)

    class Meta:
        ordering = ["display_order", "id"]

    def __str__(self):
        return self.title

    @property
    def highlight_list(self):
        return [line.strip() for line in self.highlights.splitlines() if line.strip()]


class CourseSubject(models.Model):
    CATEGORY_CHOICES = [
        ("dotnet", "Microsoft .NET"),
        ("database", "Database"),
        ("java", "Java"),
        ("programming", "Programming & Web"),
        ("aiml", "AI & Machine Learning"),
        ("business", "Business Courses"),
    ]
    category = models.CharField(max_length=32, choices=CATEGORY_CHOICES)
    title = models.CharField(max_length=140)
    level = models.CharField(max_length=60, default="Beginner to Advanced")
    duration = models.CharField(max_length=60, default="8 Weeks")
    description = models.TextField()
    topics = models.TextField(help_text="Comma-separated topics")

    class Meta:
        ordering = ["category", "id"]

    def __str__(self):
        return f"{self.title} ({self.get_category_display()})"

    @property
    def topic_list(self):
        return [t.strip() for t in self.topics.split(",") if t.strip()]


class JobOpening(models.Model):
    STATUS_CHOICES = [
        ("Draft", "Draft"),
        ("Published", "Published"),
        ("Closed", "Closed"),
    ]
    title = models.CharField(max_length=150)
    category = models.CharField(max_length=80, default="Full-Time Job")
    department = models.CharField(max_length=80, default="IT & Engineering")
    company = models.CharField(max_length=150, default="Zestech Inc")
    location = models.CharField(max_length=120, default="Rajkot, Gujarat / Remote")
    job_type = models.CharField(max_length=60, default="Full Time")
    experience = models.CharField(max_length=60, default="0-3 Years")
    skills = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    responsibilities = models.TextField(blank=True)
    requirements = models.TextField(blank=True)
    last_date = models.DateField(blank=True, null=True)
    pdf_url = models.URLField(blank=True)
    video_url = models.URLField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Published")
    is_placement_tieup = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    posted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-posted_at", "id"]

    def __str__(self):
        return f"{self.title} - {self.company}"

    @property
    def skill_list(self):
        return [s.strip() for s in self.skills.split(",") if s.strip()]


class JobApplication(models.Model):
    STATUS_CHOICES = [
        ("New", "New"),
        ("Reviewed", "Reviewed"),
        ("Shortlisted", "Shortlisted"),
        ("Rejected", "Rejected"),
    ]
    opportunity = models.ForeignKey(JobOpening, on_delete=models.SET_NULL, null=True, blank=True)
    applicant_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    resume_url = models.URLField(blank=True)
    cover_note = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="New")
    applied_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-applied_at"]

    def __str__(self):
        return f"{self.applicant_name} ({self.status})"


class MediaAsset(models.Model):
    TYPE_CHOICES = [
        ("image", "Image (JPG/PNG/WebP)"),
        ("document", "Document (PDF/DOC)"),
        ("video", "Video (YouTube / MP4)"),
    ]
    SECTION_CHOICES = [
        ("gallery", "Gallery"),
        ("videos", "Video Lectures"),
        ("home", "Homepage"),
        ("careers", "Careers"),
    ]
    title = models.CharField(max_length=160)
    file_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default="image")
    file = models.FileField(upload_to="library/", blank=True, null=True)
    external_url = models.URLField(blank=True, help_text="YouTube embed/watch URL or external file URL")
    target_section = models.CharField(max_length=30, choices=SECTION_CHOICES, default="gallery")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]

    def __str__(self):
        return f"{self.title} ({self.file_type})"

    @property
    def asset_url(self):
        if self.external_url:
            return self.external_url
        if self.file:
            try:
                return self.file.url
            except ValueError:
                pass
        return ""


class BlogPost(models.Model):
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=80, default="Latest News")
    author = models.CharField(max_length=100, default="zestechinc")
    published_date = models.DateField()
    summary = models.TextField()
    content = models.TextField()
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["-published_date", "id"]

    def __str__(self):
        return self.title


class Testimonial(models.Model):
    client_name = models.CharField(max_length=120)
    company = models.CharField(max_length=150)
    quote = models.TextField()
    rating = models.PositiveSmallIntegerField(default=5)

    def __str__(self):
        return f"{self.client_name} - {self.company}"


class ContactInquiry(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=180)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name_plural = "Contact inquiries"

    def __str__(self):
        return f"{self.name} - {self.subject}"


class StudentRegistration(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    course_or_service = models.CharField(max_length=150)
    education = models.CharField(max_length=120, blank=True)
    city = models.CharField(max_length=100, default="Rajkot")
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} ({self.course_or_service})"


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-subscribed_at"]

    def __str__(self):
        return self.email


class ActivityLog(models.Model):
    admin_user = models.CharField(max_length=120, default="Admin")
    action = models.CharField(max_length=40)
    target = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.admin_user} {self.action} {self.target}"
