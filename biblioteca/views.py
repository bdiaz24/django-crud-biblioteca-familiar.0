from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Libro, Autor
from .forms import LibroForm

def lista_libros(request):
    libros = Libro.objects.all()
    return render(request, "biblioteca/lista_libros.html", {"libros": libros})

def crear_libro(request):
    if request.method == "POST":
        form = LibroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Libro creado exitosamente.")
            return redirect("lista_libros")
        else:
            messages.error(request, "Por favor, corrija los errores en el formulario.")
    else:
        form = LibroForm()
    return render(request, "biblioteca/form_libro.html", {"form": form})

def editar_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    if request.method == "POST":
        form = LibroForm(request.POST, instance=libro)
        if form.is_valid():
            form.save()
            messages.success(request, "Libro actualizado exitosamente.")
            return redirect("lista_libros")
        else:
            messages.error(request, "Por favor, corrija los errores en el formulario.")
    else:
        form = LibroForm(instance=libro)
    return render(request, "biblioteca/form_libro.html", {"form": form})

def eliminar_libro(request, pk):
    libro = get_object_or_404(Libro, pk=pk)
    if request.method == "POST":
        libro.delete()
        messages.success(request, "Libro eliminado exitosamente.")
        return redirect("lista_libros")
    return render(request, "biblioteca/confirmar_eliminar.html", {"libro": libro})