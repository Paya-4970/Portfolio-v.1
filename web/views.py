from django.shortcuts import render, redirect, get_object_or_404
from .models import Resume, Project, Certifications, Experience, Education, Skills
from .forms import ContactFormGet
from django.http import FileResponse

def first_page(request):    
    if request.method == 'POST':
        form = ContactFormGet(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = ContactFormGet()
    
    return render(request, 'web/first-page.html' , {'form':form})

def about_me(request):
    return render(request, 'web/about-me.html')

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
    
def my_education(request, ed_id=None):
    if ed_id:
        education = Education.objects.get(id=ed_id)
        return render(request, 'web/education-details.html',{'education':education})
    else:
        educations = Education.objects.all()
        return render(request, 'web/education.html',{'educations':educations})
 
def my_experience(request, ex_id=None):
    if ex_id:
        experience = Experience.objects.get(id=ex_id)
        return render(request, 'web/experience-details.html',{'experience':experience})
    else:
        experiences = Experience.objects.all()
        return render(request, 'web/experience.html',{'experiences':experiences})
    
def my_skills(request, sk_id):
    if sk_id:
        skill = Skills.objects.get(id=sk_id)
        return render(request, 'web/skill-details.html',{'skill':skill})
    else:
        skills = Skills.objects.all()
        return render(request, 'web/skill.html',{'skills':skills})
    
def contact(request):
    if request.method == 'POST':
        form = ContactFormGet(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = ContactFormGet()
    
    return render(request, 'contact/contact-form.html',{'form':form})


def download_resume(request, resume_id):
    resume = get_object_or_404(Resume, id=resume_id)
    response = FileResponse(resume.file, as_attachment=True, filename=resume.file.name.split('/')[-1])
    return response