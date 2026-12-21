from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("index.php", views.home, name="home_php"),
    path("about/", views.about, name="about"),
    path("about.php", views.about, name="about_php"),
    path("services/", views.services_list, name="services"),
    path("services/video/", views.video_showcase, name="video"),
    path("services/<slug:slug>/", views.service_detail, name="service_detail"),
    path("subjects/", views.subjects, name="subjects"),
    path("placement/", views.placement, name="placement"),
    path("careers/", views.careers, name="careers"),
    path("careers.php", views.careers, name="careers_php"),
    path("register/", views.register, name="register"),
    path("register.php", views.register, name="register_php"),
    path("contact/", views.contact, name="contact"),
    path("Contact.php", views.contact, name="contact_php"),
    path("blog/", views.blog_list, name="blog"),
    path("blog/<slug:slug>/", views.blog_detail, name="blog_detail"),
    path("gallery/", views.gallery, name="gallery"),
    path("newsletter/subscribe/", views.newsletter_subscribe, name="newsletter_subscribe"),
]
