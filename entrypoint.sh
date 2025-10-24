#!/bin/bash

# Exit on error
set -e

echo "================================================="
echo "  Sistema de Matrícula Universitaria - Django  "
echo "================================================="
echo ""

echo "⏳ Waiting for PostgreSQL to be ready..."
while ! pg_isready -h db -U postgres > /dev/null 2>&1; do
    sleep 1
done

echo "✅ PostgreSQL is ready!"
echo ""

echo "🔄 Running migrations..."
python manage.py makemigrations --noinput
python manage.py migrate --noinput
echo ""

echo "📦 Collecting static files..."
python manage.py collectstatic --noinput
echo ""

echo "👤 Creating superuser if not exists..."
python manage.py shell << END
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@universidad.edu', 'admin123')
    print('✅ Superuser created: admin / admin123')
else:
    print('ℹ️  Superuser already exists')
END
echo ""

echo "📊 Loading initial data..."
python manage.py load_initial_data
echo ""

echo "================================================="
echo "  🚀 Starting Django development server...      "
echo "================================================="
echo ""
echo "  Access the application at:"
echo "  📱 Dashboard: http://localhost:8000"
echo "  🔐 Admin: http://localhost:8000/admin"
echo "     Username: admin"
echo "     Password: admin123"
echo ""
echo "================================================="
echo ""

exec "$@"
