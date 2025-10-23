#!/bin/bash

echo "======================================"
echo "Sistema de Gestión de Profesores"
echo "Django + PostgreSQL + Docker"
echo "======================================"
echo ""

# Verificar si Docker está instalado
if ! command -v docker &> /dev/null; then
    echo "❌ Error: Docker no está instalado"
    echo "Por favor instale Docker desde: https://docs.docker.com/get-docker/"
    exit 1
fi

# Verificar si Docker Compose está instalado
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Error: Docker Compose no está instalado"
    echo "Por favor instale Docker Compose desde: https://docs.docker.com/compose/install/"
    exit 1
fi

echo "✓ Docker y Docker Compose están instalados"
echo ""

# Detener contenedores existentes si los hay
echo "🔄 Deteniendo contenedores previos (si existen)..."
docker-compose down 2>/dev/null

echo ""
echo "🏗️  Construyendo imágenes Docker..."
docker-compose build

echo ""
echo "🚀 Iniciando servicios..."
docker-compose up -d

echo ""
echo "⏳ Esperando a que los servicios estén listos..."
sleep 10

echo ""
echo "✅ Servicios iniciados correctamente!"
echo ""
echo "======================================"
echo "Información de Acceso:"
echo "======================================"
echo ""
echo "📱 Aplicación Web:"
echo "   http://localhost:8000"
echo ""
echo "🔐 Panel de Administración Django:"
echo "   http://localhost:8000/admin"
echo "   Usuario: admin"
echo "   Contraseña: admin123"
echo ""
echo "🗄️  Base de Datos PostgreSQL:"
echo "   Host: localhost"
echo "   Puerto: 5432"
echo "   Base de datos: universidad"
echo "   Usuario: postgres"
echo "   Contraseña: postgres123"
echo ""
echo "======================================"
echo "Comandos Útiles:"
echo "======================================"
echo ""
echo "Ver logs:"
echo "  docker-compose logs -f"
echo ""
echo "Cargar datos iniciales:"
echo "  docker exec -it django-profesor-web python manage.py load_initial_data"
echo ""
echo "Detener servicios:"
echo "  docker-compose down"
echo ""
echo "Reiniciar servicios:"
echo "  docker-compose restart"
echo ""
echo "Ver estado:"
echo "  docker-compose ps"
echo ""
echo "======================================"
echo ""
echo "🎉 ¡Todo listo! Abra su navegador en http://localhost:8000"
echo ""
