1. Flujo de una Operación CRUD

El flujo sigue el patrón MVT (Modelo-Vista-Template):

    Modelo: Define la tabla Libro en la base de datos con los campos título, autor y año.

    Vista: Procesa la lógica (ej. guardar un nuevo libro o buscar uno existente para editar).

    Template: Muestra la información al usuario mediante archivos HTML.

    ORM: Actúa como puente para realizar consultas SQL a la base de datos de forma automática.

2. Enrutamiento y Parámetros Dinámicos

    Rutas Estáticas: Se usaron para funciones generales como /libros/ (listar) y /libros/crear/.

    Parámetros Dinámicos: Se implementó <int:id> en las URLs de edición y eliminación. Esto permite que Django identifique automáticamente qué registro específico debe afectar basándose en su ID único.

    Etiqueta {% url %}: Permite crear enlaces dinámicos entre las vistas, facilitando el mantenimiento del código.

3. Seguridad y Buenas Prácticas

    Protección CSRF: Se incluyó {% csrf_token %} en todos los formularios para evitar ataques de falsificación de peticiones en sitios cruzados.

    Herencia de Plantillas: Se utilizó un archivo base.html para evitar la duplicación de código en la interfaz.