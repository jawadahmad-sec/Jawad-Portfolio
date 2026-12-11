from django.shortcuts import render
from .models import Certification, Project, Profile, ResearchInterest


def home(request):
    """Homepage view that fetches all certifications, projects, and profile data."""
    # Get or create a single Profile instance (for a single-portfolio setup)
    profile, created = Profile.objects.get_or_create(id=1, defaults={
        'name': 'Jawad Ahmad',
        'title': 'BSCS Student | Cybersecurity Engineer',
        'bio': 'Freelance Linux & Cybersecurity Engineer building resilient infrastructure and security solutions.',
        'email': 'jawad@example.com',
    })

    certifications = Certification.objects.all()
    projects = Project.objects.all()
    fyp_project = Project.objects.filter(is_fyp=True).first()
    research_interests = ResearchInterest.objects.all()

    context = {
        'profile': profile,
        'certifications': certifications,
        'projects': projects,
        'fyp_project': fyp_project,
        'research_interests': research_interests,
    }
    return render(request, 'home.html', context)