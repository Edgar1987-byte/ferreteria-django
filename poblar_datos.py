#!/usr/bin/env python
"""
Script para poblar la base de datos con datos de ejemplo para la ferretería
"""
import os
import sys
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ferreteria.settings')
django.setup()

from productos.models import Categoria, Proveedor, Producto
from clientes.models import Cliente
from inventario.models import Inventario
from django.contrib.auth.models import User

def crear_datos_ejemplo():
    print("Creando datos de ejemplo para la ferretería...")
    
    # Crear categorías
    categorias_data = [
        {"nombre": "Herramientas Manuales", "descripcion": "Martillos, destornilladores, llaves, etc."},
        {"nombre": "Herramientas Eléctricas", "descripcion": "Taladros, sierras, lijadoras, etc."},
        {"nombre": "Tornillería", "descripcion": "Tornillos, tuercas, arandelas, etc."},
        {"nombre": "Plomería", "descripcion": "Tubos, conexiones, llaves, etc."},
        {"nombre": "Electricidad", "descripcion": "Cables, contactos, interruptores, etc."},
        {"nombre": "Pinturas", "descripcion": "Pinturas, brochas, rodillos, etc."},
        {"nombre": "Ferretería General", "descripcion": "Clavos, ganchos, cadenas, etc."},
    ]
    
    categorias = {}
    for cat_data in categorias_data:
        categoria, created = Categoria.objects.get_or_create(
            nombre=cat_data["nombre"],
            defaults={"descripcion": cat_data["descripcion"]}
        )
        categorias[cat_data["nombre"]] = categoria
        if created:
            print(f"✓ Categoría creada: {categoria.nombre}")
    
    # Crear proveedores
    proveedores_data = [
        {"nombre": "Herramientas del Norte S.A.", "contacto": "Juan Pérez", "telefono": "555-1234", "email": "ventas@hernorte.com"},
        {"nombre": "Distribuidora Eléctrica", "contacto": "María González", "telefono": "555-5678", "email": "info@diselec.com"},
        {"nombre": "Plomería y Más", "contacto": "Carlos López", "telefono": "555-9012", "email": "carlos@plomeriaymas.com"},
        {"nombre": "Pinturas Industriales", "contacto": "Ana Martínez", "telefono": "555-3456", "email": "ana@pintind.com"},
        {"nombre": "Ferretería Mayorista", "contacto": "Roberto Silva", "telefono": "555-7890", "email": "roberto@ferremay.com"},
    ]
    
    proveedores = {}
    for prov_data in proveedores_data:
        proveedor, created = Proveedor.objects.get_or_create(
            nombre=prov_data["nombre"],
            defaults={
                "contacto": prov_data["contacto"],
                "telefono": prov_data["telefono"],
                "email": prov_data["email"]
            }
        )
        proveedores[prov_data["nombre"]] = proveedor
        if created:
            print(f"✓ Proveedor creado: {proveedor.nombre}")
    
    # Crear productos
    productos_data = [
        {"codigo": "HM001", "nombre": "Martillo de Carpintero 16oz", "categoria": "Herramientas Manuales", "proveedor": "Herramientas del Norte S.A.", "precio_compra": 120.00, "precio_venta": 180.00, "stock_minimo": 5},
        {"codigo": "HM002", "nombre": "Destornillador Phillips #2", "categoria": "Herramientas Manuales", "proveedor": "Herramientas del Norte S.A.", "precio_compra": 25.00, "precio_venta": 40.00, "stock_minimo": 10},
        {"codigo": "HE001", "nombre": "Taladro Inalámbrico 18V", "categoria": "Herramientas Eléctricas", "proveedor": "Herramientas del Norte S.A.", "precio_compra": 1200.00, "precio_venta": 1800.00, "stock_minimo": 2},
        {"codigo": "TO001", "nombre": "Tornillo Autoperforante 1/4x1", "categoria": "Tornillería", "proveedor": "Ferretería Mayorista", "precio_compra": 0.50, "precio_venta": 1.00, "stock_minimo": 100},
        {"codigo": "PL001", "nombre": "Tubo PVC 1/2 pulgada", "categoria": "Plomería", "proveedor": "Plomería y Más", "precio_compra": 15.00, "precio_venta": 25.00, "stock_minimo": 20},
        {"codigo": "EL001", "nombre": "Cable Calibre 12 AWG", "categoria": "Electricidad", "proveedor": "Distribuidora Eléctrica", "precio_compra": 8.00, "precio_venta": 12.00, "stock_minimo": 50},
        {"codigo": "PI001", "nombre": "Pintura Vinílica Blanca 4L", "categoria": "Pinturas", "proveedor": "Pinturas Industriales", "precio_compra": 180.00, "precio_venta": 280.00, "stock_minimo": 5},
        {"codigo": "FG001", "nombre": "Clavo de 2 pulgadas", "categoria": "Ferretería General", "proveedor": "Ferretería Mayorista", "precio_compra": 0.25, "precio_venta": 0.50, "stock_minimo": 200},
        {"codigo": "HM003", "nombre": "Llave Inglesa 10 pulgadas", "categoria": "Herramientas Manuales", "proveedor": "Herramientas del Norte S.A.", "precio_compra": 80.00, "precio_venta": 120.00, "stock_minimo": 3},
        {"codigo": "PL002", "nombre": "Codo PVC 90° 1/2 pulgada", "categoria": "Plomería", "proveedor": "Plomería y Más", "precio_compra": 5.00, "precio_venta": 8.00, "stock_minimo": 30},
    ]
    
    for prod_data in productos_data:
        producto, created = Producto.objects.get_or_create(
            codigo=prod_data["codigo"],
            defaults={
                "nombre": prod_data["nombre"],
                "categoria": categorias[prod_data["categoria"]],
                "proveedor": proveedores[prod_data["proveedor"]],
                "precio_compra": prod_data["precio_compra"],
                "precio_venta": prod_data["precio_venta"],
                "stock_minimo": prod_data["stock_minimo"]
            }
        )
        if created:
            print(f"✓ Producto creado: {producto.codigo} - {producto.nombre}")
            
            # Crear inventario para el producto
            inventario, inv_created = Inventario.objects.get_or_create(
                producto=producto,
                defaults={
                    "stock_actual": prod_data["stock_minimo"] * 2,  # Stock inicial el doble del mínimo
                    "ubicacion": f"Pasillo {producto.categoria.nombre[:1]}"
                }
            )
            if inv_created:
                print(f"  ✓ Inventario creado: {inventario.stock_actual} unidades")
    
    # Crear clientes de ejemplo
    clientes_data = [
        {"codigo": "CLI001", "nombre": "José", "apellidos": "García Hernández", "telefono": "555-1111", "tipo_cliente": "particular"},
        {"codigo": "CLI002", "nombre": "Constructora ABC", "apellidos": "", "telefono": "555-2222", "tipo_cliente": "empresa", "rfc": "CABC850101XXX"},
        {"codigo": "CLI003", "nombre": "María", "apellidos": "López Sánchez", "telefono": "555-3333", "tipo_cliente": "particular"},
        {"codigo": "CLI004", "nombre": "Taller Mecánico El Rayo", "apellidos": "", "telefono": "555-4444", "tipo_cliente": "empresa", "rfc": "TMRA901201YYY"},
        {"codigo": "CLI005", "nombre": "Pedro", "apellidos": "Martínez Cruz", "telefono": "555-5555", "tipo_cliente": "particular"},
    ]
    
    for cli_data in clientes_data:
        cliente, created = Cliente.objects.get_or_create(
            codigo=cli_data["codigo"],
            defaults={
                "nombre": cli_data["nombre"],
                "apellidos": cli_data["apellidos"],
                "telefono": cli_data["telefono"],
                "tipo_cliente": cli_data["tipo_cliente"],
                "rfc": cli_data.get("rfc", ""),
                "limite_credito": 5000.00 if cli_data["tipo_cliente"] == "empresa" else 1000.00
            }
        )
        if created:
            print(f"✓ Cliente creado: {cliente.codigo} - {cliente}")
    
    print("\n¡Datos de ejemplo creados exitosamente!")
    print(f"- {Categoria.objects.count()} categorías")
    print(f"- {Proveedor.objects.count()} proveedores")
    print(f"- {Producto.objects.count()} productos")
    print(f"- {Cliente.objects.count()} clientes")
    print(f"- {Inventario.objects.count()} registros de inventario")

if __name__ == "__main__":
    crear_datos_ejemplo()