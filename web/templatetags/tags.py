from django import template
from ..models import Project, Certifications

register = template.Library()

@register.simple_tag
def show_projects():
    return Project.objects.all()[:3]

@register.simple_tag
def show_certifications():
    return Certifications.objects.all()[:3]

@register.filter
def split_lines(value):
    if not value:
        return []
    return value.splitlines()
