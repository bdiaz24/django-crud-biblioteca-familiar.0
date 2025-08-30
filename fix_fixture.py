import json
import sys
import os

# Configurar Django
sys.path.append('.')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

import django
django.setup()

from django.core import serializers
from biblioteca.models import Autor, Libro

print("Creando fixture sin BOM...")

# Obtener todos los datos
autores = Autor.objects.all()
libros = Libro.objects.all()
all_data = list(autores) + list(libros)

if not all_data:
    print("⚠️  No hay datos en la base de datos. Creando datos de ejemplo...")
    
    # Crear datos de ejemplo si no existen
    autor1 = Autor.objects.create(
        nombre="Gabriel García Márquez", 
        nacionalidad="Colombiano", 
        fecha_nacimiento="1927-03-06"
    )
    autor2 = Autor.objects.create(
        nombre="Isabel Allende", 
        nacionalidad="Chilena", 
        fecha_nacimiento="1942-08-02"
    )
    autor3 = Autor.objects.create(
        nombre="Mario Vargas Llosa", 
        nacionalidad="Peruano", 
        fecha_nacimiento="1936-03-28"
    )
    
    Libro.objects.create(titulo="Cien años de soledad", anio=1967, autor=autor1)
    Libro.objects.create(titulo="El amor en los tiempos del cólera", anio=1985, autor=autor1)
    Libro.objects.create(titulo="La casa de los espíritus", anio=1982, autor=autor2)
    Libro.objects.create(titulo="La ciudad y los perros", anio=1963, autor=autor3)
    
    print("✅ Datos de ejemplo creados")
    
    # Obtener los datos nuevamente
    autores = Autor.objects.all()
    libros = Libro.objects.all()
    all_data = list(autores) + list(libros)

# Serializar a JSON
data = serializers.serialize('json', all_data, indent=2)

# Guardar en archivo SIN BOM
with open('datos_ejemplo.json', 'w', encoding='utf-8') as f:
    f.write(data)

print("✅ Fixture creado exitosamente: datos_ejemplo.json")
print(f"📊 Total de objetos: {len(all_data)}")
print("📋 Para cargar los datos: python manage.py loaddata datos_ejemplo.json")