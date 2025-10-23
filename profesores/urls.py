from django.urls import path
from .views import (
    ProfesorListView,
    ProfesorCreateView,
    ProfesorUpdateView,
    ProfesorDeleteView
)

urlpatterns = [
    path('', ProfesorListView.as_view(), name='profesor_listar'),
    path('crear/', ProfesorCreateView.as_view(), name='profesor_crear'),
    path('editar/<int:pk>/', ProfesorUpdateView.as_view(), name='profesor_editar'),
    path('eliminar/<int:pk>/', ProfesorDeleteView.as_view(), name='profesor_eliminar'),
]
