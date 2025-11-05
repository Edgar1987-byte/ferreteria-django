# Sistema de Ferretería

Un sistema completo de gestión para ferretería desarrollado con Django.

## Funcionalidades

### Gestión de Productos
- Catálogo completo de productos
- Organización por categorías
- Información de proveedores
- Control de precios de compra y venta
- Estado activo/inactivo de productos

### Gestión de Clientes
- Registro de clientes particulares y empresas
- Control de límites de crédito
- Información de contacto completa
- RFC para facturación

### Control de Inventario
- Stock actual de productos
- Ubicación en almacén
- Alertas de stock mínimo
- Historial de movimientos (entradas, salidas, ajustes)

### Sistema de Ventas
- Registro de ventas con múltiples productos
- Diferentes métodos de pago
- Cálculo automático de totales
- Estados de venta (pendiente, completada, cancelada)

## Estructura del Proyecto

```
ferreteria/
├── ferreteria/          # Configuración principal del proyecto
├── productos/           # App de gestión de productos
├── clientes/           # App de gestión de clientes
├── inventario/         # App de control de inventario
├── ventas/             # App de sistema de ventas
├── templates/          # Plantillas HTML
└── manage.py          # Comando de Django
```

## Instalación

1. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

2. Aplicar migraciones:
   ```bash
   python manage.py migrate
   ```

3. Crear superusuario:
   ```bash
   python manage.py createsuperuser
   ```

4. Ejecutar servidor:
   ```bash
   python manage.py runserver
   ```

## Uso

1. **Acceso al sistema**: Navegar a `http://localhost:8000`
2. **Administración**: Acceder a `http://localhost:8000/admin` con las credenciales del superusuario
3. **Panel principal**: Dashboard con estadísticas y accesos rápidos

### Flujo de trabajo recomendado:

1. **Configuración inicial**:
   - Crear categorías de productos
   - Registrar proveedores
   - Agregar productos al catálogo

2. **Control de inventario**:
   - Establecer stock inicial de productos
   - Configurar ubicaciones en almacén
   - Monitorear alertas de stock mínimo

3. **Gestión de clientes**:
   - Registrar clientes frecuentes
   - Configurar límites de crédito si es necesario

4. **Operación diaria**:
   - Registrar ventas
   - Actualizar inventario
   - Generar reportes

## Modelos de Datos

### Productos
- **Categoria**: Clasificación de productos
- **Proveedor**: Información de proveedores
- **Producto**: Catálogo principal con códigos, precios y configuración

### Inventario
- **Inventario**: Stock actual y ubicación de productos
- **MovimientoInventario**: Historial de cambios en inventario

### Clientes
- **Cliente**: Base de datos de clientes con información completa

### Ventas
- **Venta**: Cabecera de venta con totales y método de pago
- **DetalleVenta**: Líneas de productos vendidos

## Características del Sistema

- **Interfaz moderna**: Diseño responsivo con Bootstrap 5
- **Panel de administración**: Interfaz completa de Django Admin personalizada
- **Alertas automáticas**: Notificaciones de stock bajo
- **Cálculos automáticos**: Totales de venta y subtotales
- **Multiusuario**: Sistema de permisos de Django
- **Auditoría**: Timestamps en todas las operaciones

## Próximas Mejoras

- [ ] Reportes de ventas por período
- [ ] Sistema de códigos de barras
- [ ] Integración con facturación electrónica
- [ ] App móvil para inventario
- [ ] Dashboard con gráficas
- [ ] Exportación a Excel/PDF
- [ ] Sistema de alertas por email
- [ ] API REST para integraciones

## Tecnologías Utilizadas

- **Backend**: Django 5.1.2
- **Frontend**: Bootstrap 5, Font Awesome
- **Base de datos**: SQLite (desarrollo), PostgreSQL (producción recomendada)
- **Idioma**: Español (México)

## 🚀 Despliegue en Producción

### Despliegue Rápido en Render

1. **Clonar el repositorio**:
   ```bash
   git clone https://github.com/Edgar1987-byte/ferreteria-django.git
   cd ferreteria-django
   ```

2. **Configurar localmente** (opcional):
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

3. **Seguir la guía**: Ver `INSTRUCCIONES.md` para despliegue paso a paso

### Variables de Entorno Requeridas (Producción)

```env
SECRET_KEY=tu-secret-key-segura
DEBUG=False
ALLOWED_HOSTS=.render.com,tu-dominio.com
DATABASE_URL=postgresql://user:pass@host:port/db
```

### URLs del Sistema Desplegado

- **Aplicación**: `https://ferreteria-django.onrender.com`
- **Admin Panel**: `https://ferreteria-django.onrender.com/admin`
- **API Productos**: `https://ferreteria-django.onrender.com/productos`

## 📊 Datos de Demostración

El sistema incluye un script para cargar datos de ejemplo:

```bash
python poblar_datos.py
```

**Datos incluidos**:
- 7 categorías de productos
- 5 proveedores configurados
- 10 productos de muestra
- 5 clientes (particulares y empresas)
- Inventario con stock configurado

## 🔧 Comandos Útiles

```bash
# Instalación completa
./setup.sh

# Servidor de desarrollo
python manage.py runserver

# Migraciones
python manage.py makemigrations
python manage.py migrate

# Cargar datos de ejemplo
python poblar_datos.py

# Crear superusuario
python manage.py createsuperuser

# Recolectar archivos estáticos
python manage.py collectstatic
```

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver `LICENSE` para más detalles.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/NuevaFuncionalidad`)
3. Commit tus cambios (`git commit -m 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/NuevaFuncionalidad`)
5. Abre un Pull Request

## 📞 Soporte

- **GitHub Issues**: Para reportar bugs o solicitar funcionalidades
- **Documentación**: Ver archivos `INSTRUCCIONES.md` y `DEPLOY.md`
- **Email**: Para consultas directas

---

⭐ **¡No olvides dar una estrella al repositorio si te fue útil!** ⭐
# ferreteriaed
