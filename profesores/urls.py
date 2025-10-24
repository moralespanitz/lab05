from django.urls import path
from .views import (
    DashboardView,
    EstudianteListView,
    ProfesorListView,
    ProfesorCreateView,
    ProfesorUpdateView,
    ProfesorDeleteView,
    MatriculaListView,
    CursoListView,
)

urlpatterns = [
    # Dashboard
    path('', DashboardView.as_view(), name='dashboard'),

    # Estudiantes
    path('estudiantes/', EstudianteListView.as_view(), name='estudiante_listar'),

    # Profesores
    path('profesores/', ProfesorListView.as_view(), name='profesor_listar'),
    path('profesores/crear/', ProfesorCreateView.as_view(), name='profesor_crear'),
    path('profesores/editar/<int:pk>/', ProfesorUpdateView.as_view(), name='profesor_editar'),
    path('profesores/eliminar/<int:pk>/', ProfesorDeleteView.as_view(), name='profesor_eliminar'),

    # Matrículas
    path('matriculas/', MatriculaListView.as_view(), name='matricula_listar'),

    # Cursos
    path('cursos/', CursoListView.as_view(), name='curso_listar'),
]
