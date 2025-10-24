from django.contrib import admin
from .models import (
    Estudiante, Profesor, Facultad, Carrera, Curso,
    Prerrequisito, Seccion, Matricula, Pago, Calificacion
)


@admin.register(Estudiante)
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('dni', 'nombre', 'apellido', 'email', 'telefono', 'activo')
    list_filter = ('activo', 'fecha_registro')
    search_fields = ('nombre', 'apellido', 'dni', 'email')
    ordering = ('apellido', 'nombre')
    readonly_fields = ('fecha_registro',)


@admin.register(Profesor)
class ProfesorAdmin(admin.ModelAdmin):
    list_display = ('dni', 'nombre', 'apellido', 'email', 'especialidad', 'titulo_academico', 'activo')
    list_filter = ('especialidad', 'activo', 'fecha_registro')
    search_fields = ('nombre', 'apellido', 'dni', 'email', 'especialidad')
    ordering = ('apellido', 'nombre')
    readonly_fields = ('fecha_registro',)


@admin.register(Facultad)
class FacultadAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'decano', 'ubicacion', 'activo')
    list_filter = ('activo',)
    search_fields = ('nombre', 'decano')
    readonly_fields = ('fecha_registro',)


@admin.register(Carrera)
class CarreraAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'facultad', 'duracion_semestres', 'titulo_otorgado', 'activo')
    list_filter = ('facultad', 'activo')
    search_fields = ('nombre', 'titulo_otorgado')
    readonly_fields = ('fecha_registro',)


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'carrera', 'creditos', 'nivel_semestre', 'activo')
    list_filter = ('carrera', 'nivel_semestre', 'activo')
    search_fields = ('codigo', 'nombre')
    ordering = ('carrera', 'nivel_semestre', 'codigo')
    readonly_fields = ('fecha_registro',)


@admin.register(Prerrequisito)
class PrerrequisitoAdmin(admin.ModelAdmin):
    list_display = ('curso', 'curso_requerido', 'fecha_registro')
    search_fields = ('curso__codigo', 'curso_requerido__codigo')
    readonly_fields = ('fecha_registro',)


@admin.register(Seccion)
class SeccionAdmin(admin.ModelAdmin):
    list_display = ('curso', 'codigo', 'profesor', 'periodo_academico', 'capacidad_maxima', 'matriculados', 'aula', 'activo')
    list_filter = ('periodo_academico', 'curso__carrera', 'activo')
    search_fields = ('curso__codigo', 'curso__nombre', 'profesor__apellido', 'codigo')
    ordering = ('-periodo_academico', 'curso', 'codigo')
    readonly_fields = ('fecha_registro',)

    def matriculados(self, obj):
        return obj.matriculados
    matriculados.short_description = 'Matriculados'


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ('estudiante', 'seccion', 'fecha_matricula', 'estado', 'costo', 'metodo_pago')
    list_filter = ('estado', 'fecha_matricula', 'seccion__periodo_academico')
    search_fields = ('estudiante__dni', 'estudiante__apellido', 'seccion__curso__codigo')
    ordering = ('-fecha_matricula',)
    readonly_fields = ('fecha_registro',)


@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = ('matricula', 'fecha_pago', 'monto', 'metodo_pago', 'referencia', 'estado')
    list_filter = ('estado', 'metodo_pago', 'fecha_pago')
    search_fields = ('referencia', 'matricula__estudiante__apellido')
    ordering = ('-fecha_pago',)
    readonly_fields = ('fecha_registro',)


@admin.register(Calificacion)
class CalificacionAdmin(admin.ModelAdmin):
    list_display = ('matricula', 'nota', 'aprobado', 'observacion')
    list_filter = ('matricula__seccion__periodo_academico',)
    search_fields = ('matricula__estudiante__apellido', 'matricula__seccion__curso__nombre')
    ordering = ('-fecha_registro',)
    readonly_fields = ('fecha_registro',)

    def aprobado(self, obj):
        return '✓' if obj.aprobado else '✗'
    aprobado.short_description = 'Aprobado'
