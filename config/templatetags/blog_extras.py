import markdown as md
import nh3
from django import template
from django.utils.safestring import mark_safe

register = template.Library()


@register.filter
def markdown(text):
    html = md.markdown(text or "", extensions=["fenced_code", "tables", "nl2br", "sane_lists"])
    return mark_safe(nh3.clean(html))
