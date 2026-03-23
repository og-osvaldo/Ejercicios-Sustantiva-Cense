# Importaciones necesarias para que Django funcione en este script
import os
import django
from django.db import connection

# Configura el entorno de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'configuracion.settings')
django.setup()

# Importamos el modelo y funciones de agregación
from biblioteca.models import Libro
from django.db.models import Count

# --- 1. RECUPERACIÓN DE REGISTROS ---
# Obtiene todos los libros de la base de datos 
todos = Libro.objects.all()

# Filtra libros donde el autor es exactamente el indicado 
gabriel = Libro.objects.filter(autor="Gabriel García Márquez")

# Filtra libros con un número de páginas mayor a 200 (__gt significa 'greater than')
mas_200 = Libro.objects.filter(paginas__gt=200)

# --- 2. FILTROS Y EXCLUSIONES ---
# Filtra solo los registros donde el campo disponible es True
disponibles = Libro.objects.filter(disponible=True)

# Quita de los resultados los libros que tengan menos de 100 páginas 
mas_de_100 = Libro.objects.exclude(paginas__lt=100)

# --- 3. CONSULTAS PERSONALIZADAS CON SQL ---
# Ejecuta una consulta SQL pura para traer libros ordenados por título 
libros_ordenados = Libro.objects.raw('SELECT * FROM biblioteca_libro ORDER BY titulo')

# Usa el cursor de conexión para ejecutar una query manual de conteo 
with connection.cursor() as cursor:
    cursor.execute("SELECT autor, COUNT(*) FROM biblioteca_libro GROUP BY autor")
    resultados_sql = cursor.fetchall()

# --- 4. CAMPOS ESPECÍFICOS Y ANOTACIONES ---
# Trae solo la columna de títulos para ahorrar memoria 
titulos = Libro.objects.only('titulo')

# Crea un resumen que cuenta cuántos libros tiene cada autor 
conteo_autores = Libro.objects.values('autor').annotate(total=Count('id'))