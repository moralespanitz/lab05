from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Profesor
from .forms import ProfesorForm


class ProfesorListView(ListView):
    """
    Vista para listar todos los profesores
    """
    model = Profesor
    template_name = 'profesores/listar.html'
    context_object_name = 'profesores'
    paginate_by = 10


class ProfesorCreateView(CreateView):
    """
    Vista para crear un nuevo profesor
    """
    model = Profesor
    form_class = ProfesorForm
    template_name = 'profesores/crear.html'
    success_url = reverse_lazy('profesor_listar')

    def form_valid(self, form):
        messages.success(self.request, 'Profesor creado exitosamente')
        return super().form_valid(form)


class ProfesorUpdateView(UpdateView):
    """
    Vista para actualizar un profesor existente
    """
    model = Profesor
    form_class = ProfesorForm
    template_name = 'profesores/editar.html'
    success_url = reverse_lazy('profesor_listar')

    def form_valid(self, form):
        messages.success(self.request, 'Profesor actualizado exitosamente')
        return super().form_valid(form)


class ProfesorDeleteView(DeleteView):
    """
    Vista para eliminar un profesor
    """
    model = Profesor
    template_name = 'profesores/confirmar_eliminar.html'
    success_url = reverse_lazy('profesor_listar')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Profesor eliminado exitosamente')
        return super().delete(request, *args, **kwargs)
