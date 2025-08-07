from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

app_name = 'web'

urlpatterns = [
    path('',views.first_page, name='first_page'),
    # RESUME
    path('resume/',views.resume, name='resume'),
    path('resume/<int:resume_id>/',views.resume, name='resume_detail'),
    # PROJECTS
    path('my/projects/',views.projects, name='projects'),
    path('my/projects/<int:project_id>/',views.projects, name='project_detail'),
    # CERTIFICATION
    path('my/certifications/all/',views.my_certifications, name='certifications'),
    path('my/certifications/<int:cer_id>/',views.my_certifications, name='certification_detail'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
