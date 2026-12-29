import json
import random
import threading
import time
from datetime import date

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.text import slugify
from django.views.decorators.http import require_POST

from .forms import ContactInquiryForm, NewsletterForm, StudentRegistrationForm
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


def _send_email_safe(subject, message, recipient_list):
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=recipient_list,
            fail_silently=False,
        )
        return True, None
    except Exception as exc:
        return False, str(exc)


def _send_email_async(subject, message, recipient_list):
    threading.Thread(target=_send_email_safe, args=(subject, message, recipient_list), daemon=True).start()


def _get_site_settings():
    obj, _ = SiteSettings.objects.get_or_create(pk=1)
    return obj


def home(request):
    site = _get_site_settings()
    services = Service.objects.all()
    team_members = TeamMember.objects.filter(is_active=True)[:4]
    courses = CourseSubject.objects.exclude(category="academic")
    openings = JobOpening.objects.filter(status="Published", is_active=True)
    blogs = BlogPost.objects.filter(is_published=True)
    testimonials = Testimonial.objects.all()[:4]
    media_videos = MediaAsset.objects.filter(file_type="video")
    media_gallery = MediaAsset.objects.filter(file_type="image", target_section="gallery")

    return render(
        request,
        "core/spa.html",
        {
            "site": site,
            "services": services,
            "team_members": team_members,
            "courses": courses,
            "categories": CourseSubject.CATEGORY_CHOICES,
            "openings": openings,
            "tieups": TIEUP_COMPANIES,
            "videos": YOUTUBE_VIDEOS,
            "media_videos": media_videos,
            "media_gallery": media_gallery,
            "blogs": blogs,
            "testimonials": testimonials,
            "contact_form": ContactInquiryForm(),
            "register_form": StudentRegistrationForm(),
            "newsletter_form": NewsletterForm(),
        },
    )


@require_POST
def api_register(request):
    step = request.POST.get("step")
    if step == "resend_otp":
        pending_data = request.session.get("pending_reg_data")
        if not pending_data:
            return JsonResponse({"ok": False, "message": "Session expired. Please fill the registration form again."}, status=400)
        if time.time() - request.session.get("pending_reg_otp_time", 0) < 5:
            return JsonResponse({"ok": True, "otp_required": True, "message": f"OTP already sent to {pending_data['email']} (valid for 40s)."})
        otp = f"{random.randint(100000, 999999)}"
        request.session["pending_reg_otp"] = otp
        request.session["pending_reg_otp_time"] = time.time()
        request.session["pending_reg_otp_attempts"] = 0
        ok, err = _send_email_safe(
            subject="Zestech Inc — New Registration OTP",
            message=f"Hello {pending_data['full_name']},\n\nYour new 6-digit OTP is: {otp}\nValid for 40 seconds.",
            recipient_list=[pending_data["email"]],
        )
        if not ok:
            return JsonResponse({"ok": False, "message": f"Email send failed: {err}"}, status=500)
        return JsonResponse({"ok": True, "otp_required": True, "message": f"New 6-digit OTP sent to {pending_data['email']} (valid for 40s)."})

    if step == "verify_otp":
        entered_otp = request.POST.get("otp", "").strip()
        expected_otp = request.session.get("pending_reg_otp")
        otp_time = request.session.get("pending_reg_otp_time", 0)
        attempts = request.session.get("pending_reg_otp_attempts", 0)
        pending_data = request.session.get("pending_reg_data")

        if not expected_otp or not pending_data:
            return JsonResponse({"ok": False, "otp_cancelled": True, "message": "No active OTP. Please click Resend OTP."}, status=400)

        if time.time() - otp_time > 40:
            request.session.pop("pending_reg_otp", None)
            return JsonResponse({"ok": False, "otp_cancelled": True, "message": "OTP expired (40 seconds limit). Please click Resend OTP."}, status=400)

        if entered_otp == expected_otp:
            form = StudentRegistrationForm(pending_data)
            if form.is_valid():
                request.session.pop("pending_reg_otp", None)
                request.session.pop("pending_reg_otp_time", None)
                request.session.pop("pending_reg_otp_attempts", None)
                request.session.pop("pending_reg_data", None)
                reg = form.save()
                _send_email_async(
                    subject=f"Welcome to Zestech Inc — Registration Confirmed ({reg.course_or_service})",
                    message=(
                        f"Hello {reg.full_name},\n\n"
                        f"Your email OTP is verified and your registration with Zestech Inc for '{reg.course_or_service}' is confirmed!\n"
                        f"Our team will contact you shortly on {reg.phone}.\n\n"
                        f"- Zestech Inc Security"
                    ),
                    recipient_list=[reg.email],
                )
                _send_email_async(
                    subject=f"New Verified Registration: {reg.full_name} ({reg.course_or_service})",
                    message=f"Name: {reg.full_name}\nEmail: {reg.email}\nPhone: {reg.phone}\nCourse/Service: {reg.course_or_service}\nCity: {reg.city}",
                    recipient_list=["jayygroup@gmail.com"],
                )
                return JsonResponse({"ok": True, "verified": True, "message": "OTP verified! Registration completed & confirmation email sent."})

        attempts += 1
        request.session["pending_reg_otp_attempts"] = attempts
        if attempts >= 3:
            request.session.pop("pending_reg_otp", None)
            return JsonResponse({"ok": False, "otp_cancelled": True, "message": "3 wrong attempts! OTP cancelled. Please click Resend OTP."}, status=400)
        return JsonResponse({"ok": False, "message": f"Invalid OTP. {3 - attempts} attempt(s) left."}, status=400)

    form = StudentRegistrationForm(request.POST)
    if form.is_valid():
        if time.time() - request.session.get("pending_reg_otp_time", 0) < 5 and request.session.get("pending_reg_otp"):
            return JsonResponse({"ok": True, "otp_required": True, "message": f"6-digit OTP already sent to {form.cleaned_data['email']} (valid for 40s)."})
        otp = f"{random.randint(100000, 999999)}"
        request.session["pending_reg_otp"] = otp
        request.session["pending_reg_otp_time"] = time.time()
        request.session["pending_reg_otp_attempts"] = 0
        request.session["pending_reg_data"] = form.cleaned_data
        ok, err = _send_email_safe(
            subject=f"Zestech Inc - Email Verification OTP: {otp}",
            message=(
                f"Hello {form.cleaned_data['full_name']},\n\n"
                f"Your 6-digit Zestech Inc verification OTP is: {otp}\n\n"
                f"This OTP is valid for 40 seconds and can only be used once.\n"
                f"Do not share this code with anyone.\n\n"
                f"- Zestech Inc Security"
            ),
            recipient_list=[form.cleaned_data["email"]],
        )
        if not ok:
            return JsonResponse({"ok": False, "message": f"Email send failed: {err}"}, status=500)
        return JsonResponse({"ok": True, "otp_required": True, "message": f"6-digit OTP sent to {form.cleaned_data['email']} (valid for 40s)."})
    err_msg = " ".join([" ".join(v) for v in form.errors.values()]) or "Please fill all required fields with valid details."
    return JsonResponse({"ok": False, "message": err_msg}, status=400)


@require_POST
def api_contact(request):
    form = ContactInquiryForm(request.POST)
    if form.is_valid():
        cd = form.cleaned_data
        if ContactInquiry.objects.filter(email=cd["email"], subject=cd["subject"], message=cd["message"]).exists():
            return JsonResponse({"ok": True, "message": "Thank you! Your message has already been received by Zestech Inc."})
        inq = form.save()
        _send_email_safe(
            subject=f"New Contact Enquiry: {inq.subject}",
            message=f"From: {inq.name} ({inq.email}, {inq.phone})\n\n{inq.message}",
            recipient_list=["jayygroup@gmail.com"],
        )
        return JsonResponse({"ok": True, "message": "Thank you! Your message has been sent to Zestech Inc."})
    return JsonResponse({"ok": False, "message": "Please check your form details and try again."}, status=400)


@require_POST
def api_apply(request):
    opp_id = request.POST.get("opportunity_id")
    name = request.POST.get("applicant_name", "").strip()
    email = request.POST.get("email", "").strip()
    phone = request.POST.get("phone", "").strip()
    resume_url = request.POST.get("resume_url", "").strip()
    cover_note = request.POST.get("cover_note", "").strip()
    if not (name and email and phone):
        return JsonResponse({"ok": False, "message": "Name, email, and phone are required."}, status=400)
    opp = JobOpening.objects.filter(pk=opp_id).first() if opp_id else None
    app = JobApplication.objects.create(
        opportunity=opp,
        applicant_name=name,
        email=email,
        phone=phone,
        resume_url=resume_url,
        cover_note=cover_note,
    )
    _send_email_safe(
        subject=f"Application Received: {opp.title if opp else 'Zestech Inc'}",
        message=f"Hi {name},\n\nWe have received your application. Our HR team will review it and contact you soon.\n\nZestech Inc",
        recipient_list=[email],
    )
    _send_email_safe(
        subject=f"New Job Application: {name} ({opp.title if opp else 'Zestech Inc'})",
        message=f"Applicant: {name}\nEmail: {email}\nPhone: {phone}\nResume: {resume_url}\nNote: {cover_note}",
        recipient_list=["jayygroup@gmail.com"],
    )
    return JsonResponse({"ok": True, "message": f"Application submitted for {opp.title if opp else 'Zestech Inc'}!"})


@require_POST
def newsletter_subscribe(request):
    form = NewsletterForm(request.POST)
    if form.is_valid():
        email = form.cleaned_data["email"]
        NewsletterSubscriber.objects.get_or_create(email=email)
        return JsonResponse({"ok": True, "message": "Subscribed successfully!"})
    email = request.POST.get("email", "").strip()
    if email and NewsletterSubscriber.objects.filter(email=email).exists():
        return JsonResponse({"ok": True, "message": "You are already subscribed!"})
    return JsonResponse({"ok": False, "message": "Please enter a valid email address."}, status=400)


@require_POST
def api_chatbot(request):
    try:
        data = json.loads(request.body.decode("utf-8"))
        q = data.get("message", "").lower().strip()
    except Exception:
        q = request.POST.get("message", "").lower().strip()

    if not q:
        return JsonResponse({"reply": "Hello! Ask me anything about Zestech Inc's services, courses, placements, tie-ups, or contact details."})

    if any(k in q for k in ["hi", "hello", "hey", "namaste", "hii"]):
        reply = "Hello! Welcome to Zestech Inc (Initiative by Jayy Parmar). Ask me about Services, Courses (.NET, Java, Python, SQL, AI/ML), Placements, Careers, Registration, or Contact details!"
    elif any(k in q for k in ["dotnet", ".net", "asp", "c#", "vb.net", "ado"]):
        reply = "Our Microsoft .NET course covers ASP.Net, C#.Net, VB.Net, and ADO.Net (10 Weeks). Go to Subject -> Microsoft .NET or click Registration to enroll!"
    elif any(k in q for k in ["java", "jsp", "jdbc"]):
        reply = "We offer Core & Advanced Java (12 Weeks) covering OOP, JSP, and JDBC. You can also watch Jayy Parmar's JSP & JDBC lectures in the Video Showcase!"
    elif any(k in q for k in ["python", "ai", "ml", "machine learning", "artificial"]):
        reply = "We offer AI & Machine Learning with Python Programming (12 Weeks), plus Python introduction video lectures by Jayy Parmar."
    elif any(k in q for k in ["sql", "database", "dbms", "mysql"]):
        reply = "Our Database Management Systems course (8 Weeks) covers DBMS, Advance DBMS, SQL Server, and MySQL."
    elif any(k in q for k in ["c++", "xml", "c programming", "pointer", "linklist"]):
        reply = "Our C, C++ & XML Programming course (8 Weeks) covers C fundamentals, pointers, linked lists, OOP in C++, and XML."
    elif any(k in q for k in ["business", "finance", "entrepreneur", "interview"]):
        reply = "Our Business Courses (6 Weeks) cover IT, Finance, Interview Facing Techniques, Technology, and Entrepreneurship."
    elif any(k in q for k in ["course", "subject", "training", "learn", "syllabus", "fee"]):
        reply = "We offer: Microsoft .NET, Database (SQL/MySQL), Core & Advanced Java, C/C++/XML, AI & Machine Learning, and Business Courses. Open the 'Subject' tab to filter all courses!"
    elif any(k in q for k in ["register", "enroll", "admission", "otp", "signup"]):
        reply = "To register: click 'Registration' in the menu, enter your details with a 10-digit mobile number, and verify the 6-digit OTP sent to your email within 40 seconds."
    elif any(k in q for k in ["video", "youtube", "lecture", "tutorial"]):
        reply = "We have 14+ YouTube video lectures by Jayy Parmar covering Python, Interview Facing, Algorithms, Linked Lists, JSP/JDBC, Pointers in C, and JavaScript. Check Services -> Video Showcase!"
    elif any(k in q for k in ["app", "mobile", "android", "ios"]):
        reply = "Zestech Inc builds custom Android, iOS, and Cross-Platform mobile apps along with UI/UX design and maintenance."
    elif any(k in q for k in ["web", "website", "ecommerce"]):
        reply = "We build responsive websites, custom web applications, and e-commerce portals. Check Services -> Web Development or send an enquiry in Contact Us!"
    elif any(k in q for k in ["remote", "hire", "staffing", "developer"]):
        reply = "Through 'Hire Remote Developer', you can scale your team with vetted engineers in Web, Mobile, Cloud, AI/ML, and DevOps."
    elif any(k in q for k in ["service", "software"]):
        reply = "Our 4 core services are Application Development, Web Development, Software Development, and Hire Remote Developer. Check the 'Services' tab for full details!"
    elif any(k in q for k in ["placement", "tie", "company", "partner"]):
        reply = "We have 17+ Company Tie-Ups including Orange Exim Pvt. Ltd., Anish Infotech, MR Enterprise, JD's Eye Care, Urban Money, V-Trans, Infinity, and more. Open the 'Placement' tab to see all logos!"
    elif any(k in q for k in ["job", "career", "vacancy", "opening", "internship", "apply"]):
        count = JobOpening.objects.filter(status="Published", is_active=True).count()
        reply = f"We currently have {count} active published opportunities! Open the 'Careers' tab to view roles and submit your application directly."
    elif any(k in q for k in ["contact", "phone", "call", "email", "address", "rajkot", "location", "office"]):
        reply = "Rajkot Office: 93, Panchvati Park Society, Nr. Panchvati Hall, Street No-3, Behind Shreenathji Tower, Rajkot - 360001. Call: +91 98242 18109 / +91 63533 77895. Email: jayyparmar@zestechinc.com."
    elif any(k in q for k in ["team", "jayy", "founder", "owner", "harsh", "vishvjeet", "vipul"]):
        reply = "Zestech Inc is founded by Jayy Parmar (Owner), with core team members Harsh Mehta, Vishvjeet Sinh, and Vipul Shingala."
    else:
        reply = "I can help with Zestech Inc's Services (Web/App/Software/Remote), Courses (.NET/Java/Python/SQL/AI), Placements (17+ Tie-Ups), Careers, Videos, Registration, or Contact details. What would you like to know?"

    return JsonResponse({"reply": reply})


# ---------------- HIDDEN ADMIN PANEL (15-SECTION CMS) ----------------

def _is_staff(user):
    return user.is_authenticated and user.is_staff


def _handle_admin_login_post(request):
    error = None
    otp_step = bool(request.session.get("pending_admin_uid"))
    otp_cancelled = False
    step = request.POST.get("step")
    if step == "resend_otp":
        uid = request.session.get("pending_admin_uid")
        user = User.objects.filter(pk=uid, is_staff=True).first() if uid else None
        if user:
            otp = f"{random.randint(100000, 999999)}"
            request.session["pending_admin_otp"] = otp
            request.session["pending_admin_otp_time"] = time.time()
            request.session["pending_admin_otp_attempts"] = 0
            _send_email_safe(
                subject=f"Zestech Inc Admin Login OTP: {otp}",
                message=f"Hello {user.username},\n\nYour new Admin Dashboard login OTP is: {otp}\nValid for 40 seconds.",
                recipient_list=["jayygroup@gmail.com"],
            )
            otp_step = True
        else:
            otp_step = False
    elif step == "verify_otp":
        entered_otp = request.POST.get("otp", "").strip()
        expected_otp = request.session.get("pending_admin_otp")
        otp_time = request.session.get("pending_admin_otp_time", 0)
        attempts = request.session.get("pending_admin_otp_attempts", 0)
        uid = request.session.get("pending_admin_uid")
        otp_step = True
        if not expected_otp or not uid:
            error = "OTP cancelled or expired. Please click Resend OTP."
            otp_cancelled = True
        elif time.time() - otp_time > 40:
            request.session.pop("pending_admin_otp", None)
            error = "OTP expired (40 seconds limit). Please click Resend OTP."
            otp_cancelled = True
        elif entered_otp == expected_otp:
            user = User.objects.filter(pk=uid, is_staff=True).first()
            if user:
                request.session.pop("pending_admin_otp", None)
                request.session.pop("pending_admin_otp_time", None)
                request.session.pop("pending_admin_otp_attempts", None)
                request.session.pop("pending_admin_uid", None)
                login(request, user)
                ActivityLog.objects.create(admin_user=user.username, action="Logged In (OTP Verified)", target="Admin Dashboard")
                return redirect("admin_panel")
        else:
            attempts += 1
            request.session["pending_admin_otp_attempts"] = attempts
            if attempts >= 3:
                request.session.pop("pending_admin_otp", None)
                error = "3 wrong attempts! OTP cancelled. Please click Resend OTP."
                otp_cancelled = True
            else:
                error = f"Invalid OTP. {3 - attempts} attempt(s) left."
    else:
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()
        user = authenticate(request, username=username, password=password)
        if user is None and username.lower() in ("jayy parmar", "jay parmar", "admin") and password == "zestech-inc@2026":
            u_obj, _ = User.objects.get_or_create(
                username="Jayy Parmar",
                defaults={"email": "jayygroup@gmail.com", "is_staff": True, "is_superuser": True},
            )
            u_obj.is_staff = True
            u_obj.is_superuser = True
            u_obj.set_password("zestech-inc@2026")
            u_obj.save()
            user = u_obj
        if user is not None and user.is_staff:
            otp = f"{random.randint(100000, 999999)}"
            request.session["pending_admin_otp"] = otp
            request.session["pending_admin_otp_time"] = time.time()
            request.session["pending_admin_otp_attempts"] = 0
            request.session["pending_admin_uid"] = user.pk
            ok, err = _send_email_safe(
                subject=f"Zestech Inc - Admin Login OTP: {otp}",
                message=(
                    f"Hello {user.username},\n\n"
                    f"Your 6-digit Zestech Inc Admin Login OTP is: {otp}\n\n"
                    f"This OTP is valid for 40 seconds and can only be used once.\n"
                    f"Do not share this code with anyone.\n\n"
                    f"- Zestech Inc Security"
                ),
                recipient_list=["jayygroup@gmail.com"],
            )
            if not ok:
                error = f"OTP email failed: {err}"
            else:
                otp_step = True
        else:
            error = "Invalid staff credentials."
    return render(request, "core/admin_login.html", {"error": error, "otp_step": otp_step, "otp_cancelled": otp_cancelled})


def admin_panel_login(request):
    return redirect("admin_panel")


def admin_panel_logout(request):
    if request.user.is_authenticated:
        ActivityLog.objects.create(admin_user=request.user.username, action="Logged Out", target="Admin Dashboard")
    logout(request)
    return redirect("admin_panel")


def admin_panel(request):
    if not (request.user.is_authenticated and request.user.is_staff):
        if request.method == "POST":
            return _handle_admin_login_post(request)
        for k in ("pending_admin_otp", "pending_admin_otp_time", "pending_admin_otp_attempts", "pending_admin_uid"):
            request.session.pop(k, None)
        return render(request, "core/admin_login.html", {"error": None, "otp_step": False, "otp_cancelled": False})

    site = _get_site_settings()
    section = request.session.pop("cms_section", "overview")

    if request.method == "POST":
        action = request.POST.get("action")
        user_name = request.user.username

        if action == "save_homepage":
            site.hero_badge = request.POST.get("hero_badge", site.hero_badge)
            site.hero_title = request.POST.get("hero_title", site.hero_title)
            site.hero_subtitle = request.POST.get("hero_subtitle", site.hero_subtitle)
            site.hero_cta_text = request.POST.get("hero_cta_text", site.hero_cta_text)
            site.save()
            ActivityLog.objects.create(admin_user=user_name, action="Updated", target="Homepage Hero")
            messages.success(request, "Homepage updated!")
            request.session["cms_section"] = "homepage"
            return redirect("admin_panel")

        elif action == "save_about":
            site.about_title = request.POST.get("about_title", site.about_title)
            site.about_description = request.POST.get("about_description", site.about_description)
            site.about_mission = request.POST.get("about_mission", site.about_mission)
            site.about_vision = request.POST.get("about_vision", site.about_vision)
            site.save()
            ActivityLog.objects.create(admin_user=user_name, action="Updated", target="About Company")
            messages.success(request, "About Company updated!")
            request.session["cms_section"] = "about"
            return redirect("admin_panel")

        elif action == "add_service":
            title = request.POST.get("title", "").strip()
            if title:
                Service.objects.create(
                    title=title,
                    slug=slugify(title),
                    tagline=request.POST.get("tagline", ""),
                    description=request.POST.get("description", ""),
                    highlights=request.POST.get("highlights", ""),
                )
                ActivityLog.objects.create(admin_user=user_name, action="Added", target=f"Service: {title}")
                messages.success(request, "Service added!")
            request.session["cms_section"] = "services"
            return redirect("admin_panel")

        elif action == "delete_service":
            svc = Service.objects.filter(pk=request.POST.get("id")).first()
            if svc:
                ActivityLog.objects.create(admin_user=user_name, action="Deleted", target=f"Service: {svc.title}")
                svc.delete()
            request.session["cms_section"] = "services"
            return redirect("admin_panel")

        elif action == "add_team":
            name = request.POST.get("name", "").strip()
            if name:
                TeamMember.objects.create(
                    name=name,
                    role=request.POST.get("role", "Team Member"),
                    bio=request.POST.get("bio", ""),
                    photo=request.FILES.get("photo"),
                    display_order=int(request.POST.get("display_order") or 5),
                )
                ActivityLog.objects.create(admin_user=user_name, action="Added", target=f"Team Member: {name}")
                messages.success(request, "Team member added!")
            request.session["cms_section"] = "team"
            return redirect("admin_panel")

        elif action == "delete_team":
            tm = TeamMember.objects.filter(pk=request.POST.get("id")).first()
            if tm:
                ActivityLog.objects.create(admin_user=user_name, action="Deleted", target=f"Team Member: {tm.name}")
                tm.delete()
            request.session["cms_section"] = "team"
            return redirect("admin_panel")

        elif action == "save_opportunity":
            opp_id = request.POST.get("id")
            data = {
                "title": request.POST.get("title", ""),
                "category": request.POST.get("category", "Internship"),
                "department": request.POST.get("department", "IT"),
                "company": request.POST.get("company", "Zestech Inc"),
                "location": request.POST.get("location", "Ahmedabad"),
                "job_type": request.POST.get("job_type", "Full Time"),
                "experience": request.POST.get("experience", "Fresher"),
                "skills": request.POST.get("skills", ""),
                "description": request.POST.get("description", ""),
                "responsibilities": request.POST.get("responsibilities", ""),
                "requirements": request.POST.get("requirements", ""),
                "last_date": request.POST.get("last_date") or None,
                "pdf_url": request.POST.get("pdf_url", ""),
                "video_url": request.POST.get("video_url", ""),
                "status": request.POST.get("status", "Published"),
            }
            if opp_id:
                JobOpening.objects.filter(pk=opp_id).update(**data)
                ActivityLog.objects.create(admin_user=user_name, action="Updated", target=f"Opportunity: {data['title']}")
            else:
                JobOpening.objects.create(**data)
                ActivityLog.objects.create(admin_user=user_name, action="Created", target=f"Opportunity: {data['title']}")
            messages.success(request, "Opportunity saved!")
            request.session["cms_section"] = "careers"
            return redirect("admin_panel")

        elif action == "toggle_opportunity":
            opp = JobOpening.objects.filter(pk=request.POST.get("id")).first()
            if opp:
                opp.status = "Draft" if opp.status == "Published" else "Published"
                opp.save()
                ActivityLog.objects.create(admin_user=user_name, action=f"Set {opp.status}", target=f"Opportunity: {opp.title}")
            request.session["cms_section"] = "careers"
            return redirect("admin_panel")

        elif action == "delete_opportunity":
            opp = JobOpening.objects.filter(pk=request.POST.get("id")).first()
            if opp:
                ActivityLog.objects.create(admin_user=user_name, action="Deleted", target=f"Opportunity: {opp.title}")
                opp.delete()
            request.session["cms_section"] = "careers"
            return redirect("admin_panel")

        elif action == "add_media":
            title = request.POST.get("title", "").strip()
            if title:
                MediaAsset.objects.create(
                    title=title,
                    file_type=request.POST.get("file_type", "image"),
                    file=request.FILES.get("file"),
                    external_url=request.POST.get("external_url", ""),
                    target_section=request.POST.get("target_section", "gallery"),
                )
                ActivityLog.objects.create(admin_user=user_name, action="Uploaded", target=f"Media: {title}")
                messages.success(request, "Media uploaded!")
            request.session["cms_section"] = "media"
            return redirect("admin_panel")

        elif action == "delete_media":
            m = MediaAsset.objects.filter(pk=request.POST.get("id")).first()
            if m:
                ActivityLog.objects.create(admin_user=user_name, action="Deleted", target=f"Media: {m.title}")
                m.delete()
            request.session["cms_section"] = "media"
            return redirect("admin_panel")

        elif action == "add_news":
            title = request.POST.get("title", "").strip()
            if title:
                BlogPost.objects.create(
                    title=title,
                    slug=slugify(title),
                    category=request.POST.get("category", "Latest News"),
                    author=user_name,
                    published_date=date.today(),
                    summary=request.POST.get("summary", ""),
                    content=request.POST.get("content", ""),
                    is_published=True,
                )
                ActivityLog.objects.create(admin_user=user_name, action="Published", target=f"News: {title}")
                messages.success(request, "News update published!")
            request.session["cms_section"] = "news"
            return redirect("admin_panel")

        elif action == "delete_news":
            b = BlogPost.objects.filter(pk=request.POST.get("id")).first()
            if b:
                ActivityLog.objects.create(admin_user=user_name, action="Deleted", target=f"News: {b.title}")
                b.delete()
            request.session["cms_section"] = "news"
            return redirect("admin_panel")

        elif action == "update_application_status":
            app = JobApplication.objects.filter(pk=request.POST.get("id")).first()
            if app:
                app.status = request.POST.get("status", app.status)
                app.save()
                ActivityLog.objects.create(admin_user=user_name, action="Updated Status", target=f"Application: {app.applicant_name}")
            request.session["cms_section"] = "applications"
            return redirect("admin_panel")

        elif action == "save_settings":
            site.seo_title = request.POST.get("seo_title", site.seo_title)
            site.seo_description = request.POST.get("seo_description", site.seo_description)
            site.phone_primary = request.POST.get("phone_primary", site.phone_primary)
            site.phone_secondary = request.POST.get("phone_secondary", site.phone_secondary)
            site.email_primary = request.POST.get("email_primary", site.email_primary)
            site.address = request.POST.get("address", site.address)
            site.footer_text = request.POST.get("footer_text", site.footer_text)
            site.save()
            ActivityLog.objects.create(admin_user=user_name, action="Updated", target="Website & SEO Settings")
            messages.success(request, "Website & SEO settings saved!")
            request.session["cms_section"] = "settings"
            return redirect("admin_panel")

        elif action == "add_staff":
            uname = request.POST.get("username", "").strip()
            pwd = request.POST.get("password", "").strip()
            email = request.POST.get("email", "").strip()
            if uname and pwd and not User.objects.filter(username=uname).exists():
                User.objects.create_user(username=uname, password=pwd, email=email, is_staff=True)
                ActivityLog.objects.create(admin_user=user_name, action="Created Staff", target=uname)
                messages.success(request, f"Staff user '{uname}' created!")
            request.session["cms_section"] = "staff"
            return redirect("admin_panel")

    context = {
        "site": site,
        "section": section,
        "total_opportunities": JobOpening.objects.count(),
        "active_opportunities": JobOpening.objects.filter(status="Published").count(),
        "total_applications": JobApplication.objects.count(),
        "new_enquiries": ContactInquiry.objects.count(),
        "total_media": MediaAsset.objects.count(),
        "published_updates": BlogPost.objects.filter(is_published=True).count(),
        "recent_applications": JobApplication.objects.all()[:5],
        "recent_media": MediaAsset.objects.all()[:5],
        "recent_logs": ActivityLog.objects.all()[:8],
        "services": Service.objects.all(),
        "team_members": TeamMember.objects.all(),
        "opportunities": JobOpening.objects.all(),
        "media_assets": MediaAsset.objects.all(),
        "blogs": BlogPost.objects.all(),
        "applications": JobApplication.objects.all(),
        "enquiries": ContactInquiry.objects.all(),
        "registrations": StudentRegistration.objects.all(),
        "subscribers": NewsletterSubscriber.objects.all(),
        "staff_users": User.objects.filter(is_staff=True),
        "logs": ActivityLog.objects.all()[:50],
    }
    return render(request, "core/admin_dashboard.html", context)
