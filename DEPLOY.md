# Guía de Despliegue - Sistema de Ferretería

## 📋 Requisitos Previos

- Cuenta en GitHub
- Cuenta en Render.com
- Git instalado localmente

## 🚀 Despliegue en Render

### Paso 1: Crear el Repositorio en GitHub

1. Ve a GitHub.com y crea un nuevo repositorio llamado `sistema-ferreteria`
2. No inicialices con README (ya tenemos uno)
3. Copia la URL del repositorio

### Paso 2: Subir el Código

```bash
# Ya ejecutado en el sistema:
git remote add origin https://github.com/Edgar1987-byte/sistema-ferreteria.git
git push -u origin main
```

### Paso 3: Configurar Render

1. Ve a [Render.com](https://render.com) y haz login
2. Click en "New +" → "Web Service"
3. Conecta tu repositorio de GitHub `sistema-ferreteria`
4. Configura el servicio:

#### Configuración Básica:
- **Name**: `sistema-ferreteria`
- **Environment**: `Python 3`
- **Region**: `Ohio (US East)` (más económico)
- **Branch**: `main`

#### Comandos de Build y Start:
- **Build Command**: `./build.sh`
- **Start Command**: `gunicorn ferreteria.wsgi:application`

#### Variables de Entorno:
Agregar las siguientes variables en la sección "Environment Variables":

```
SECRET_KEY=tu-secret-key-super-segura-aqui
DEBUG=False
ALLOWED_HOSTS=.render.com
DATABASE_URL=(se configurará automáticamente)
```

### Paso 4: Base de Datos PostgreSQL

1. En el dashboard de Render, click "New +" → "PostgreSQL"
2. Configura:
   - **Name**: `ferreteria-db`
   - **Database**: `ferreteria`
   - **User**: `ferreteria_user`
   - **Region**: Mismo que el web service

3. Una vez creada, copia la "External Database URL"
4. Ve a tu web service y agrega/actualiza la variable:
   ```
   DATABASE_URL=postgresql://usuario:password@host:puerto/database
   ```

### Paso 5: Configuración Final

1. En tu web service, ve a "Settings" → "Environment Variables"
2. Asegúrate de tener todas las variables:
   ```
   SECRET_KEY=tu-secret-key-aqui
   DEBUG=False
   ALLOWED_HOSTS=tu-app.onrender.com
   DATABASE_URL=postgresql://...
   ```

3. Redeploy el servicio desde "Manual Deploy"

## 🔧 Post-Despliegue

### Crear Superusuario

1. Ve a tu web service en Render
2. Click en "Shell" en el menú lateral
3. Ejecuta:
   ```bash
   python manage.py createsuperuser
   ```

### Poblar Datos de Ejemplo

1. En el shell de Render:
   ```bash
   python poblar_datos.py
   ```

## 📱 URLs del Sistema

- **Aplicación**: `https://tu-app.onrender.com`
- **Admin**: `https://tu-app.onrender.com/admin`
- **Productos**: `https://tu-app.onrender.com/productos`

## 🛠️ Comandos Útiles

### Logs en Vivo
```bash
# En el dashboard de Render, ve a "Logs" para ver errores
```

### Ejecutar Migraciones
```bash
# En el shell de Render:
python manage.py migrate
```

### Recolectar Archivos Estáticos
```bash
# En el shell de Render:
python manage.py collectstatic --no-input
```

## 🔒 Seguridad en Producción

- ✅ `DEBUG=False`
- ✅ `SECRET_KEY` segura
- ✅ HTTPS habilitado (automático en Render)
- ✅ Variables de entorno protegidas
- ✅ Archivos estáticos optimizados con WhiteNoise

## 💰 Costos Estimados

- **Web Service**: $7/mes (plan básico)
- **PostgreSQL**: $7/mes (plan básico)
- **Total**: ~$14 USD/mes

## 📞 Soporte

Si tienes problemas:
1. Revisa los logs en Render
2. Verifica las variables de entorno
3. Asegúrate de que la base de datos esté conectada

¡Tu sistema de ferretería estará listo para usar en producción! 🎉