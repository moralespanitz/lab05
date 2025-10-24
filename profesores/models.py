from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Estudiante(models.Model):
    """Modelo para representar un Estudiante"""
    nombre = models.CharField(max_length=50, verbose_name="Nombre")
    apellido = models.CharField(max_length=50, verbose_name="Apellido")
    dni = models.CharField(max_length=20, unique=True, verbose_name="DNI")
    email = models.EmailField(max_length=100, unique=True, verbose_name="Email")
    telefono = models.CharField(max_length=20, blank=True, null=True, verbose_name="Teléfono")
    fecha_nacimiento = models.DateField(verbose_name="Fecha de Nacimiento")
    direccion = models.CharField(max_length=200, blank=True, null=True, verbose_name="Dirección")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    activo = models.BooleanField(default=True, verbose_name="Activo")

    class Meta:
        verbose_name = "Estudiante"
        verbose_name_plural = "Estudiantes"
        ordering = ['apellido', 'nombre']
        db_table = 'estudiante'

    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.dni}"

    @property
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"


class Profesor(models.Model):
    """Modelo para representar un Profesor"""
    nombre = models.CharField(max_length=50, verbose_name="Nombre")
    apellido = models.CharField(max_length=50, verbose_name="Apellido")
    dni = models.CharField(max_length=20, unique=True, verbose_name="DNI")
    email = models.EmailField(max_length=100, unique=True, verbose_name="Email")
    telefono = models.CharField(max_length=20, blank=True, null=True, verbose_name="Teléfono")
    especialidad = models.CharField(max_length=100, blank=True, null=True, verbose_name="Especialidad")
    titulo_academico = models.CharField(max_length=100, blank=True, null=True, verbose_name="Título Académico")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    activo = models.BooleanField(default=True, verbose_name="Activo")

    class Meta:
        verbose_name = "Profesor"
        verbose_name_plural = "Profesores"
        ordering = ['apellido', 'nombre']
        db_table = 'profesor'

    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.especialidad}"

    @property
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"


class Facultad(models.Model):
    """Modelo para representar una Facultad"""
    nombre = models.CharField(max_length=100, unique=True, verbose_name="Nombre")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")
    ubicacion = models.CharField(max_length=100, blank=True, null=True, verbose_name="Ubicación")
    decano = models.CharField(max_length=100, blank=True, null=True, verbose_name="Decano")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    activo = models.BooleanField(default=True, verbose_name="Activo")

    class Meta:
        verbose_name = "Facultad"
        verbose_name_plural = "Facultades"
        ordering = ['nombre']
        db_table = 'facultad'

    def __str__(self):
        return self.nombre


class Carrera(models.Model):
    """Modelo para representar una Carrera"""
    facultad = models.ForeignKey(Facultad, on_delete=models.RESTRICT, verbose_name="Facultad", related_name='carreras')
    nombre = models.CharField(max_length=100, unique=True, verbose_name="Nombre")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")
    duracion_semestres = models.IntegerField(verbose_name="Duración en Semestres")
    titulo_otorgado = models.CharField(max_length=100, blank=True, null=True, verbose_name="Título Otorgado")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    activo = models.BooleanField(default=True, verbose_name="Activo")

    class Meta:
        verbose_name = "Carrera"
        verbose_name_plural = "Carreras"
        ordering = ['nombre']
        db_table = 'carrera'

    def __str__(self):
        return f"{self.nombre} ({self.facultad.nombre})"


class Curso(models.Model):
    """Modelo para representar un Curso"""
    carrera = models.ForeignKey(Carrera, on_delete=models.RESTRICT, verbose_name="Carrera", related_name='cursos')
    codigo = models.CharField(max_length=20, unique=True, verbose_name="Código")
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")
    creditos = models.IntegerField(validators=[MinValueValidator(1)], verbose_name="Créditos")
    nivel_semestre = models.IntegerField(validators=[MinValueValidator(1)], verbose_name="Nivel/Semestre")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    activo = models.BooleanField(default=True, verbose_name="Activo")

    class Meta:
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"
        ordering = ['carrera', 'nivel_semestre', 'codigo']
        db_table = 'curso'

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


class Prerrequisito(models.Model):
    """Modelo para representar Prerrequisitos entre cursos"""
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE, verbose_name="Curso", related_name='prerrequisitos')
    curso_requerido = models.ForeignKey(Curso, on_delete=models.CASCADE, verbose_name="Curso Requerido", related_name='es_prerrequisito_de')
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")

    class Meta:
        verbose_name = "Prerrequisito"
        verbose_name_plural = "Prerrequisitos"
        unique_together = [['curso', 'curso_requerido']]
        db_table = 'prerrequisito'

    def __str__(self):
        return f"{self.curso.codigo} requiere {self.curso_requerido.codigo}"


class Seccion(models.Model):
    """Modelo para representar una Sección de un curso"""
    curso = models.ForeignKey(Curso, on_delete=models.RESTRICT, verbose_name="Curso", related_name='secciones')
    profesor = models.ForeignKey(Profesor, on_delete=models.RESTRICT, verbose_name="Profesor", related_name='secciones')
    codigo = models.CharField(max_length=20, verbose_name="Código de Sección")
    capacidad_maxima = models.IntegerField(validators=[MinValueValidator(1)], verbose_name="Capacidad Máxima")
    aula = models.CharField(max_length=50, blank=True, null=True, verbose_name="Aula")
    horario = models.CharField(max_length=50, blank=True, null=True, verbose_name="Horario")
    dias = models.CharField(max_length=50, blank=True, null=True, verbose_name="Días")
    periodo_academico = models.CharField(max_length=20, verbose_name="Período Académico")
    fecha_inicio = models.DateField(blank=True, null=True, verbose_name="Fecha de Inicio")
    fecha_fin = models.DateField(blank=True, null=True, verbose_name="Fecha de Fin")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")
    activo = models.BooleanField(default=True, verbose_name="Activo")

    class Meta:
        verbose_name = "Sección"
        verbose_name_plural = "Secciones"
        unique_together = [['curso', 'codigo', 'periodo_academico']]
        ordering = ['periodo_academico', 'curso', 'codigo']
        db_table = 'seccion'

    def __str__(self):
        return f"{self.curso.codigo}-{self.codigo} ({self.periodo_academico})"

    @property
    def matriculados(self):
        return self.matriculas.filter(estado__in=['PENDIENTE', 'PAGADO', 'COMPLETADO']).count()

    @property
    def vacantes_disponibles(self):
        return self.capacidad_maxima - self.matriculados


class Matricula(models.Model):
    """Modelo para representar una Matrícula"""
    ESTADOS = [
        ('PENDIENTE', 'Pendiente'),
        ('PAGADO', 'Pagado'),
        ('ANULADO', 'Anulado'),
        ('COMPLETADO', 'Completado'),
    ]

    estudiante = models.ForeignKey(Estudiante, on_delete=models.RESTRICT, verbose_name="Estudiante", related_name='matriculas')
    seccion = models.ForeignKey(Seccion, on_delete=models.RESTRICT, verbose_name="Sección", related_name='matriculas')
    fecha_matricula = models.DateField(auto_now_add=True, verbose_name="Fecha de Matrícula")
    estado = models.CharField(max_length=20, choices=ESTADOS, default='PENDIENTE', verbose_name="Estado")
    costo = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)], verbose_name="Costo")
    metodo_pago = models.CharField(max_length=50, blank=True, null=True, verbose_name="Método de Pago")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")

    class Meta:
        verbose_name = "Matrícula"
        verbose_name_plural = "Matrículas"
        unique_together = [['estudiante', 'seccion']]
        ordering = ['-fecha_matricula']
        db_table = 'matricula'

    def __str__(self):
        return f"{self.estudiante.nombre_completo} - {self.seccion}"


class Pago(models.Model):
    """Modelo para representar un Pago"""
    ESTADOS_PAGO = [
        ('PENDIENTE', 'Pendiente'),
        ('PROCESADO', 'Procesado'),
        ('RECHAZADO', 'Rechazado'),
    ]

    matricula = models.ForeignKey(Matricula, on_delete=models.RESTRICT, verbose_name="Matrícula", related_name='pagos')
    fecha_pago = models.DateField(auto_now_add=True, verbose_name="Fecha de Pago")
    monto = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0.01)], verbose_name="Monto")
    metodo_pago = models.CharField(max_length=50, verbose_name="Método de Pago")
    referencia = models.CharField(max_length=100, blank=True, null=True, verbose_name="Referencia")
    estado = models.CharField(max_length=20, choices=ESTADOS_PAGO, default='PROCESADO', verbose_name="Estado")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")

    class Meta:
        verbose_name = "Pago"
        verbose_name_plural = "Pagos"
        ordering = ['-fecha_pago']
        db_table = 'pago'

    def __str__(self):
        return f"Pago {self.referencia} - S/. {self.monto}"


class Calificacion(models.Model):
    """Modelo para representar una Calificación"""
    matricula = models.OneToOneField(Matricula, on_delete=models.RESTRICT, verbose_name="Matrícula", related_name='calificacion')
    nota = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0), MaxValueValidator(20)], blank=True, null=True, verbose_name="Nota")
    observacion = models.TextField(blank=True, null=True, verbose_name="Observación")
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de Registro")

    class Meta:
        verbose_name = "Calificación"
        verbose_name_plural = "Calificaciones"
        ordering = ['-fecha_registro']
        db_table = 'calificacion'

    def __str__(self):
        return f"{self.matricula.estudiante.nombre_completo} - {self.matricula.seccion.curso.nombre}: {self.nota}"

    @property
    def aprobado(self):
        return self.nota >= 10.5 if self.nota else False
