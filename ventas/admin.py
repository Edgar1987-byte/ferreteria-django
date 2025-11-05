from django.contrib import admin
from .models import Venta, DetalleVenta

class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 1
    readonly_fields = ['subtotal']

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ['folio', 'cliente', 'vendedor', 'fecha', 'total', 'metodo_pago', 'estado']
    list_filter = ['estado', 'metodo_pago', 'fecha', 'vendedor']
    search_fields = ['folio', 'cliente__nombre', 'cliente__codigo']
    readonly_fields = ['fecha', 'subtotal', 'total']
    inlines = [DetalleVentaInline]

@admin.register(DetalleVenta)
class DetalleVentaAdmin(admin.ModelAdmin):
    list_display = ['venta', 'producto', 'cantidad', 'precio_unitario', 'subtotal']
    list_filter = ['venta__fecha', 'producto__categoria']
    search_fields = ['venta__folio', 'producto__nombre']
    readonly_fields = ['subtotal']
