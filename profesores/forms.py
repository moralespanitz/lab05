from django import forms
from .models import Profesor


class ProfesorForm(forms.ModelForm):
    """
    Formulario para crear y editar profesores
    """
    class Meta:
        model = Profesor
        fields = ['nombre', 'apellido', 'dni', 'email', 'telefono', 'especialidad', 'titulo_academico']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ingrese el nombre'
            }),
            'apellido': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ingrese el apellido'
            }),
            'dni': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ingrese el DNI'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'profesor@universidad.edu'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ingrese el teléfono'
            }),
            'especialidad': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ingrese la especialidad'
            }),
            'titulo_academico': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ej: Doctor en Ciencias de la Computación'
            }),
        }
        labels = {
            'nombre': 'Nombre',
            'apellido': 'Apellido',
            'dni': 'DNI',
            'email': 'Correo Electrónico',
            'telefono': 'Teléfono',
            'especialidad': 'Especialidad',
            'titulo_academico': 'Título Académico',
        }
