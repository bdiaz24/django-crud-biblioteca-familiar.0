from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=50, blank=True, null=True)
    fecha_nacimiento = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.nombre
    
    class Meta:
        verbose_name = "Autor"
        verbose_name_plural = "Autores"


class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    anio = models.PositiveIntegerField(verbose_name="Año")
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name="libros")

    def __str__(self):
        return f"{self.titulo} ({self.anio})"
    
    class Meta:
        verbose_name = "Libro"
        verbose_name_plural = "Libros"

# Create your models here.
