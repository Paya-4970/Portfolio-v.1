from django.contrib import admin
from .models import Profile, Resume, Project, Certifications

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

