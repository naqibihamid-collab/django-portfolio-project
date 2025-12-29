from django.shortcuts import render, get_object_or_404
from django.core.mail import send_mail
from django.conf import settings

from .models import Project
from ..portfolio_app.forms import ContactForm


def home(request):
    projects = Project.objects.all().order_by("-id")[:3]
    return render(request, "home.html", {
        "projects": projects
    })


def projects_list(request):
    projects = Project.objects.all().order_by("-id")
    return render(request, "projects.html", {
        "projects": projects
    })


def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    return render(request, "project_detail.html", {
        "project": project
    })


def about(request):
    return render(request, "about.html")


def skills(request):
    skills_list = [
        "Python",
        "Django",
        "HTML & CSS",
        "Bootstrap",
        "Git & GitHub",
        "PostgreSQL",
    ]
    return render(request, "skills.html", {
        "skills": skills_list
    })


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            send_mail(
                subject=f"New message from {form.cleaned_data['name']}",
                message=form.cleaned_data["message"],
                from_email=form.cleaned_data["email"],
                recipient_list=[settings.DEFAULT_FROM_EMAIL],
                fail_silently=False,
            )
            return render(request, "contact_success.html")
    else:
        form = ContactForm()

    return render(request, "contact.html", {
        "form": form
    })
