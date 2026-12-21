from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ContactInquiryForm, NewsletterForm, StudentRegistrationForm
from .models import (
    BlogPost,
    CourseSubject,
    JobOpening,
    NewsletterSubscriber,
    Service,
    TeamMember,
    Testimonial,
)


def home(request):
    services = Service.objects.all()[:3]
    all_services = Service.objects.all()
    team_members = TeamMember.objects.filter(is_active=True)[:4]
    blogs = BlogPost.objects.all()[:3]
    testimonials = Testimonial.objects.all()[:4]
    newsletter_form = NewsletterForm()
    return render(
        request,
        "core/home.html",
        {
            "services": services,
            "all_services": all_services,
            "team_members": team_members,
            "blogs": blogs,
            "testimonials": testimonials,
            "newsletter_form": newsletter_form,
        },
    )


def about(request):
    team_members = TeamMember.objects.filter(is_active=True)
    testimonials = Testimonial.objects.all()
    return render(
        request,
        "core/about.html",
        {
            "team_members": team_members,
            "testimonials": testimonials,
        },
    )


def services_list(request):
    services = Service.objects.all()
    return render(request, "core/services.html", {"services": services})


def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug)
    other_services = Service.objects.exclude(pk=service.pk)
    return render(
        request,
        "core/service_detail.html",
        {"service": service, "other_services": other_services},
    )


def video_showcase(request):
    return render(request, "core/video.html")


def subjects(request):
    category = request.GET.get("category", "all")
    courses = CourseSubject.objects.all()
    if category != "all":
        courses = courses.filter(category=category)
    categories = CourseSubject.CATEGORY_CHOICES
    return render(
        request,
        "core/subjects.html",
        {
            "courses": courses,
            "categories": categories,
            "active_category": category,
        },
    )


def placement(request):
    section = request.GET.get("tab", "openings")
    openings = JobOpening.objects.filter(is_active=True)
    tieups = [
        {"name": "Orange Exim Pvt. Ltd.", "sector": "Export & Enterprise ERP", "roles": "Full-Stack & .NET Developers"},
        {"name": "Anish Infotech Pvt. Ltd.", "sector": "IT Consulting & Web", "roles": "Web & Mobile App Engineers"},
        {"name": "JD's EYE Care", "sector": "Healthcare Digital", "roles": "Software Support & Web Admin"},
        {"name": "MR Enterprise", "sector": "Commerce & Logistics", "roles": "Database & Operations Tech"},
    ]
    return render(
        request,
        "core/placement.html",
        {
            "openings": openings,
            "tieups": tieups,
            "active_tab": section,
        },
    )


def careers(request):
    openings = JobOpening.objects.filter(is_active=True, is_placement_tieup=False)
    return render(request, "core/careers.html", {"openings": openings})


def register(request):
    if request.method == "POST":
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Thank you for registering with Zestech Inc! Our team will contact you shortly.",
            )
            return redirect("register")
    else:
        initial = {}
        if request.GET.get("course"):
            initial["course_or_service"] = request.GET.get("course")
        form = StudentRegistrationForm(initial=initial)
    return render(request, "core/register.html", {"form": form})


def contact(request):
    if request.method == "POST":
        form = ContactInquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your message has been sent! We will get back to you within 24 hours.",
            )
            return redirect("contact")
    else:
        form = ContactInquiryForm()
    return render(request, "core/contact.html", {"form": form})


def blog_list(request):
    posts = BlogPost.objects.all()
    return render(request, "core/blog.html", {"posts": posts})


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug)
    recent_posts = BlogPost.objects.exclude(pk=post.pk)[:3]
    return render(
        request,
        "core/blog_detail.html",
        {"post": post, "recent_posts": recent_posts},
    )


def gallery(request):
    team_members = TeamMember.objects.filter(is_active=True)[:4]
    return render(request, "core/gallery.html", {"team_members": team_members})


@require_POST
def newsletter_subscribe(request):
    form = NewsletterForm(request.POST)
    if form.is_valid():
        email = form.cleaned_data["email"]
        NewsletterSubscriber.objects.get_or_create(email=email)
        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return JsonResponse({"ok": True, "message": "Subscribed successfully!"})
        messages.success(request, "Subscribed to Zestech Inc updates!")
    else:
        email = request.POST.get("email", "").strip()
        if email and NewsletterSubscriber.objects.filter(email=email).exists():
            if request.headers.get("X-Requested-With") == "XMLHttpRequest":
                return JsonResponse({"ok": True, "message": "You are already subscribed!"})
            messages.info(request, "You are already subscribed to Zestech Inc updates.")
        else:
            if request.headers.get("X-Requested-With") == "XMLHttpRequest":
                return JsonResponse({"ok": False, "message": "Please enter a valid email address."}, status=400)
            messages.error(request, "Please enter a valid email address.")
    return redirect(request.META.get("HTTP_REFERER", "home"))
