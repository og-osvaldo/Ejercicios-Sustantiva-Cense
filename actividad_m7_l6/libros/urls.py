from django.urls import path
from . import views

urlpatterns = [
    path('', views.listar_libros, name='listar_libros'), 
    path('crear/', views.crear_libro, name='crear_libro'), 
    path('editar/<int:id>/', views.editar_libro, name='editar_libro'), 
    path('eliminar/<int:id>/', views.eliminar_libro, name='eliminar_libro'), 
    path('registro/', views.registro, name='registro'),
    path('panel-admin/', views.panel_admin, name='panel_admin'),
]