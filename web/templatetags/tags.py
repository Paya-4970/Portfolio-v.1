from django import template
from ..models import Project, Certifications, Education, Experience

register = template.Library()

@register.simple_tag
def show_projects():
    return Project.objects.all()[:3]

@register.simple_tag
def show_experience():
    return Experience.objects.all()[:3]

@register.simple_tag
def show_certifications():
    return Certifications.objects.all()[:3]

@register.simple_tag
def show_education():
    return Education.objects.all()[:2]

@register.filter
def split_lines(value):
    if not value:
        return []
    return value.splitlines()
