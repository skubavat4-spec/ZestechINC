from django.contrib import admin
from .models import (
    ActivityLog,
    BlogPost,
    ContactInquiry,
    CourseSubject,
    JobApplication,
    JobOpening,
    MediaAsset,
    NewsletterSubscriber,
    Service,
    SiteSettings,
    StudentRegistration,
    TeamMember,
    Testimonial,
)

admin.site.register(SiteSettings)
admin.site.register(JobApplication)
admin.site.register(MediaAsset)
admin.site.register(ActivityLog)


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "display_order", "static_photo", "is_active")
    list_editable = ("display_order", "is_active")
    search_fields = ("name", "role")


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("display_order", "title", "slug")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(CourseSubject)
class CourseSubjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "level", "duration")
    list_filter = ("category",)
    search_fields = ("title", "topics")


@admin.register(JobOpening)
class JobOpeningAdmin(admin.ModelAdmin):
    list_display = ("title", "company", "location", "job_type", "is_placement_tieup", "is_active")
    list_filter = ("is_placement_tieup", "is_active", "job_type")


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "author", "published_date")
    prepopulated_fields = {"slug": ("title",)}


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("client_name", "company", "rating")


@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "phone", "subject", "created_at")
    readonly_fields = ("created_at",)


@admin.register(StudentRegistration)
class StudentRegistrationAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone", "course_or_service", "city", "created_at")
    readonly_fields = ("created_at",)


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ("email", "subscribed_at")
    readonly_fields = ("subscribed_at",)
