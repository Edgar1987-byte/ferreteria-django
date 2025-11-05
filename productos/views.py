from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Producto, Categoria
from inventario.models import Inventario

def lista_productos(request):
    productos = Producto.objects.filter(activo=True).select_related('categoria', 'proveedor')
    categorias = Categoria.objects.all()
    
    context = {
        'productos': productos,
        'categorias': categorias,
    }
    return render(request, 'productos/lista.html', context)

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id, activo=True)
    try:
        inventario = producto.inventario
    except Inventario.DoesNotExist:
        inventario = None
    
    context = {
        'producto': producto,
        'inventario': inventario,
    }
    return render(request, 'productos/detalle.html', context)

def productos_por_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    productos = Producto.objects.filter(categoria=categoria, activo=True)
    
    context = {
        'categoria': categoria,
        'productos': productos,
    }
    return render(request, 'productos/categoria.html', context)
