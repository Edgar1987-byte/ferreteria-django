# Guía de Contribución

¡Gracias por tu interés en contribuir al Sistema de Ferretería! 🎉

## 🚀 Cómo Contribuir

### Reportar Bugs

1. Busca en los [Issues existentes](https://github.com/Edgar1987-byte/ferreteria-django/issues)
2. Si no existe, crea un nuevo issue con:
   - Descripción clara del problema
   - Pasos para reproducir
   - Comportamiento esperado vs actual
   - Screenshots si aplica
   - Información del entorno (OS, Python, Django version)

### Solicitar Funcionalidades

1. Abre un nuevo issue con la etiqueta "enhancement"
2. Describe la funcionalidad propuesta
3. Explica por qué sería útil
4. Proporciona ejemplos de uso si es posible

### Enviar Código

1. **Fork** el repositorio
2. **Clona** tu fork localmente:
   ```bash
   git clone https://github.com/TU-USUARIO/ferreteria-django.git
   cd ferreteria-django
   ```
3. **Crea una rama** para tu funcionalidad:
   ```bash
   git checkout -b feature/mi-nueva-funcionalidad
   ```
4. **Configura el entorno** de desarrollo:
   ```bash
   ./setup.sh
   ```
5. **Haz tus cambios** siguiendo las convenciones del proyecto
6. **Prueba tus cambios**:
   ```bash
   ./verificar.sh
   python manage.py test
   ```
7. **Commit** con mensaje descriptivo:
   ```bash
   git commit -m "Add: nueva funcionalidad para calcular descuentos"
   ```
8. **Push** a tu rama:
   ```bash
   git push origin feature/mi-nueva-funcionalidad
   ```
9. **Abre un Pull Request** desde GitHub

## 📋 Convenciones de Código

### Python/Django
- Seguir PEP 8
- Usar nombres descriptivos en español para modelos y campos
- Documentar funciones complejas
- Agregar tests para nuevas funcionalidades

### HTML/CSS
- Usar Bootstrap 5 para consistencia
- Mantener responsive design
- Comentar secciones complejas
- Optimizar para accesibilidad

### JavaScript
- Usar ES6+ cuando sea posible
- Documentar funciones
- Manejar errores apropiadamente

## 🧪 Testing

```bash
# Ejecutar todos los tests
python manage.py test

# Test específico de una app
python manage.py test productos

# Coverage (instalar coverage primero)
coverage run --source='.' manage.py test
coverage report
```

## 📁 Estructura de Archivos

```
ferreteria/
├── productos/          # Gestión de productos
├── clientes/          # Gestión de clientes  
├── inventario/        # Control de inventario
├── ventas/            # Sistema de ventas
├── templates/         # Plantillas HTML
├── static/           # CSS, JS, imágenes
└── docs/             # Documentación
```

## 🎯 Áreas que Necesitan Ayuda

- [ ] **Tests unitarios**: Mejorar cobertura de tests
- [ ] **Documentación**: Agregar docstrings y comentarios
- [ ] **UI/UX**: Mejorar interfaz de usuario
- [ ] **Performance**: Optimizar consultas de base de datos
- [ ] **Funcionalidades**: Ver issues con etiqueta "help wanted"

## ✅ Checklist para Pull Requests

- [ ] El código sigue las convenciones del proyecto
- [ ] Los tests pasan (`./verificar.sh`)
- [ ] Se agregaron tests para nueva funcionalidad
- [ ] La documentación está actualizada
- [ ] El commit message es descriptivo
- [ ] No hay conflictos de merge

## 🎨 Funcionalidades Sugeridas

### Prioritarias
- [ ] Reportes de ventas con gráficas
- [ ] Exportación a Excel/PDF
- [ ] API REST para móvil
- [ ] Sistema de alertas por email
- [ ] Códigos de barras

### Futuras
- [ ] Facturación electrónica
- [ ] Integración con pagos
- [ ] App móvil nativa
- [ ] Dashboard analytics
- [ ] Multi-sucursal

## 📞 Contacto

- **GitHub Issues**: Para reportes y discusiones
- **Pull Requests**: Para contribuciones de código
- **Email**: Para consultas privadas

¡Esperamos tus contribuciones! 🚀