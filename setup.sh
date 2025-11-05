#!/usr/bin/env bash
# Script de configuración local para probar antes del despliegue

set -e  # Exit on any error

echo "🚀 Configurando Sistema de Ferretería para despliegue..."

# Install dependencies
echo "📦 Instalando dependencias..."
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creando archivo .env..."
    cp .env.example .env
    echo "⚠️  IMPORTANTE: Edita el archivo .env con tus configuraciones"
fi

# Run migrations
echo "🗄️  Ejecutando migraciones..."
python manage.py makemigrations
python manage.py migrate

# Collect static files
echo "📁 Recolectando archivos estáticos..."
python manage.py collectstatic --no-input

# Create superuser if it doesn't exist
echo "👤 Verificando superusuario..."
python manage.py shell -c "
from django.contrib.auth.models import User
if not User.objects.filter(is_superuser=True).exists():
    print('Creando superusuario...')
    User.objects.create_superuser('admin', 'admin@ferreteria.com', 'admin123')
    print('Superusuario creado: admin / admin123')
else:
    print('Ya existe un superusuario')
"

# Load sample data
echo "🏪 Cargando datos de ejemplo..."
python poblar_datos.py

echo ""
echo "✅ ¡Sistema configurado exitosamente!"
echo ""
echo "🌐 Para iniciar el servidor de desarrollo:"
echo "   python manage.py runserver"
echo ""
echo "🔧 Panel de administración:"
echo "   http://localhost:8000/admin"
echo "   Usuario: admin"
echo "   Contraseña: admin123"
echo ""
echo "📋 Para desplegar en Render:"
echo "   1. Sube el código a GitHub"
echo "   2. Sigue la guía en DEPLOY.md"
echo ""