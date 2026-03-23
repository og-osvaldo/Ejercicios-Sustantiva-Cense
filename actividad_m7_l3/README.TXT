1. CONFIGURACIÓN DEL ENTORNO:
   - Se creó un entorno virtual (venv) y se activó para aislar las dependencias del proyecto.
   - Se instaló el framework Django y la librería psycopg2-binary para la conexión con PostgreSQL.

2. CREACIÓN DEL PROYECTO Y APLICACIÓN:
   - Se inició el proyecto Django mediante 'django-admin startproject'.
   - Se creó la aplicación denominada 'blog' para gestionar las entidades solicitadas.

3. CONFIGURACIÓN DE BASE DE DATOS:
   - Se creó manualmente la base de datos en pgAdmin 4.
   - Se configuró el archivo 'settings.py' con las credenciales de acceso a Postgres (USER, PASSWORD, NAME, HOST, PORT).

4. DISEÑO DEL MODELO DE DATOS:
   - En 'blog/models.py' se diseñaron las entidades 'Autor' y 'Articulo'.
   - Se estableció una relación de llave foránea (ForeignKey) para que cada artículo esté vinculado a un autor.

5. MIGRACIONES:
   - Se ejecutó 'makemigrations' para generar los archivos de migración basados en los modelos.
   - Se ejecutó 'migrate' para propagar y crear las tablas físicas en la base de datos Postgres.

6. PRUEBAS ORM:
   - Se utilizó la shell de Django para interactuar con la base de datos.
   - Se crearon registros de prueba para autores y artículos, y se verificó su existencia mediante consultas ORM (Articulo.objects.all()).