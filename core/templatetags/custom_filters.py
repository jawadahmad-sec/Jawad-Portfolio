from django import template

register = template.Library()


@register.filter
def split(value, delimiter):
    """Split a string by delimiter and return a list."""
    if not value:
        return []
    return value.split(delimiter)


@register.filter
def trim(value):
    """Trim whitespace from a string."""
    if not value:
        return ''
    return value.strip()