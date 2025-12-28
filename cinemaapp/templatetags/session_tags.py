from django import template

register = template.Library()

@register.filter
def get_item(value, key):
    """Безопасное получение значения из словаря"""
    if isinstance(value, dict):
        return value.get(key)
    return None