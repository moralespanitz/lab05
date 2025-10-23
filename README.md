# Sistema de Gestión de Profesores - Django

Sistema CRUD completo para la gestión de profesores universitarios desarrollado con Django, PostgreSQL y Docker.

## Características

- **CRUD Completo**: Crear, Leer, Actualizar y Eliminar profesores
- **Base de datos**: PostgreSQL 15
- **Framework**: Django 5.0
- **Containerización**: Docker y Docker Compose
- **Interfaz moderna**: Templates HTML con CSS responsive

## Requisitos Previos

- Docker instalado (versión 20.10 o superior)
- Docker Compose instalado (versión 2.0 o superior)
- Puerto 8000 y 5432 disponibles

## Estructura del Proyecto

```
lab05/
├── universidad/              # Configuración del proyecto Django
│   ├── settings.py          # Configuración principal
│   ├── urls.py              # URLs principales
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
├── profesores/              # App de profesores
│   ├── models.py            # Modelo Profesor
│   ├── views.py             # Vistas CRUD
│   ├── forms.py             # Formularios
│   ├── urls.py              # URLs de la app
│   └── admin.py             # Configuración del admin
├── templates/               # Plantillas HTML
│   ├── base.html            # Plantilla base
│   └── profesores/          # Templates de profesores
│       ├── listar.html      # Listado
│       ├── crear.html       # Formulario crear
│       ├── editar.html      # Formulario editar
│       └── confirmar_eliminar.html
├── Dockerfile               # Configuración Docker
├── docker-compose.yml       # Orquestación de servicios
├── entrypoint.sh           # Script de inicialización
├── requirements.txt        # Dependencias Python
├── init.sql                # Script inicial de BD
└── manage.py               # CLI de Django
```

## Instalación y Ejecución

### 1. Clonar o descargar el proyecto

```bash
cd lab05
```

### 2. Construir y ejecutar con Docker Compose

```bash
# Construir las imágenes
docker-compose build

# Iniciar los servicios
docker-compose up -d

# Ver los logs
docker-compose logs -f
```

### 3. Acceder a la aplicación

La aplicación estará disponible en:
- **Frontend**: http://localhost:8000
- **Admin Django**: http://localhost:8000/admin
  - Usuario: `admin`
  - Contraseña: `admin123`

### 4. Cargar datos iniciales (opcional)

```bash
# Entrar al contenedor web
docker exec -it django-profesor-web bash

# Ejecutar el script de carga de datos
python manage.py shell < load_initial_data.py

# O usar el comando personalizado si existe
python manage.py loaddata initial_data.json
```

## Comandos Útiles

### Docker Compose

```bash
# Iniciar servicios
docker-compose up -d

# Detener servicios
docker-compose down

# Ver logs
docker-compose logs -f web
docker-compose logs -f db

# Reconstruir servicios
docker-compose up -d --build

# Ver estado de servicios
docker-compose ps

# Eliminar todo (incluidos volúmenes)
docker-compose down -v
```

### Django (dentro del contenedor)

```bash
# Entrar al contenedor
docker exec -it django-profesor-web bash

# Ejecutar migraciones
python manage.py makemigrations
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Recopilar archivos estáticos
python manage.py collectstatic

# Abrir shell de Django
python manage.py shell

# Ver todas las migraciones
python manage.py showmigrations
```

### PostgreSQL

```bash
# Conectar a la base de datos
docker exec -it django-profesor-db psql -U postgres -d universidad

# Comandos SQL útiles
\dt                    # Listar tablas
\d profesores_profesor # Describir tabla
SELECT * FROM profesores_profesor;  # Ver registros
```

## Modelo de Datos

### Profesor

| Campo          | Tipo         | Descripción                |
|----------------|--------------|----------------------------|
| id             | Integer      | ID único (auto-increment)  |
| nombre         | CharField    | Nombre del profesor        |
| apellido       | CharField    | Apellido del profesor      |
| email          | EmailField   | Email (único)              |
| especialidad   | CharField    | Especialidad/Materia       |
| fecha_registro | DateTime     | Fecha de creación          |

## Funcionalidades

### 1. Listar Profesores
- Muestra todos los profesores en una tabla
- Paginación automática (10 por página)
- Opciones para editar y eliminar

### 2. Crear Profesor
- Formulario validado
- Campos requeridos: nombre, apellido, email, especialidad
- Email único (no permite duplicados)

### 3. Editar Profesor
- Formulario precargado con datos actuales
- Validación de campos

### 4. Eliminar Profesor
- Confirmación antes de eliminar
- Eliminación permanente de la base de datos

## Configuración

### Variables de Entorno (.env)

```env
SECRET_KEY=tu-clave-secreta-aqui
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_ENGINE=django.db.backends.postgresql
DB_NAME=universidad
DB_USER=postgres
DB_PASSWORD=postgres123
DB_HOST=db
DB_PORT=5432
```

## Solución de Problemas

### El contenedor web no inicia

```bash
# Ver logs detallados
docker-compose logs web

# Reconstruir desde cero
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d
```

### Error de conexión a la base de datos

```bash
# Verificar que PostgreSQL esté corriendo
docker-compose ps

# Verificar logs de la base de datos
docker-compose logs db

# Reiniciar solo el servicio de BD
docker-compose restart db
```

### Error "port already in use"

```bash
# Cambiar el puerto en docker-compose.yml
ports:
  - "8080:8000"  # Usar 8080 en lugar de 8000
```

## Extensiones Futuras

- [ ] Autenticación de usuarios
- [ ] Búsqueda y filtros avanzados
- [ ] Exportación a PDF/Excel
- [ ] API REST con Django REST Framework
- [ ] Tests unitarios y de integración
- [ ] Deploy en AWS/Azure/GCP

## Tecnologías Utilizadas

- **Backend**: Django 5.0
- **Base de Datos**: PostgreSQL 15
- **Containerización**: Docker, Docker Compose
- **Python**: 3.11
- **Frontend**: HTML5, CSS3

## Autor

Proyecto desarrollado para el curso de Computación Cognitiva - Lab 05

## Licencia

Este proyecto es de código abierto y está disponible para fines educativos.
