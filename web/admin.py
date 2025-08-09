from django.contrib import admin
from .models import Profile, Resume, Project, Certifications, Education, Experience, Skills, Category, ContactForm

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['name','age']


@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ['id','url','title']


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ['title','url_site']


@admin.register(Certifications)
class CertificationsAdmin(admin.ModelAdmin):
    list_display = ['title','get_from','score']


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['title','learn_from','still_learn']
    

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['job_title','company','still_work']

@admin.register(Skills)
class SkillsAdmin(admin.ModelAdmin):
    list_display = ['title','professionality','category']
    
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['mode']
    
@admin.register(ContactForm)
class ContactFormAdmin(admin.ModelAdmin):
    list_display = ['id','name','subject','send_at']