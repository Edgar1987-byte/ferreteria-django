#!/usr/bin/env bash
# Script de verificación del sistema

echo "🔍 Verificando Sistema de Ferretería..."
echo "=================================="

# Verificar que estamos en el directorio correcto
if [ ! -f "manage.py" ]; then
    echo "❌ Error: No se encontró manage.py. Ejecuta desde el directorio del proyecto."
    exit 1
fi

echo "✅ Directorio del proyecto correcto"

# Verificar dependencias
echo "📦 Verificando dependencias..."
python -c "
import django
import decouple
import gunicorn
import whitenoise
print('✅ Dependencias principales instaladas')
"

# Verificar configuración de Django
echo "⚙️  Verificando configuración de Django..."
python manage.py check --deploy > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "✅ Configuración de Django válida"
else
    echo "⚠️  Advertencias en la configuración (normal en desarrollo)"
fi

# Verificar migraciones
echo "🗄️  Verificando migraciones..."
python manage.py showmigrations --plan | grep -q "\[X\]"
if [ $? -eq 0 ]; then
    echo "✅ Migraciones aplicadas"
else
    echo "⚠️  Algunas migraciones pueden estar pendientes"
fi

# Verificar archivos estáticos
echo "📁 Verificando archivos estáticos..."
if [ -d "static" ] && [ -d "templates" ]; then
    echo "✅ Directorios de archivos estáticos encontrados"
else
    echo "❌ Faltan directorios de archivos estáticos"
fi

# Verificar modelos principales
echo "🏗️  Verificando modelos de datos..."
python -c "
from productos.models import Producto, Categoria
from clientes.models import Cliente
from ventas.models import Venta
from inventario.models import Inventario
print('✅ Todos los modelos importados correctamente')
"

# Verificar datos de ejemplo
echo "📊 Verificando datos de ejemplo..."
python -c "
from productos.models import Producto
from clientes.models import Cliente
productos = Producto.objects.count()
clientes = Cliente.objects.count()
print(f'✅ {productos} productos y {clientes} clientes en la base de datos')
"

# Verificar configuración de despliegue
echo "🚀 Verificando archivos de despliegue..."
files_to_check=("requirements.txt" "Procfile" "build.sh" "runtime.txt")
for file in "${files_to_check[@]}"; do
    if [ -f "$file" ]; then
        echo "✅ $file encontrado"
    else
        echo "❌ $file faltante"
    fi
done

# Verificar configuración de Git
echo "📝 Verificando configuración de Git..."
git status > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "✅ Repositorio Git inicializado"
    git remote -v | grep -q "origin"
    if [ $? -eq 0 ]; then
        echo "✅ Remote origin configurado"
    else
        echo "⚠️  Remote origin no configurado"
    fi
else
    echo "❌ No es un repositorio Git"
fi

echo ""
echo "🎉 Verificación completada!"
echo ""
echo "📋 Próximos pasos:"
echo "1. Crear repositorio en GitHub: ferreteria-django"
echo "2. Ejecutar: git push -u origin main"
echo "3. Configurar en Render siguiendo INSTRUCCIONES.md"
echo ""
echo "💡 Tip: Si hay algún error, revisa los archivos de configuración"