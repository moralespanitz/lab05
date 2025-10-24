from django.shortcuts import render
from django.contrib import messages
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, TemplateView
from django.urls import reverse_lazy
from .models import (
    Estudiante, Profesor, Facultad, Carrera, Curso,
    Seccion, Matricula, Pago, Calificacion
)
from .forms import ProfesorForm


class DashboardView(TemplateView):
    """Vista principal del dashboard"""
    template_name = 'dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_estudiantes'] = Estudiante.objects.filter(activo=True).count()
        context['total_profesores'] = Profesor.objects.filter(activo=True).count()
        context['total_facultades'] = Facultad.objects.filter(activo=True).count()
        context['total_carreras'] = Carrera.objects.filter(activo=True).count()
        context['total_cursos'] = Curso.objects.filter(activo=True).count()
        context['total_secciones'] = Seccion.objects.filter(activo=True).count()
        context['total_matriculas'] = Matricula.objects.count()
        context['total_pagos_procesados'] = Pago.objects.filter(estado='PROCESADO').count()

        # Últimas matrículas
        context['ultimas_matriculas'] = Matricula.objects.select_related(
            'estudiante', 'seccion__curso', 'seccion__profesor'
        ).order_by('-fecha_matricula')[:10]

        return context


class EstudianteListView(ListView):
    """Vista para listar todos los estudiantes"""
    model = Estudiante
    template_name = 'estudiantes/listar.html'
    context_object_name = 'estudiantes'
    paginate_by = 20

    def get_queryset(self):
        return Estudiante.objects.filter(activo=True).order_by('apellido', 'nombre')


class ProfesorListView(ListView):
    """Vista para listar todos los profesores"""
    model = Profesor
    template_name = 'profesores/listar.html'
    context_object_name = 'profesores'
    paginate_by = 20

    def get_queryset(self):
        return Profesor.objects.filter(activo=True).order_by('apellido', 'nombre')


class MatriculaListView(ListView):
    """Vista para listar todas las matrículas"""
    model = Matricula
    template_name = 'matriculas/listar.html'
    context_object_name = 'matriculas'
    paginate_by = 20

    def get_queryset(self):
        return Matricula.objects.select_related(
            'estudiante', 'seccion__curso', 'seccion__profesor'
        ).order_by('-fecha_matricula')


class CursoListView(ListView):
    """Vista para listar todos los cursos"""
    model = Curso
    template_name = 'cursos/listar.html'
    context_object_name = 'cursos'
    paginate_by = 20

    def get_queryset(self):
        return Curso.objects.select_related('carrera__facultad').filter(activo=True).order_by('carrera', 'nivel_semestre')


class ProfesorCreateView(CreateView):
    """Vista para crear un nuevo profesor"""
    model = Profesor
    form_class = ProfesorForm
    template_name = 'profesores/crear.html'
    success_url = reverse_lazy('profesor_listar')

    def form_valid(self, form):
        messages.success(self.request, 'Profesor creado exitosamente')
        return super().form_valid(form)


class ProfesorUpdateView(UpdateView):
    """Vista para actualizar un profesor existente"""
    model = Profesor
    form_class = ProfesorForm
    template_name = 'profesores/editar.html'
    success_url = reverse_lazy('profesor_listar')

    def form_valid(self, form):
        messages.success(self.request, 'Profesor actualizado exitosamente')
        return super().form_valid(form)


class ProfesorDeleteView(DeleteView):
    """Vista para eliminar un profesor"""
    model = Profesor
    template_name = 'profesores/confirmar_eliminar.html'
    success_url = reverse_lazy('profesor_listar')

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Profesor eliminado exitosamente')
        return super().delete(request, *args, **kwargs)
