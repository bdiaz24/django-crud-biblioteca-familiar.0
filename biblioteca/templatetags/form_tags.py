from django import template

register = template.Library()

@register.filter(name='add_class')
def add_class(field, css):
    """Agrega clases CSS a un campo de formulario de Django"""
    return field.as_widget(attrs={"class": css})
