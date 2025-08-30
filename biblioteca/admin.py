from django.contrib import admin
from .models import Autor, Libro

admin.site.site_header = "Biblioteca Santamaría Díaz - Administración"
admin.site.site_title = "Biblioteca Santamaría Díaz"
admin.site.index_title = "Panel de administración"

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ("nombre", "nacionalidad", "fecha_nacimiento")

@admin.register(Libro)
class LibroAdmin(admin.ModelAdmin):
    list_display = ("titulo", "anio", "autor")
    search_fields = ("titulo",)
