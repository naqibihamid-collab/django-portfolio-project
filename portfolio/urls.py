from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("skills/", views.skills, name="skills"),
    path("contact/", views.contact, name="contact"),

    # ✅ صفحه لیست پروژه‌ها
    path("projects/", views.projects, name="projects"),

    # جزئیات هر پروژه
    path("project/<int:project_id>/", views.project_detail, name="project_detail"),
]
