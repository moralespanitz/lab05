from django.core.management.base import BaseCommand
from profesores.models import (
    Estudiante, Profesor, Facultad, Carrera, Curso,
    Prerrequisito, Seccion, Matricula, Pago, Calificacion
)
from datetime import date
from decimal import Decimal


class Command(BaseCommand):
    help = 'Carga datos iniciales completos del sistema de matrícula'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.HTTP_INFO('='*70))
        self.stdout.write(self.style.HTTP_INFO(' CARGA DE DATOS INICIALES - SISTEMA DE MATRÍCULA UNIVERSITARIA'))
        self.stdout.write(self.style.HTTP_INFO('='*70))

        # 1. ESTUDIANTES
        self.stdout.write('\n1. Cargando Estudiantes...')
        estudiantes_data = [
            ('Juan', 'Pérez García', '12345678', 'juan.perez@universidad.edu', '987654321', date(2002, 5, 15), 'Av. Principal 123, Lima'),
            ('María', 'López Rodríguez', '23456789', 'maria.lopez@universidad.edu', '987654322', date(2001, 8, 22), 'Jr. Los Olivos 456, Lima'),
            ('Carlos', 'Ramírez Silva', '34567890', 'carlos.ramirez@universidad.edu', '987654323', date(2003, 2, 10), 'Calle Las Flores 789, Callao'),
            ('Ana', 'Torres Mendoza', '45678901', 'ana.torres@universidad.edu', '987654324', date(2002, 11, 30), 'Av. Universitaria 321, Lima'),
            ('Luis', 'Gonzales Vega', '56789012', 'luis.gonzales@universidad.edu', '987654325', date(2001, 7, 18), 'Jr. Libertad 654, Lima'),
            ('Sofia', 'Martínez Cruz', '67890123', 'sofia.martinez@universidad.edu', '987654326', date(2003, 4, 25), 'Av. Los Próceres 987, San Isidro'),
            ('Diego', 'Fernández Rojas', '78901234', 'diego.fernandez@universidad.edu', '987654327', date(2002, 9, 12), 'Calle Real 147, Miraflores'),
            ('Laura', 'Sánchez Vargas', '89012345', 'laura.sanchez@universidad.edu', '987654328', date(2001, 12, 5), 'Jr. San Martín 258, Lima'),
            ('Roberto', 'Castro Flores', '90123456', 'roberto.castro@universidad.edu', '987654329', date(2003, 1, 20), 'Av. Javier Prado 369, San Borja'),
            ('Valentina', 'Herrera Díaz', '01234567', 'valentina.herrera@universidad.edu', '987654330', date(2002, 6, 8), 'Calle Luna 741, Surco'),
        ]

        estudiantes = {}
        for nombre, apellido, dni, email, telefono, fecha_nac, direccion in estudiantes_data:
            est, created = Estudiante.objects.get_or_create(
                dni=dni,
                defaults={'nombre': nombre, 'apellido': apellido, 'email': email,
                         'telefono': telefono, 'fecha_nacimiento': fecha_nac, 'direccion': direccion}
            )
            estudiantes[dni] = est
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ {est.nombre_completo}'))

        # 2. PROFESORES
        self.stdout.write('\n2. Cargando Profesores...')
        profesores_data = [
            ('Alberto', 'Gutiérrez Ramos', '11111111', 'alberto.gutierrez@universidad.edu', '999111222', 'Ingeniería de Software', 'Doctor en Ciencias de la Computación'),
            ('Carmen', 'Ruiz Paredes', '22222222', 'carmen.ruiz@universidad.edu', '999222333', 'Base de Datos', 'Magister en Informática'),
            ('Fernando', 'Morales Campos', '33333333', 'fernando.morales@universidad.edu', '999333444', 'Redes y Comunicaciones', 'Doctor en Telecomunicaciones'),
            ('Patricia', 'Silva Montoya', '44444444', 'patricia.silva@universidad.edu', '999444555', 'Inteligencia Artificial', 'Doctor en Ciencias de la Computación'),
            ('Ricardo', 'Navarro Ortiz', '55555555', 'ricardo.navarro@universidad.edu', '999555666', 'Administración de Empresas', 'MBA - Magister en Administración'),
            ('Gabriela', 'Rojas Delgado', '66666666', 'gabriela.rojas@universidad.edu', '999666777', 'Contabilidad', 'Contador Público Colegiado'),
            ('Javier', 'Mendoza Salas', '77777777', 'javier.mendoza@universidad.edu', '999777888', 'Estructuras de Datos', 'Magister en Ciencias de la Computación'),
            ('Isabel', 'Cruz Zavala', '88888888', 'isabel.cruz@universidad.edu', '999888999', 'Matemáticas', 'Doctor en Matemáticas Aplicadas'),
            ('Miguel', 'Vega Torres', '99999999', 'miguel.vega@universidad.edu', '999999000', 'Física', 'Doctor en Física'),
            ('Elena', 'Paredes Luna', '10101010', 'elena.paredes@universidad.edu', '999000111', 'Programación', 'Magister en Ingeniería de Software'),
        ]

        profesores = {}
        for nombre, apellido, dni, email, telefono, especialidad, titulo in profesores_data:
            prof, created = Profesor.objects.get_or_create(
                dni=dni,
                defaults={'nombre': nombre, 'apellido': apellido, 'email': email,
                         'telefono': telefono, 'especialidad': especialidad, 'titulo_academico': titulo}
            )
            profesores[dni] = prof
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ {prof.nombre_completo} - {especialidad}'))

        # 3. FACULTADES
        self.stdout.write('\n3. Cargando Facultades...')
        facultades_data = [
            ('Facultad de Ingeniería', 'Facultad dedicada a las carreras de ingeniería y tecnología', 'Edificio A - Campus Principal', 'Dr. Jorge Ramírez'),
            ('Facultad de Ciencias Empresariales', 'Facultad enfocada en administración, contabilidad y negocios', 'Edificio B - Campus Principal', 'Dra. Martha Sánchez'),
            ('Facultad de Ciencias', 'Facultad de ciencias básicas y aplicadas', 'Edificio C - Campus Principal', 'Dr. Pedro Villanueva'),
            ('Facultad de Humanidades', 'Facultad de estudios humanísticos y sociales', 'Edificio D - Campus Norte', 'Dra. Rosa Mendoza'),
        ]

        facultades = {}
        for nombre, desc, ubicacion, decano in facultades_data:
            fac, created = Facultad.objects.get_or_create(
                nombre=nombre,
                defaults={'descripcion': desc, 'ubicacion': ubicacion, 'decano': decano}
            )
            facultades[nombre] = fac
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ {nombre}'))

        # 4. CARRERAS
        self.stdout.write('\n4. Cargando Carreras...')
        ing = facultades['Facultad de Ingeniería']
        emp = facultades['Facultad de Ciencias Empresariales']
        cie = facultades['Facultad de Ciencias']
        hum = facultades['Facultad de Humanidades']

        carreras_data = [
            (ing, 'Ingeniería de Sistemas', 'Carrera enfocada en el desarrollo de software y sistemas informáticos', 10, 'Ingeniero de Sistemas'),
            (ing, 'Ingeniería Industrial', 'Carrera orientada a la optimización de procesos industriales', 10, 'Ingeniero Industrial'),
            (ing, 'Ingeniería Civil', 'Carrera dedicada al diseño y construcción de infraestructura', 10, 'Ingeniero Civil'),
            (emp, 'Administración de Empresas', 'Carrera enfocada en la gestión y dirección de organizaciones', 10, 'Licenciado en Administración'),
            (emp, 'Contabilidad', 'Carrera especializada en contabilidad y finanzas', 10, 'Contador Público'),
            (cie, 'Matemática', 'Carrera de estudios avanzados en matemáticas', 10, 'Licenciado en Matemática'),
            (hum, 'Psicología', 'Carrera del comportamiento humano y salud mental', 10, 'Licenciado en Psicología'),
        ]

        carreras = {}
        for facultad, nombre, desc, duracion, titulo in carreras_data:
            carr, created = Carrera.objects.get_or_create(
                nombre=nombre,
                defaults={'facultad': facultad, 'descripcion': desc, 'duracion_semestres': duracion, 'titulo_otorgado': titulo}
            )
            carreras[nombre] = carr
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ {nombre}'))

        # 5. CURSOS
        self.stdout.write('\n5. Cargando Cursos...')
        ing_sistemas = carreras['Ingeniería de Sistemas']
        administracion = carreras['Administración de Empresas']
        contabilidad = carreras['Contabilidad']

        cursos_data = [
            (ing_sistemas, 'IS101', 'Introducción a la Programación', 'Fundamentos de programación y lógica computacional', 4, 1),
            (ing_sistemas, 'IS102', 'Matemática Básica', 'Álgebra y trigonometría para ingeniería', 4, 1),
            (ing_sistemas, 'IS201', 'Programación Orientada a Objetos', 'Paradigma de programación orientada a objetos', 4, 2),
            (ing_sistemas, 'IS202', 'Estructura de Datos', 'Estructuras de datos fundamentales y algoritmos', 4, 2),
            (ing_sistemas, 'IS301', 'Base de Datos', 'Diseño e implementación de bases de datos', 4, 3),
            (ing_sistemas, 'IS302', 'Desarrollo Web', 'Tecnologías para desarrollo de aplicaciones web', 4, 3),
            (ing_sistemas, 'IS401', 'Ingeniería de Software', 'Metodologías y procesos de desarrollo de software', 4, 4),
            (ing_sistemas, 'IS402', 'Inteligencia Artificial', 'Fundamentos de IA y machine learning', 4, 4),
            (administracion, 'AD101', 'Fundamentos de Administración', 'Principios básicos de la administración', 3, 1),
            (administracion, 'AD102', 'Contabilidad General', 'Introducción a la contabilidad financiera', 3, 1),
            (administracion, 'AD201', 'Marketing', 'Estrategias de marketing y comportamiento del consumidor', 3, 2),
            (administracion, 'AD301', 'Finanzas Corporativas', 'Gestión financiera empresarial', 4, 3),
            (contabilidad, 'CO101', 'Contabilidad Básica', 'Fundamentos de contabilidad', 4, 1),
            (contabilidad, 'CO201', 'Contabilidad de Costos', 'Sistemas de costeo y control de costos', 4, 2),
            (contabilidad, 'CO301', 'Auditoría', 'Principios y técnicas de auditoría', 4, 3),
        ]

        cursos = {}
        for carrera, codigo, nombre, desc, creditos, nivel in cursos_data:
            curso, created = Curso.objects.get_or_create(
                codigo=codigo,
                defaults={'carrera': carrera, 'nombre': nombre, 'descripcion': desc, 'creditos': creditos, 'nivel_semestre': nivel}
            )
            cursos[codigo] = curso
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ {codigo} - {nombre}'))

        # 6. PRERREQUISITOS
        self.stdout.write('\n6. Cargando Prerrequisitos...')
        prereq_data = [
            ('IS201', 'IS101'), ('IS202', 'IS201'), ('IS301', 'IS202'),
            ('IS302', 'IS201'), ('IS401', 'IS301'), ('IS402', 'IS202'),
            ('CO201', 'CO101'), ('CO301', 'CO201'),
        ]

        for curso_cod, req_cod in prereq_data:
            prereq, created = Prerrequisito.objects.get_or_create(
                curso=cursos[curso_cod],
                curso_requerido=cursos[req_cod]
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ {curso_cod} requiere {req_cod}'))

        # 7. SECCIONES
        self.stdout.write('\n7. Cargando Secciones...')
        secciones_data = [
            (cursos['IS101'], profesores['11111111'], 'A', 30, 'LAB-101', '08:00-10:00', 'Lunes,Miércoles', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['IS101'], profesores['10101010'], 'B', 30, 'LAB-102', '10:00-12:00', 'Martes,Jueves', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['IS102'], profesores['88888888'], 'A', 35, 'AULA-201', '14:00-16:00', 'Lunes,Miércoles', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['IS201'], profesores['11111111'], 'A', 30, 'LAB-103', '08:00-10:00', 'Martes,Jueves', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['IS202'], profesores['77777777'], 'A', 30, 'LAB-104', '10:00-12:00', 'Lunes,Miércoles', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['IS301'], profesores['22222222'], 'A', 30, 'LAB-201', '14:00-16:00', 'Martes,Jueves', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['IS302'], profesores['10101010'], 'A', 25, 'LAB-202', '16:00-18:00', 'Lunes,Miércoles', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['IS401'], profesores['11111111'], 'A', 30, 'AULA-301', '08:00-10:00', 'Lunes,Miércoles,Viernes', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['IS402'], profesores['44444444'], 'A', 25, 'LAB-301', '14:00-16:00', 'Martes,Jueves', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['AD101'], profesores['55555555'], 'A', 40, 'AULA-101', '08:00-10:00', 'Lunes,Miércoles', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['AD102'], profesores['66666666'], 'A', 40, 'AULA-102', '10:00-12:00', 'Martes,Jueves', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['AD201'], profesores['55555555'], 'A', 35, 'AULA-103', '14:00-16:00', 'Lunes,Miércoles', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['AD301'], profesores['55555555'], 'A', 35, 'AULA-104', '16:00-18:00', 'Martes,Jueves', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['CO101'], profesores['66666666'], 'A', 35, 'AULA-105', '08:00-10:00', 'Lunes,Miércoles', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
            (cursos['CO201'], profesores['66666666'], 'A', 30, 'AULA-106', '10:00-12:00', 'Martes,Jueves', '2025-1', date(2025, 3, 10), date(2025, 7, 15)),
        ]

        secciones = []
        for curso, profesor, codigo, cap, aula, horario, dias, periodo, f_ini, f_fin in secciones_data:
            secc, created = Seccion.objects.get_or_create(
                curso=curso,
                codigo=codigo,
                periodo_academico=periodo,
                defaults={'profesor': profesor, 'capacidad_maxima': cap, 'aula': aula,
                         'horario': horario, 'dias': dias, 'fecha_inicio': f_ini, 'fecha_fin': f_fin}
            )
            secciones.append(secc)
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ {curso.codigo}-{codigo} ({periodo})'))

        # 8. MATRÍCULAS
        self.stdout.write('\n8. Cargando Matrículas...')
        matriculas_data = [
            (estudiantes['12345678'], secciones[0], 'PAGADO', Decimal('350.00'), 'Tarjeta de crédito'),
            (estudiantes['12345678'], secciones[2], 'PAGADO', Decimal('350.00'), 'Tarjeta de crédito'),
            (estudiantes['23456789'], secciones[1], 'PAGADO', Decimal('350.00'), 'Transferencia bancaria'),
            (estudiantes['23456789'], secciones[2], 'PAGADO', Decimal('350.00'), 'Transferencia bancaria'),
            (estudiantes['34567890'], secciones[0], 'PAGADO', Decimal('350.00'), 'Efectivo'),
            (estudiantes['34567890'], secciones[2], 'PAGADO', Decimal('350.00'), 'Efectivo'),
            (estudiantes['45678901'], secciones[3], 'PAGADO', Decimal('350.00'), 'Tarjeta de débito'),
            (estudiantes['45678901'], secciones[4], 'PAGADO', Decimal('350.00'), 'Tarjeta de débito'),
            (estudiantes['56789012'], secciones[3], 'PAGADO', Decimal('350.00'), 'Transferencia bancaria'),
            (estudiantes['56789012'], secciones[4], 'PAGADO', Decimal('350.00'), 'Transferencia bancaria'),
            (estudiantes['67890123'], secciones[5], 'PAGADO', Decimal('350.00'), 'Tarjeta de crédito'),
            (estudiantes['67890123'], secciones[6], 'PAGADO', Decimal('350.00'), 'Tarjeta de crédito'),
            (estudiantes['78901234'], secciones[5], 'COMPLETADO', Decimal('350.00'), 'Efectivo'),
            (estudiantes['78901234'], secciones[6], 'COMPLETADO', Decimal('350.00'), 'Efectivo'),
            (estudiantes['89012345'], secciones[7], 'PAGADO', Decimal('350.00'), 'Transferencia bancaria'),
            (estudiantes['89012345'], secciones[8], 'PAGADO', Decimal('350.00'), 'Transferencia bancaria'),
            (estudiantes['90123456'], secciones[9], 'PAGADO', Decimal('300.00'), 'Tarjeta de crédito'),
            (estudiantes['90123456'], secciones[10], 'PAGADO', Decimal('300.00'), 'Tarjeta de crédito'),
            (estudiantes['01234567'], secciones[9], 'PAGADO', Decimal('300.00'), 'Efectivo'),
            (estudiantes['01234567'], secciones[10], 'PAGADO', Decimal('300.00'), 'Efectivo'),
        ]

        matriculas = []
        for estudiante, seccion, estado, costo, metodo in matriculas_data:
            mat, created = Matricula.objects.get_or_create(
                estudiante=estudiante,
                seccion=seccion,
                defaults={'estado': estado, 'costo': costo, 'metodo_pago': metodo}
            )
            matriculas.append(mat)
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ {estudiante.nombre_completo} → {seccion}'))

        # 9. PAGOS
        self.stdout.write('\n9. Cargando Pagos...')
        for i, mat in enumerate(matriculas, 1):
            pago, created = Pago.objects.get_or_create(
                matricula=mat,
                defaults={
                    'monto': mat.costo,
                    'metodo_pago': mat.metodo_pago or 'Tarjeta de crédito',
                    'referencia': f'REF-{i:04d}',
                    'estado': 'PROCESADO'
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ Pago {pago.referencia}'))

        # 10. CALIFICACIONES
        self.stdout.write('\n10. Cargando Calificaciones...')
        notas = [16.5, 14.0, 15.5, 13.0, 17.0, 12.5, 18.0, 14.5, 16.0, 15.0, 13.5, 17.5, 19.0, 16.5]
        observaciones = [
            'Excelente desempeño en el curso', 'Buen rendimiento académico',
            'Muy buen estudiante, participativo', 'Rendimiento satisfactorio',
            'Destacado en prácticas de laboratorio', 'Aprobado, necesita mejorar en teoría',
            'Excelente alumno, uno de los mejores del curso', 'Buen desempeño general',
            'Muy buen nivel académico', 'Buen estudiante, constante en su trabajo',
            'Aprobado con rendimiento satisfactorio', 'Excelente trabajo en proyectos',
            'Sobresaliente, mejor alumno del curso', 'Muy buen rendimiento y participación'
        ]

        for i, mat in enumerate(matriculas[:14]):
            calif, created = Calificacion.objects.get_or_create(
                matricula=mat,
                defaults={'nota': Decimal(str(notas[i])), 'observacion': observaciones[i]}
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'  ✓ {mat.estudiante.nombre_completo}: {calif.nota}'))

        # RESUMEN FINAL
        self.stdout.write('\n' + '='*70)
        self.stdout.write(self.style.SUCCESS('\n✅ CARGA DE DATOS COMPLETADA EXITOSAMENTE!\n'))
        self.stdout.write(f'  📊 Estudiantes: {Estudiante.objects.count()}')
        self.stdout.write(f'  👨‍🏫 Profesores: {Profesor.objects.count()}')
        self.stdout.write(f'  🏛️  Facultades: {Facultad.objects.count()}')
        self.stdout.write(f'  🎓 Carreras: {Carrera.objects.count()}')
        self.stdout.write(f'  📚 Cursos: {Curso.objects.count()}')
        self.stdout.write(f'  🔗 Prerrequisitos: {Prerrequisito.objects.count()}')
        self.stdout.write(f'  📝 Secciones: {Seccion.objects.count()}')
        self.stdout.write(f'  ✍️  Matrículas: {Matricula.objects.count()}')
        self.stdout.write(f'  💰 Pagos: {Pago.objects.count()}')
        self.stdout.write(f'  📊 Calificaciones: {Calificacion.objects.count()}')
        self.stdout.write('\n' + '='*70 + '\n')
