from django.core.management.base import BaseCommand
from profesores.models import Profesor


class Command(BaseCommand):
    help = 'Carga datos iniciales de profesores en la base de datos'

    def handle(self, *args, **kwargs):
        self.stdout.write('Cargando datos iniciales de profesores...')

        # Lista de profesores iniciales
        profesores_iniciales = [
            {
                'nombre': 'Juan',
                'apellido': 'Pérez García',
                'email': 'juan.perez@universidad.edu',
                'especialidad': 'Matemáticas Aplicadas'
            },
            {
                'nombre': 'María',
                'apellido': 'González López',
                'email': 'maria.gonzalez@universidad.edu',
                'especialidad': 'Física Cuántica'
            },
            {
                'nombre': 'Carlos',
                'apellido': 'Rodríguez Martínez',
                'email': 'carlos.rodriguez@universidad.edu',
                'especialidad': 'Programación Avanzada'
            },
            {
                'nombre': 'Ana',
                'apellido': 'Fernández Sánchez',
                'email': 'ana.fernandez@universidad.edu',
                'especialidad': 'Inteligencia Artificial'
            },
            {
                'nombre': 'Luis',
                'apellido': 'Torres Ramírez',
                'email': 'luis.torres@universidad.edu',
                'especialidad': 'Base de Datos'
            },
            {
                'nombre': 'Elena',
                'apellido': 'Díaz Morales',
                'email': 'elena.diaz@universidad.edu',
                'especialidad': 'Redes de Computadoras'
            },
            {
                'nombre': 'Pedro',
                'apellido': 'Jiménez Castro',
                'email': 'pedro.jimenez@universidad.edu',
                'especialidad': 'Seguridad Informática'
            },
            {
                'nombre': 'Laura',
                'apellido': 'Ruiz Herrera',
                'email': 'laura.ruiz@universidad.edu',
                'especialidad': 'Desarrollo Web'
            },
        ]

        created_count = 0
        existing_count = 0

        for profesor_data in profesores_iniciales:
            profesor, created = Profesor.objects.get_or_create(
                email=profesor_data['email'],
                defaults=profesor_data
            )

            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Creado: {profesor.nombre_completo}')
                )
            else:
                existing_count += 1
                self.stdout.write(
                    self.style.WARNING(f'- Ya existe: {profesor.nombre_completo}')
                )

        self.stdout.write('\n' + '='*50)
        self.stdout.write(
            self.style.SUCCESS(f'\n✓ Proceso completado!')
        )
        self.stdout.write(f'  • Profesores creados: {created_count}')
        self.stdout.write(f'  • Profesores existentes: {existing_count}')
        self.stdout.write(f'  • Total en BD: {Profesor.objects.count()}\n')
