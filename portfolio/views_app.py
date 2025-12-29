# portfolio/views_api.py
from django.http import JsonResponse
from .models import Project


def projects_api(request):
    """
    GET /api/projects/  -> returns list of projects as JSON
    """
    projects = Project.objects.all().order_by('-created_at')
    data = []
    for p in projects:
        data.append({
            "id": p.id,
            "title": p.title,
            "description": p.description,
            "image": request.build_absolute_uri(p.image.url) if p.image else None,
            "created_at": p.created_at.isoformat(),
            "link": getattr(p, 'link', None)  # if model has link
        })
    return JsonResponse(data, safe=False)
