# Guía de Despliegue en AWS - Sistema de Matrícula Universitaria

## 🚀 Instalación Rápida en AWS EC2 (Ubuntu 24)

Estás en el servidor AWS. Sigue estos pasos:

### Paso 1: Instalar Docker y Docker Compose

```bash
# Actualizar sistema
sudo apt update && sudo apt upgrade -y

# Instalar Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Agregar usuario al grupo docker
sudo usermod -aG docker $USER

# Aplicar cambios de grupo
newgrp docker

# Instalar Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Verificar instalación
docker --version
docker-compose --version
```

### Paso 2: Obtener el Proyecto

Tienes dos opciones:

#### Opción A: Subir desde tu máquina local
Desde tu máquina local (Mac/Windows/Linux):
```bash
# Ir al directorio del proyecto
cd /Users/moralespanitz/me/lab/cognitive-computing

# Crear archivo comprimido
tar -czf lab05.tar.gz lab05/

# Subir a AWS (reemplaza con tu IP y clave)
scp -i "tu-clave.pem" lab05.tar.gz ubuntu@TU-IP-AWS:~
```

Luego en el servidor AWS:
```bash
# Descomprimir
tar -xzf lab05.tar.gz
cd lab05
```

#### Opción B: Clonar desde Git (si lo subes a GitHub)
```bash
git clone TU-REPOSITORIO
cd lab05
```

### Paso 3: Verificar puertos abiertos en AWS

Asegúrate de tener estos puertos abiertos en tu Security Group:

- **Puerto 22 (SSH)**: Para conectarte
- **Puerto 8000 (Django)**: Para acceder a la aplicación

### Paso 4: Iniciar la Aplicación

```bash
# Dar permisos de ejecución
chmod +x start.sh entrypoint.sh

# Construir las imágenes
docker-compose build

# Iniciar servicios en background
docker-compose up -d

# Ver logs en tiempo real
docker-compose logs -f
```

### Paso 5: Verificar que todo funcione

```bash
# Ver contenedores corriendo
docker-compose ps

# Obtener tu IP pública
curl ifconfig.me

# Ver logs
docker-compose logs web
docker-compose logs db
```

### Paso 6: Acceder a la Aplicación

Abre tu navegador y ve a:

```
http://TU-IP-AWS:8000
```

Para el admin de Django:
```
http://TU-IP-AWS:8000/admin
Usuario: admin
Contraseña: admin123
```

## 📊 Datos Iniciales

El sistema carga automáticamente:
- ✅ 10 Estudiantes
- ✅ 10 Profesores
- ✅ 4 Facultades
- ✅ 7 Carreras
- ✅ 15 Cursos
- ✅ 15 Secciones
- ✅ 20 Matrículas
- ✅ 20 Pagos
- ✅ 14 Calificaciones

Los datos se cargan automáticamente al iniciar. NO necesitas ejecutar comandos adicionales.

## 🛠️ Comandos Útiles

### Ver logs
```bash
docker-compose logs -f web      # Solo aplicación
docker-compose logs -f db       # Solo base de datos
docker-compose logs -f          # Todos los servicios
```

### Detener/Iniciar
```bash
docker-compose down             # Detener
docker-compose up -d            # Iniciar
docker-compose restart          # Reiniciar
```

### Acceder al contenedor
```bash
docker exec -it django-profesor-web bash
```

### Ver base de datos
```bash
docker exec -it django-profesor-db psql -U postgres -d universidad

# Dentro de PostgreSQL:
\dt                             # Listar tablas
SELECT * FROM estudiante;       # Ver estudiantes
SELECT * FROM profesor;         # Ver profesores
SELECT * FROM matricula;        # Ver matrículas
\q                             # Salir
```

### Cargar datos nuevamente (si es necesario)
```bash
docker exec django-profesor-web python manage.py load_initial_data
```

## 🔧 Solución de Problemas

### El contenedor no inicia
```bash
# Ver logs detallados
docker-compose logs web

# Reconstruir desde cero
docker-compose down -v
docker-compose build --no-cache
docker-compose up -d
```

### No puedo acceder desde el navegador
```bash
# Verificar que los puertos estén abiertos
# En AWS Console: EC2 → Security Groups → Inbound Rules
# Debe tener: Puerto 8000, TCP, 0.0.0.0/0

# Verificar que el contenedor esté corriendo
docker-compose ps

# Ver qué puerto está usando
docker-compose ps | grep web
```

### Error de base de datos
```bash
# Verificar que PostgreSQL esté corriendo
docker-compose ps db

# Reiniciar solo la base de datos
docker-compose restart db

# Ver logs de la base de datos
docker-compose logs db
```

## 📸 Capturas para Evidencia

Toma estas capturas de pantalla:

1. **Dashboard principal**
   ```
   http://TU-IP-AWS:8000
   ```

2. **Lista de Estudiantes**
   ```
   http://TU-IP-AWS:8000/estudiantes/
   ```

3. **Lista de Profesores**
   ```
   http://TU-IP-AWS:8000/profesores/
   ```

4. **Lista de Matrículas**
   ```
   http://TU-IP-AWS:8000/matriculas/
   ```

5. **Admin de Django**
   ```
   http://TU-IP-AWS:8000/admin/
   ```

6. **Terminal mostrando:**
   ```bash
   # Versión del sistema
   cat /etc/os-release

   # IP pública
   curl ifconfig.me

   # Contenedores corriendo
   docker-compose ps

   # Ver datos en PostgreSQL
   docker exec -it django-profesor-db psql -U postgres -d universidad -c "SELECT COUNT(*) FROM estudiante;"
   ```

## 🌐 URLs del Sistema

| Descripción | URL |
|-------------|-----|
| Dashboard | http://TU-IP:8000 |
| Estudiantes | http://TU-IP:8000/estudiantes/ |
| Profesores | http://TU-IP:8000/profesores/ |
| Matrículas | http://TU-IP:8000/matriculas/ |
| Cursos | http://TU-IP:8000/cursos/ |
| Admin Django | http://TU-IP:8000/admin/ |

## 💡 Información Adicional

### Credenciales
- **Admin Django**: admin / admin123
- **PostgreSQL**: postgres / postgres123

### Estructura del Proyecto
```
lab05/
├── universidad/        # Configuración Django
├── profesores/        # App principal con todos los modelos
├── templates/         # Templates HTML
├── Dockerfile         # Imagen Docker
├── docker-compose.yml # Orquestación
├── entrypoint.sh     # Script de inicio
└── README.md         # Documentación completa
```

### Tecnologías
- Django 5.0
- PostgreSQL 15
- Docker & Docker Compose
- Python 3.11

## ✅ Checklist de Despliegue

- [ ] Docker instalado
- [ ] Docker Compose instalado
- [ ] Puerto 8000 abierto en AWS Security Group
- [ ] Proyecto descargado/clonado
- [ ] Scripts con permisos de ejecución
- [ ] Contenedores construidos
- [ ] Contenedores corriendo
- [ ] Aplicación accesible desde navegador
- [ ] Datos cargados correctamente
- [ ] Admin de Django funciona

## 🆘 Soporte

Si tienes problemas:

1. Revisa los logs: `docker-compose logs -f`
2. Verifica que los contenedores estén corriendo: `docker-compose ps`
3. Revisa la conexión a la base de datos: `docker-compose logs db`
4. Asegúrate de que el puerto 8000 esté abierto en AWS

---

**¡Listo! Tu sistema de matrícula universitaria está funcionando en AWS.** 🎉
