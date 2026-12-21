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

TIEUP_COMPANIES = [
    {"name": "Amish Optical", "logo": "images/tieups/AmishOptical-180x130_c.png", "dark": False},
    {"name": "Infinity", "logo": "images/tieups/Infinity-180x130_c.png", "dark": False},
    {"name": "Shree Computers", "logo": "images/tieups/ShreeComputers-180x130_c.png", "dark": False},
    {"name": "Malhar Patel's VIEC", "logo": "images/tieups/Viec-180x130_c.png", "dark": False},
    {"name": "ViHAAN Education Society", "logo": "images/tieups/Vihaan-180x120_c.jpg", "dark": False},
    {"name": "V-Trans Interior", "logo": "images/tieups/VTrans-180x130_c.png", "dark": False},
    {"name": "Anish Infotech Pvt. Ltd.", "logo": "images/tieups/Anish_Infotech_Pvt._Ltd..png", "dark": False},
    {"name": "Vimox Innovation Limited", "logo": "images/tieups/cropped-VIMOX-Innovation-Limited-Logo-PNG.png", "dark": False},
    {"name": "MR Enterprise", "logo": "images/tieups/MR_Enterprise.png", "dark": False},
    {"name": "Orange Exim Pvt. Ltd.", "logo": "images/tieups/Orange_Exim_Pvt._Ltd.jpg", "dark": False},
    {"name": "Simond Store", "logo": "images/tieups/Simond_Store.png", "dark": False},
    {"name": "Spectra Overseas", "logo": "images/tieups/Spectra_Overseas.png", "dark": False},
    {"name": "Urban Money", "logo": "images/tieups/Urban_Money.jpg", "dark": False},
    {"name": "V-Trans", "logo": "images/tieups/v-trans-group-logo_(1).svg", "dark": False},
    {"name": "Patel Computers", "logo": "images/tieups/webjet-flights-logo.png", "dark": False},
    {"name": "RK Multi System (RMS)", "logo": "images/tieups/logo-color.png", "dark": True},
    {"name": "JD's Eye Care", "logo": "images/tieups/jds-eye-care-low-resolution-color-logo.png", "dark": False},
]

YOUTUBE_VIDEOS = [
    {"title": "Python Programming Introduction", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/xmMo-qBaK-g?si=pOrDg1YQ26OoUOzr", "watch_url": "https://www.youtube.com/watch?v=xmMo-qBaK-g"},
    {"title": "How to Face Interview", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/_otAvYb7ilA?si=6ogeBzwj8uowI8Mw", "watch_url": "https://www.youtube.com/watch?v=_otAvYb7ilA"},
    {"title": "Algorithm & Flowchart Lecture 1", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/4OuQEpC5Mb4?si=meK4ZXOMT5oL9NeR", "watch_url": "https://www.youtube.com/watch?v=4OuQEpC5Mb4"},
    {"title": "linklist demo", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/1Vfzq41Zpv4?si=rrMoGsdyy5Ko4cRS", "watch_url": "https://www.youtube.com/watch?v=1Vfzq41Zpv4"},
    {"title": "Basics of Computer", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/ZvyH1SslYgc?si=BWm03k0_gHv3Mhqc", "watch_url": "https://www.youtube.com/watch?v=ZvyH1SslYgc"},
    {"title": "JSP and JDBC update query 3", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/RiSbBYqv9vc?si=4T5eETiqkezFzw-7", "watch_url": "https://www.youtube.com/watch?v=RiSbBYqv9vc"},
    {"title": "Introduction to JSP and JDBC 1", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/qS4LBUQ1Yz0?si=eQDxv7OhTzHhIbeM", "watch_url": "https://www.youtube.com/watch?v=qS4LBUQ1Yz0"},
    {"title": "Pointers in C Programming Part 2: Practical Coding", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/k2g_5Hb8JZE?si=DLf2q-t-wCdB4f5J", "watch_url": "https://www.youtube.com/watch?v=k2g_5Hb8JZE"},
    {"title": "Introduction to Pointers in C Programming", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/FLxlOEcmZDc?si=mJ6m90h6Y36POUkn", "watch_url": "https://www.youtube.com/watch?v=FLxlOEcmZDc"},
    {"title": "Introduction to Programming Languages", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/ELpwebBrS40?si=zYV2g1iRrV2rMXIg", "watch_url": "https://www.youtube.com/watch?v=ELpwebBrS40"},
    {"title": "Introduction of Javascript", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/MwUBAFoY7CE?si=3xRrLzVtbbnGWpHl", "watch_url": "https://www.youtube.com/watch?v=MwUBAFoY7CE"},
    {"title": "Cyber Safety Seminar", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/BRkgPi_-km8?si=nobzOQRbRTuTNUKa", "watch_url": "https://www.youtube.com/watch?v=BRkgPi_-km8"},
    {"title": "Seminar Feedback", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/O0PcwN6Nv14?si=75QB7XybpR5eGq76", "watch_url": "https://www.youtube.com/watch?v=O0PcwN6Nv14"},
    {"title": "Creating HTML form using Kompozer", "author": "Jayy Parmar", "embed_url": "https://www.youtube.com/embed/k7r3QrnY8cg?si=tWh5GittQzMC7HHX", "watch_url": "https://www.youtube.com/watch?v=k7r3QrnY8cg"},
]


def home(request):
    services = Service.objects.all()[:3]
    team_members = TeamMember.objects.filter(is_active=True)[:4]
    blogs = BlogPost.objects.all()[:3]
    testimonials = Testimonial.objects.all()[:4]
    newsletter_form = NewsletterForm()
    return render(
        request,
        "core/home.html",
        {
            "services": services,
            "team_members": team_members,
            "tieups": TIEUP_COMPANIES[:12],
            "videos": YOUTUBE_VIDEOS[:3],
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
    return render(request, "core/video.html", {"videos": YOUTUBE_VIDEOS})


def subjects(request):
    category = request.GET.get("category", "all")
    courses = CourseSubject.objects.exclude(category="academic")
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
    section = request.GET.get("tab", "tieups")
    openings = JobOpening.objects.filter(is_active=True)
    return render(
        request,
        "core/placement.html",
        {
            "openings": openings,
            "tieups": TIEUP_COMPANIES,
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
    return render(request, "core/gallery.html", {"team_members": team_members, "tieups": TIEUP_COMPANIES})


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
