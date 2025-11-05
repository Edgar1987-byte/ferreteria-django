from django.shortcuts import render
from productos.models import Producto, Categoria
from ventas.models import Venta
from clientes.models import Cliente
from inventario.models import Inventario
from django.db.models import Sum, Count, F
from django.utils import timezone
from datetime import timedelta

def home(request):
    # Estadísticas generales
    total_productos = Producto.objects.filter(activo=True).count()
    total_clientes = Cliente.objects.filter(activo=True).count()
    
    # Ventas del día
    hoy = timezone.now().date()
    ventas_hoy = Venta.objects.filter(fecha__date=hoy, estado='completada')
    total_ventas_hoy = ventas_hoy.aggregate(total=Sum('total'))['total'] or 0
    cantidad_ventas_hoy = ventas_hoy.count()
    
    # Productos con stock bajo
    productos_stock_bajo = Inventario.objects.select_related('producto').filter(
        stock_actual__lte=F('producto__stock_minimo')
    )[:5]
    
    context = {
        'total_productos': total_productos,
        'total_clientes': total_clientes,
        'total_ventas_hoy': total_ventas_hoy,
        'cantidad_ventas_hoy': cantidad_ventas_hoy,
        'productos_stock_bajo': productos_stock_bajo,
        'categorias': Categoria.objects.all()[:6],
    }
    
    return render(request, 'home.html', context)