from django import forms
from .models import Profesor


class ProfesorForm(forms.ModelForm):
    """
    Formulario para crear y editar profesores
    """
    class Meta:
        model = Profesor
        fields = ['nombre', 'apellido', 'email', 'especialidad']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ingrese el nombre'
            }),
            'apellido': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ingrese el apellido'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'profesor@universidad.edu'
            }),
            'especialidad': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ingrese la especialidad'
            }),
        }
        labels = {
            'nombre': 'Nombre',
            'apellido': 'Apellido',
            'email': 'Correo Electrónico',
            'especialidad': 'Especialidad',
        }
