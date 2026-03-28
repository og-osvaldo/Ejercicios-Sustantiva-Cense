1. ¿Qué son las aplicaciones preinstaladas y dónde se ubican?

Definición: Son módulos de software que Django incluye por defecto para resolver tareas comunes (autenticación, administración, sesiones) sin que el desarrollador tenga que programarlas desde cero.
Ubicación: Se declaran y activan en el archivo settings.py, específicamente dentro de la lista INSTALLED_APPS.
2. Bloque INSTALLED_APPS y sus funciones:

    django.contrib.admin: Proporciona la interfaz gráfica de administración de datos.

    django.contrib.auth: Maneja el sistema de autenticación (usuarios, grupos, permisos).

    django.contrib.contenttypes: Permite que los permisos se asocien a modelos específicos.

    django.contrib.sessions: Permite almacenar datos de los visitantes en el servidor de forma temporal.

    django.contrib.messages: Sistema para mostrar notificaciones de un solo uso al usuario.

    django.contrib.staticfiles: Gestiona archivos como CSS, JavaScript e imágenes.

3. Interacción con modelos (El Shell)

Se ejecutaron los siguientes comandos en el shell para probar el funcionamiento de los modelos de autenticación:
Python

from django.contrib.auth.models import User, Group
from django.contrib.sessions.models import Session

# Crear un usuario de prueba
user = User.objects.create_user('rafael_test', 'test@correo.com', 'password123')

# Crear un grupo y asignar al usuario
group = Group.objects.create(name='Editores')
user.groups.add(group)

# Consultar sesiones (aparece [] si no hay login previo)
print(Session.objects.all())

4. Reflexión final

    ¿Cuál de estas aplicaciones crees que es más importante para el desarrollo de una aplicación real y por qué?
    Considero que django.contrib.auth es la más importante. Casi cualquier aplicación web moderna requiere un sistema robusto para registrar usuarios, iniciar sesión de forma segura y proteger rutas. Programar la seguridad y la encriptación de contraseñas desde cero es complejo; tenerlo preinstalado ahorra muchísimo trabajo.

    ¿Qué te llamó la atención al explorar el sistema de administración de Django?
    Lo que más llama la atención es que genera una interfaz visual completa de manera totalmente automática sin tener que escribir una sola línea de código en la vista. Solamente con tener la base de datos configurada, el panel interpreta la estructura de los datos y los muestra.