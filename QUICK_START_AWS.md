# 🚀 Inicio Rápido en AWS - 5 Minutos

Ya estás conectado al servidor AWS. Sigue estos pasos:

## Paso 1: Instalar Docker (Solo la primera vez)

```bash
curl -fsSL https://get.docker.com -o get-docker.sh && \
sudo sh get-docker.sh && \
sudo usermod -aG docker $USER && \
newgrp docker && \
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose && \
sudo chmod +x /usr/local/bin/docker-compose && \
docker --version && \
docker-compose --version
```

## Paso 2: Subir el Proyecto

**En tu máquina local**, crea y sube el archivo:

```bash
# En tu Mac (terminal local)
cd /Users/moralespanitz/me/lab/cognitive-computing
tar -czf lab05.tar.gz lab05/
scp -i "tu-clave.pem" lab05.tar.gz ubuntu@TU-IP-AWS:~
```

**En el servidor AWS**, descomprime:

```bash
tar -xzf lab05.tar.gz
cd lab05
```

## Paso 3: Iniciar la Aplicación

```bash
chmod +x start.sh entrypoint.sh
docker-compose build
docker-compose up -d
docker-compose logs -f
```

## Paso 4: Obtener tu IP y Acceder

```bash
curl ifconfig.me
```

Luego abre en tu navegador:
```
http://TU-IP:8000
```

## ¡Listo! 🎉

- Dashboard: http://TU-IP:8000
- Admin: http://TU-IP:8000/admin (admin / admin123)

---

## Comandos Útiles

```bash
# Ver logs
docker-compose logs -f

# Detener
docker-compose down

# Reiniciar
docker-compose restart

# Ver estado
docker-compose ps

# Ver IP
curl ifconfig.me
```

## Evidencias para Capturar

1. Dashboard: `http://TU-IP:8000`
2. Estudiantes: `http://TU-IP:8000/estudiantes/`
3. Profesores: `http://TU-IP:8000/profesores/`
4. Matrículas: `http://TU-IP:8000/matriculas/`
5. Admin: `http://TU-IP:8000/admin/`

```bash
# Terminal
cat /etc/os-release
curl ifconfig.me
docker-compose ps
```
