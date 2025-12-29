from django.shortcuts import render
from .models import Project


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def skills(request):
    return render(request, 'skills.html')


def projects(request):
    projects = Project.objects.all()
    return render(request, 'projects.html', {'projects': projects})


def contact(request):
    return render(request, 'contact.html')


def resume_en(request):
    return render(request, 'resume_en.html')


def resume_fa(request):
    return render(request, 'resume_fa.html')
