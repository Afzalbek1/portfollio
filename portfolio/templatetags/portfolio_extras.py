from django import template

register = template.Library()


@register.filter
def percent_of_five(value):
    """1-5 darajani foizga aylantiradi: 4 -> 80"""
    try:
        return int(value) * 20
    except (ValueError, TypeError):
        return 60


@register.filter
def split_comma(value):
    """'Django, PostgreSQL, Bootstrap' -> ['Django', 'PostgreSQL', 'Bootstrap']"""
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]
