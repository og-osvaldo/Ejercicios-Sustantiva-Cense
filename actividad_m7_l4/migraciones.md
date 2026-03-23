1. ¿Qué es una migración en Django?

Una migración es un archivo de Python que guarda los cambios que haces en los modelos y permite aplicarlos automáticamente a la base de datos.

¿Qué problema soluciona?

Mantiene sincronizados los modelos del código con la estructura de la base de datos. Además, lleva un historial de cambios, lo que permite revertir modificaciones si algo sale mal.

¿Por qué no basta con modificar models.py?

Porque cambiar models.py solo modifica la definición de los modelos en el código. La base de datos es un sistema separado, por lo que necesita instrucciones explícitas para actualizar su estructura. Las migraciones se encargan de enviar esas instrucciones (por ej comandos como ALTER TABLE) a la base de datos.

4. Comandos ejecutados:

* Preparación del Entorno

Estos comandos se ejecutaron para aislar las librerías y preparar el proyecto:

    py -m venv venv

    venv\Scripts\activate

    python -m pip install --upgrade pip

    pip install django psycopg2-binary

* Creación del Proyecto y Aplicación

Comandos para generar la estructura base de Django:

    django-admin startproject config .

    python manage.py startapp libreria

*  Gestión de Migraciones

Estos son los comandos centrales de la actividad :

    python manage.py makemigrations: Escanea los modelos en models.py y genera los archivos de migración con los cambios detectados (como el nuevo campo isbn) .

    python manage.py migrate: Aplica las migraciones pendientes en la base de datos PostgreSQL, creando o modificando las tablas físicas.

    python manage.py showmigrations: Muestra el listado de todas las migraciones del proyecto y su estado de aplicación (marcado con una [X] si ya están en la base de datos) .

*  Manipulación de Datos (Shell)

Comandos para verificar la integridad de los datos y el funcionamiento del modelo:

    python manage.py shell: Abre la consola interactiva de Django.

    from libreria.models import Libro: Importa el modelo para ser utilizado.

    Libro.objects.create(...): Comando para insertar un nuevo registro en la base de datos.

    Libro.objects.all(): Recupera todos los registros existentes en la tabla.