from django.shortcuts import render
from .models import Resume, Project, Certifications

def first_page(request):
    return render(request, 'web/first-page.html')

def resume(request, resume_id=None):
    if resume_id:
        resume = Resume.objects.get(id=resume_id)
        return render(request, 'web/resume-details.html', {'resume': resume})
    else:
        resumes = Resume.objects.all()
        return render(request, 'web/resume.html', {'resumes': resumes})
    
def projects(request, project_id=None):
    if project_id:
        project = Project.objects.get(id=project_id)
        return render(request, 'web/project-details.html', {'project': project})
    else:
        projects = Project.objects.all()
        return render(request, 'web/projects.html', {'projects': projects})
    
    
def my_certifications(request, cer_id=None):
    if cer_id:
        certification = Certifications.objects.get(id = cer_id)
        return render(request, 'web/certification-details.html',{'certification':certification})
    else:
        certifications = Certifications.objects.all()
        return render(request, 'web/certification.html',{'certifications':certifications})

