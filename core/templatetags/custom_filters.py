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


@register.filter
def replace(value, arg):
    """
    Replace all occurrences of a substring in a string.
    Usage: {{ value|replace:"old,new" }} - replaces "old" with "new"
    """
    if not value:
        return ''
    if not arg:
        return value
    try:
        old, new = arg.split(',', 1)
        return value.replace(old, new)
    except ValueError:
        return value