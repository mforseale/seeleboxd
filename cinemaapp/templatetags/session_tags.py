from django import template

register = template.Library()

@register.filter
def get_item(dictionary, key):
    return dictionary.get(key, {})

@register.filter
def get_item_nested(dictionary, key):
    keys = key.split('.')
    for k in keys:
        dictionary = dictionary.get(k, {})
    return dictionary
from django import template

register = template.Library()

@register.filter
def get_item(dictionary, key):
    return dictionary.get(key)

@register.filter
def add_str(arg1, arg2):
    """Конкатенация двух строк в шаблоне"""
    return str(arg1) + str(arg2)