from django.db import models


class Profesor(models.Model):
    """
    Modelo para representar un Profesor en la universidad
    """
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    apellido = models.CharField(max_length=100, verbose_name="Apellido")
    email = models.EmailField(max_length=150, unique=True, verbose_name="Email")
    especialidad = models.CharField(max_length=100, verbose_name="Especialidad")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")

    class Meta:
        verbose_name = "Profesor"
        verbose_name_plural = "Profesores"
        ordering = ['-fecha_registro']

    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.especialidad}"

    @property
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"
