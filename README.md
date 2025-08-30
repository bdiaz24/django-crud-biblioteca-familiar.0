# Sistema de Biblioteca Familiar 📚

Sistema CRUD desarrollado en Django para la gestión de libros y autores de una biblioteca familiar.

## 🚀 Características

- **CRUD Completo**: Create, Read, Update, Delete para Libros y Autores
- **Interfaz Intuitiva**: Formularios integrados con Bootstrap 5
- **Gestión de Autores**: Selección de autores existentes o creación de nuevos
- **Panel Admin**: Interfaz administrativa personalizada
- **Validaciones**: Completo sistema de validaciones frontend y backend

## 📋 Modelo de Datos
+-------------+ +-------------+
| Autor | | Libro |
+-------------+ +-------------+
| id |1 * | id |
| nombre |-------| titulo |
| nacionalidad| | anio |
| fecha_nacim | | autor_id |
+-------------+ +-------------+
## 🛠️ Tecnologías Utilizadas

- **Django 5.2.5** - Framework web
- **Bootstrap 5.3** - Framework CSS
- **SQLite** - Base de datos (por defecto)
- **Python 3.8+** - Lenguaje de programación

## 📦 Instalación

### Prerrequisitos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de instalación

1. **Clonar el repositorio**
```bash
git clone [URL_DEL_REPOSITORIO]
cd biblioteca_familiar

Crear entorno virtual

bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# o
venv\Scripts\activate     # Windows
Instalar dependencias

bash
pip install -r requirements.txt
Configurar base de datos

bash
python manage.py migrate
Crear superusuario

bash
python manage.py createsuperuser
Ejecutar el servidor

bash
python manage.py runserver
Acceder a la aplicación

Usuario: http://localhost:8000

Admin: http://localhost:8000/admin

👤 Credenciales de Prueba
Usuario Administrador
Usuario: admin

Contraseña: admin123

Acceso: Panel completo de administración

Usuario Demo
Usuario: invitado

Contraseña: invitado123

Acceso: Solo lectura (si implementas permisos)

📖 Funcionalidades

Para Usuarios Regulares:
📖 Ver listado de todos los libros

🔍 Buscar y filtrar libros

➕ Crear nuevos libros (con autor existente o nuevo)

✏️ Editar libros existentes

🗑️ Eliminar libros (con confirmación)

👥 Gestionar autores desde el formulario de libros

Para Administradores:
👑 Panel administrativo completo

📊 Gestión avanzada de autores y libros

🔧 Herramientas de búsqueda y filtrado

⚙️ Configuraciones del sistema

🖼️ Capturas de Pantalla
Lista de Libros
biblioteca_familiar\screenshots\lista_libros.png

Formulario de Libro
biblioteca_familiar\screenshots\formulario_libro.png

Panel de Administración
biblioteca_familiar\screenshots\admin_panel.png

Confirmación de Eliminación
biblioteca_familiar\screenshots\confirmar_eliminar.png

🎯 Estructura del Proyecto
text
biblioteca_familiar/
├── core/                 # Configuración del proyecto
├── biblioteca/           # Aplicación principal
│   ├── migrations/       # Migraciones de base de datos
│   ├── templates/        # Plantillas HTML
│   ├── models.py         # Modelos de datos
│   ├── views.py          # Vistas y lógica
│   ├── forms.py          # Formularios
│   └── admin.py          # Configuración admin
├── requirements.txt      # Dependencias
├── manage.py            # Script de gestión
└── README.md           # Este archivo
🔧 Comandos Útiles
bash
# Crear migraciones
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Ejecutar tests
python manage.py test

# Cargar datos de ejemplo
python manage.py loaddata datos_ejemplo.json
📝 Rutas Principales
/ - Lista de libros (página principal)

/libro/crear/ - Crear nuevo libro

/libro/editar/<id>/ - Editar libro existente

/libro/eliminar/<id>/ - Eliminar libro

/admin/ - Panel de administración

🐛 Solución de Problemas
Error: "ModuleNotFoundError"
bash
# Asegúrate de estar en el entorno virtual
source venv/bin/activate
Error: "Database is locked"
bash
# Detén y reinicia el servidor
python manage.py runserver
Error: "Migration conflicts"
bash
# Elimina la base de datos y migraciones
rm db.sqlite3
rm -rf biblioteca/migrations/__pycache__
python manage.py makemigrations
python manage.py migrate
📞 Soporte
Para soporte técnico o preguntas sobre el proyecto, contactar a:

Email: blancadiazingsemi@gmail.com

GitHub: https://github.com/bdiaz24

📄 Licencia
Este proyecto está bajo la Licencia MIT. Ver el archivo LICENSE para más detalles.

¡Gracias por usar el Sistema de Biblioteca Familiar! 📚✨



## 📂 Datos de Demostración

Para cargar datos de ejemplo, ejecute:

```bash
python manage.py Shell

from biblioteca.models import Autor, Libro

# Crear autores
autor1 = Autor.objects.create(nombre="Gabriel García Márquez", nacionalidad="Colombiano", fecha_nacimiento="1927-03-06")
autor2 = Autor.objects.create(nombre="Isabel Allende", nacionalidad="Chilena", fecha_nacimiento="1942-08-02") 
autor3 = Autor.objects.create(nombre="Mario Vargas Llosa", nacionalidad="Peruano", fecha_nacimiento="1936-03-28")

# Crear libros
Libro.objects.create(titulo="Cien años de soledad", anio=1967, autor=autor1)
Libro.objects.create(titulo="El amor en los tiempos del cólera", anio=1985, autor=autor1)
Libro.objects.create(titulo="La casa de los espíritus", anio=1982, autor=autor2)
Libro.objects.create(titulo="La ciudad y los perros", anio=1963, autor=autor3)

print("Datos de ejemplo creados exitosamente!")
exit()
