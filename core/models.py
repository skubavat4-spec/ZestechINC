from django.db import models
from django.templatetags.static import static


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
    highlights = models.TextField(
        help_text="One feature/highlight per line",
        blank=True,
    )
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
        ("academic", "School & Board Classes"),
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
    title = models.CharField(max_length=150)
    company = models.CharField(max_length=150, default="Zestech Inc")
    location = models.CharField(max_length=120, default="Rajkot, Gujarat / Remote")
    job_type = models.CharField(max_length=60, default="Full-Time")
    experience = models.CharField(max_length=60, default="0-3 Years")
    skills = models.CharField(max_length=255)
    description = models.TextField(blank=True)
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


class BlogPost(models.Model):
    title = models.CharField(max_length=180)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=80, default="Technology")
    author = models.CharField(max_length=100, default="Zestech Inc Team")
    published_date = models.DateField()
    summary = models.TextField()
    content = models.TextField()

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
