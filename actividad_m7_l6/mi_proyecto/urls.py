from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from libros import views as libros_views 

urlpatterns = [
    # Admin nativo de Django
    path('admin/', admin.site.urls),
    
    # Autenticación (Login y Logout)
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    #  Registro de nuevos usuarios 
    path('registro/', libros_views.registro, name='registro'),

    # Panel de Administración Personalizado
    path('panel-admin/', libros_views.panel_admin, name='panel_admin'),

    # URLs de tu aplicación de libros 
    path('', include('libros.urls')), 
]