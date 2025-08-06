from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

app_name = 'web'

urlpatterns = [
    path('',views.first_page, name='first_page'),
    path('resume/',views.resume, name='resume'),
    path('resume/<int:resume_id>/',views.resume, name='resume_detail'),
    path('my/projects/',views.projects, name='projects'),
    path('my/projects/<int:project_id>/',views.projects, name='project_detail'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
