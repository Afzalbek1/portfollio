from django.shortcuts import render
from .models import Skill, Project, Profile
from blog.models import Post


def home(request):
    context = {
        "profile": Profile.objects.first(),
        "skills": Skill.objects.all(),
        "projects": Project.objects.filter(featured=True),
        "latest_posts": Post.objects.filter(published=True)[:3],
    }
    return render(request, "portfolio/home.html", context)
