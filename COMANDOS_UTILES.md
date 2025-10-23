# Comandos Útiles - Sistema de Gestión de Profesores

## Inicio Rápido

### Opción 1: Script Automático
```bash
# Dar permisos de ejecución
chmod +x start.sh

# Ejecutar
./start.sh
```

### Opción 2: Manual
```bash
# Construir imágenes
docker-compose build

# Iniciar servicios
docker-compose up -d

# Ver logs
docker-compose logs -f
```

## Docker Compose

### Iniciar y Detener
```bash
# Iniciar todos los servicios en background
docker-compose up -d

# Iniciar con logs visibles
docker-compose up

# Detener servicios
docker-compose down

# Detener y eliminar volúmenes (CUIDADO: elimina datos)
docker-compose down -v

# Reiniciar servicios
docker-compose restart

# Reiniciar un servicio específico
docker-compose restart web
docker-compose restart db
```

### Construcción y Reconstrucción
```bash
# Construir imágenes
docker-compose build

# Reconstruir sin caché
docker-compose build --no-cache

# Reconstruir y reiniciar
docker-compose up -d --build
```

### Monitoreo
```bash
# Ver estado de servicios
docker-compose ps

# Ver logs de todos los servicios
docker-compose logs -f

# Ver logs de un servicio específico
docker-compose logs -f web
docker-compose logs -f db

# Ver últimas 100 líneas de logs
docker-compose logs --tail=100 web
```

## Django (Dentro del Contenedor)

### Acceder al Contenedor
```bash
# Entrar al contenedor web
docker exec -it django-profesor-web bash

# Ejecutar comando sin entrar
docker exec django-profesor-web python manage.py migrate
```

### Migraciones
```bash
# Crear nuevas migraciones
docker exec django-profesor-web python manage.py makemigrations

# Aplicar migraciones
docker exec django-profesor-web python manage.py migrate

# Ver estado de migraciones
docker exec django-profesor-web python manage.py showmigrations

# Ver SQL de una migración
docker exec django-profesor-web python manage.py sqlmigrate profesores 0001
```

### Superusuario
```bash
# Crear superusuario interactivamente
docker exec -it django-profesor-web python manage.py createsuperuser

# El script entrypoint.sh ya crea uno automáticamente:
# Usuario: admin
# Contraseña: admin123
```

### Shell de Django
```bash
# Abrir shell de Django
docker exec -it django-profesor-web python manage.py shell

# Ejemplo de comandos en el shell:
# from profesores.models import Profesor
# Profesor.objects.all()
# Profesor.objects.create(nombre='Test', apellido='User', email='test@test.com', especialidad='Testing')
```

### Datos Iniciales
```bash
# Cargar datos iniciales de profesores
docker exec django-profesor-web python manage.py load_initial_data

# Limpiar todos los profesores
docker exec django-profesor-web python manage.py shell -c "from profesores.models import Profesor; Profesor.objects.all().delete()"
```

### Archivos Estáticos
```bash
# Recopilar archivos estáticos
docker exec django-profesor-web python manage.py collectstatic --noinput

# Limpiar archivos estáticos
docker exec django-profesor-web rm -rf staticfiles/*
```

## PostgreSQL

### Conexión a la Base de Datos
```bash
# Conectar a PostgreSQL
docker exec -it django-profesor-db psql -U postgres -d universidad

# Conectar desde fuera del contenedor (si tienes psql instalado)
psql -h localhost -p 5432 -U postgres -d universidad
```

### Comandos SQL Útiles
```sql
-- Listar todas las tablas
\dt

-- Describir tabla de profesores
\d profesores_profesor

-- Ver todos los profesores
SELECT * FROM profesores_profesor;

-- Contar profesores
SELECT COUNT(*) FROM profesores_profesor;

-- Buscar por especialidad
SELECT * FROM profesores_profesor WHERE especialidad = 'Matemáticas';

-- Eliminar todos los profesores (CUIDADO)
DELETE FROM profesores_profesor;

-- Salir de psql
\q
```

### Backup y Restore
```bash
# Crear backup
docker exec django-profesor-db pg_dump -U postgres universidad > backup.sql

# Restaurar backup
cat backup.sql | docker exec -i django-profesor-db psql -U postgres universidad

# Backup completo con docker-compose
docker-compose exec db pg_dump -U postgres universidad > backup_$(date +%Y%m%d_%H%M%S).sql
```

## Debugging

### Ver Procesos
```bash
# Ver procesos en el contenedor web
docker exec django-profesor-web ps aux

# Ver procesos en el contenedor db
docker exec django-profesor-db ps aux
```

### Recursos del Sistema
```bash
# Ver uso de recursos
docker stats

# Ver uso de espacio
docker system df

# Limpiar recursos no utilizados
docker system prune
```

### Inspeccionar Contenedores
```bash
# Inspeccionar contenedor web
docker inspect django-profesor-web

# Ver IP del contenedor
docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' django-profesor-web

# Ver variables de entorno
docker exec django-profesor-web env
```

## Solución de Problemas

### Reinicio Completo
```bash
# 1. Detener todo
docker-compose down -v

# 2. Limpiar imágenes
docker-compose rm -f

# 3. Reconstruir desde cero
docker-compose build --no-cache

# 4. Iniciar
docker-compose up -d

# 5. Ver logs
docker-compose logs -f
```

### Puerto Ocupado
```bash
# Ver qué proceso usa el puerto 8000
lsof -i :8000

# Matar proceso en el puerto 8000 (macOS/Linux)
kill -9 $(lsof -ti:8000)

# O cambiar el puerto en docker-compose.yml:
# ports:
#   - "8080:8000"
```

### Base de Datos No Conecta
```bash
# Verificar que PostgreSQL esté corriendo
docker-compose ps db

# Ver logs de la base de datos
docker-compose logs db

# Reiniciar solo la base de datos
docker-compose restart db

# Verificar conectividad desde el contenedor web
docker exec django-profesor-web pg_isready -h db -U postgres
```

### Limpiar Todo (Reset Completo)
```bash
# ADVERTENCIA: Esto eliminará TODOS los datos
docker-compose down -v
docker system prune -a --volumes -f
docker-compose build --no-cache
docker-compose up -d
```

## Desarrollo

### Hot Reload
```bash
# El código ya está montado como volumen, los cambios se reflejan automáticamente
# Solo reinicia el servidor si es necesario:
docker-compose restart web
```

### Instalar Nueva Dependencia
```bash
# 1. Agregar a requirements.txt
echo "nueva-libreria==1.0.0" >> requirements.txt

# 2. Reconstruir imagen
docker-compose build web

# 3. Reiniciar
docker-compose up -d web
```

### Ejecutar Tests
```bash
# Ejecutar todos los tests
docker exec django-profesor-web python manage.py test

# Ejecutar tests de una app
docker exec django-profesor-web python manage.py test profesores

# Ejecutar con más detalle
docker exec django-profesor-web python manage.py test --verbosity=2
```

## Producción

### Crear Imagen para Producción
```bash
# Build de producción
docker build -t profesor-app:prod -f Dockerfile.prod .

# Ejecutar en producción con Gunicorn
docker run -d -p 8000:8000 profesor-app:prod
```

### Variables de Entorno de Producción
```bash
# Modificar .env para producción:
# DEBUG=False
# ALLOWED_HOSTS=tu-dominio.com
# SECRET_KEY=genera-una-clave-secreta-nueva
```

## Información Útil

### Accesos
- **Web App**: http://localhost:8000
- **Admin**: http://localhost:8000/admin (admin / admin123)
- **PostgreSQL**: localhost:5432 (postgres / postgres123)

### Estructura de Archivos
```
lab05/
├── universidad/         # Proyecto Django
├── profesores/         # App de profesores
├── templates/          # Plantillas HTML
├── docker-compose.yml  # Configuración Docker
├── Dockerfile          # Imagen Docker
├── entrypoint.sh       # Script de inicio
└── requirements.txt    # Dependencias
```
