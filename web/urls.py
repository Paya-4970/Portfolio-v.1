from django.urls import path
from . import views

app_name = 'web'

urlpatterns = [
    path('',views.first_page, name='first_page')
]
