from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("projects/", views.projects, name="projects"),
    path("resume/", views.resume_en, name="resume_en"),
    path("resume/fa/", views.resume_fa, name="resume_fa"),
    path("about/", views.about, name="about"),
    path("skills/", views.skills, name="skills"),
    path("contact/", views.contact, name="contact"),
]
