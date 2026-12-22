from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("api/register/", views.api_register, name="api_register"),
    path("api/contact/", views.api_contact, name="api_contact"),
    path("api/apply/", views.api_apply, name="api_apply"),
    path("api/chatbot/", views.api_chatbot, name="api_chatbot"),
    path("newsletter/subscribe/", views.newsletter_subscribe, name="newsletter_subscribe"),
    path("admin-panel/", views.admin_panel, name="admin_panel"),
    path("admin-panel/login/", views.admin_panel_login, name="admin_panel_login"),
    path("admin-panel/logout/", views.admin_panel_logout, name="admin_panel_logout"),
]
