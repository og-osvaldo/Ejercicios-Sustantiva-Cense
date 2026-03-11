Actividad N° 2: Conexión a Base de Datos y Uso del ORM en Django

Este documento detalla el proceso de configuración de PostgreSQL y el uso del ORM de Django para la gestión de un modelo de librería.

1. Conexión a PostgreSQL

Instalación del adaptador: Se instaló la librería necesaria para permitir la comunicación entre Django y PostgreSQL mediante el comando:

pip install psycopg2-binary


Creación de la base de datos: Se creó una base de datos vacía en PostgreSQL denominada libreria.

Configuración en settings.py: Se configuró el diccionario DATABASES para utilizar el motor de PostgreSQL. Los parámetros incluyen el nombre de la base de datos, usuario, contraseña, host (localhost) y puerto (5432).

2. Definición del Modelo

Se creó el modelo Libro dentro de la aplicación con los campos requeridos: titulo, autor, anio_publicacion y disponible.

Clave primaria por defecto: En Django, si no se define explícitamente una clave primaria, el framework crea automáticamente un campo llamado id de tipo AutoField (incremental), que actúa como la clave primaria.

Clave primaria compuesta: Para definir una clave primaria compuesta manualmente, se debe utilizar la opción unique_together dentro de la clase Meta del modelo. Esto garantiza que la combinación de dos o más campos sea única, aunque a nivel de ORM se siga utilizando el id oculto o se maneje una lógica de restricción de base de datos.

3. Aplicar Migraciones

Se ejecutaron los comandos de migración para sincronizar el modelo con la base de datos real:

python manage.py makemigrations: Analiza el archivo models.py y genera los archivos de instrucciones (migraciones) necesarios para reflejar los cambios.

python manage.py migrate: Ejecuta dichas instrucciones en PostgreSQL, creando las tablas correspondientes.

4. Operaciones CRUD (vía Shell)

A continuación se detallan los comandos ejecutados en el shell de Django (python manage.py shell) para gestionar los datos:

- Ingreso al Shell e Importación:

from libreria.models import Libro


- Crear un nuevo libro:

libro = Libro.objects.create(
    titulo="Mentalidad Topuria",
    autor="Miquel Blázquez",
    anio_publicacion=2025,
    disponible=True
)


- Listar todos los libros:

Libro.objects.all()


- Buscar un libro por su título:

Libro.objects.filter(titulo="Mentalidad Topuria")


- Actualizar el campo disponible:

libro = Libro.objects.get(titulo="Mentalidad Topuria")
libro.disponible = False
libro.save()


- Revisar cambios:

Libro.objects.get(titulo="Mentalidad Topuria")


- Eliminar un libro:

libro = Libro.objects.get(titulo="Mentalidad Topuria")
libro.delete()


- Verificar eliminación:

Libro.objects.all()


- Salir del shell:

exit()

