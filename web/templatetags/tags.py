from django import template
from ..models import Project

register = template.Library()

@register.simple_tag
def show_projects():
    return Project.objects.all()[:3]

@register.filter
def split_lines(value):
    if not value:
        return []
    return value.splitlines()