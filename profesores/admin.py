from django.contrib import admin
from .models import Profesor


@admin.register(Profesor)
class ProfesorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'apellido', 'email', 'especialidad', 'fecha_registro')
    list_filter = ('especialidad', 'fecha_registro')
    search_fields = ('nombre', 'apellido', 'email', 'especialidad')
    ordering = ('-fecha_registro',)
    readonly_fields = ('fecha_registro',)
