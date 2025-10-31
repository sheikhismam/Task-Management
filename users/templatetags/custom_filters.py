from django import template
from datetime import datetime

register = template.Library()

@register.filter
def humanized_date(value):
    if value:
        today = datetime.now().date()
        if value.date() == today:
            return f'Today at {value.strftime("%I:%M %p")}'
        elif value.date() == today.replace(day= today.day -1):
            return f'Yesterday at {value.strftime('%I:%M %p')}'
        else:
            return f'{value.date().strftime('%B %d, %Y')} at {value.strftime('%I:%M %p')}'
    return 'NO login record available'
