from django import template

register = template.Library()

@register.filter
def index(sequence, position):
    """Return the element at the given index of a list"""
    try:
        return sequence[position]
    except (IndexError, TypeError):
        return ''
