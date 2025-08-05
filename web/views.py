from django.shortcuts import render
from .models import Resume

def first_page(request):
    return render(request, 'web/first-page.html')

def resume(request, resume_id=None):
    if resume_id:
        resume = Resume.objects.get(id=resume_id)
        return render(request, 'web/resume-details.html', {'resume': resume})
    else:
        resumes = Resume.objects.all()
        return render(request, 'web/resume.html', {'resumes': resumes})
