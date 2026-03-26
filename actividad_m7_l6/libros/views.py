from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm # Importante para el registro
from django.contrib import messages
from .models import Libro
from .forms import LibroForm

# 1. LISTAR LIBROS
def listar_libros(request):
    libros = Libro.objects.all().order_by('-id')
    return render(request, 'lista_libros.html', {'libros': libros})

# 2. REGISTRO DE USUARIOS (Esta es la que faltaba)
def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'¡Felicidades {username}! Tu cuenta ha sido creada. Ya puedes iniciar sesión.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registro.html', {'form': form})

# 3. PANEL DE ADMINISTRACIÓN
@user_passes_test(lambda u: u.is_superuser)
def panel_admin(request):
    total_libros = Libro.objects.count()
    # Asegúrate de que el HTML se llame igual que aquí
    return render(request, 'panel_admin.html', {'total_libros': total_libros})

# 4. CREAR LIBRO
@login_required
def crear_libro(request):
    if request.method == 'POST':
        form = LibroForm(request.POST)
        if form.is_valid():
            libro = form.save(commit=False)
            libro.usuario = request.user 
            libro.save()
            messages.success(request, f'El libro "{libro.titulo}" fue añadido correctamente.')
            return redirect('listar_libros')
    else:
        form = LibroForm()
    return render(request, 'formulario_libro.html', {'form': form})

# 5. EDITAR LIBRO
@login_required
def editar_libro(request, id):
    libro = get_object_or_404(Libro, id=id)
    if request.method == 'POST':
        form = LibroForm(request.POST, instance=libro)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cambios guardados.')
            return redirect('listar_libros')
    else:
        form = LibroForm(instance=libro)
    return render(request, 'formulario_libro.html', {'form': form, 'libro': libro})

# 6. ELIMINAR LIBRO
@login_required
def eliminar_libro(request, id):
    libro = get_object_or_404(Libro, id=id)
    if request.method == 'POST':
        libro.delete()
        messages.success(request, 'Libro eliminado.')
        return redirect('listar_libros')
    return render(request, 'confirmar_eliminacion.html', {'libro': libro})