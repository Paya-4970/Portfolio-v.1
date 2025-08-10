from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

app_name = 'web'

urlpatterns = [
    path('',views.first_page, name='first_page'),
    path('about/me',views.about_me, name='about_me'),
    # RESUME
    path('resume/',views.resume, name='resume'),
    path('resume/<int:resume_id>/',views.resume, name='resume_detail'),
    path('download/resume/<int:resume_id>',views.download_resume, name='download_resume'),
    # PROJECTS
    path('my/projects/',views.projects, name='projects'),
    path('my/projects/<int:project_id>/',views.projects, name='project_detail'),
    # CERTIFICATION
    path('my/certifications/all/',views.my_certifications, name='certifications'),
    path('my/certifications/<int:cer_id>/',views.my_certifications, name='certification_detail'),
    # EXPERIENCE
    path('my/experience/list',views.my_experience,name='experience_list'),
    path('my/experience/list/<int:ex_id>',views.my_experience,name='experiences_detail'),
    # EDUCATION
    path('my/education/all/list',views.my_education, name='educations_list'),
    path('my/education/list/detail/<int:ed_id>',views.my_education, name='educations_detail'),
    # CONTACTFORM
    path('contact/form/sending', views.contact, name='contact_form'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
