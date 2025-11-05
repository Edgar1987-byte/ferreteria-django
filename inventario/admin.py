from django.contrib import admin
from .models import Inventario, MovimientoInventario

@admin.register(Inventario)
class InventarioAdmin(admin.ModelAdmin):
    list_display = ['producto', 'stock_actual', 'ubicacion', 'necesita_restock', 'fecha_actualizacion']
    list_filter = ['fecha_actualizacion', 'ubicacion']
    search_fields = ['producto__nombre', 'producto__codigo']
    readonly_fields = ['fecha_actualizacion']
    
    def necesita_restock(self, obj):
        return obj.necesita_restock
    necesita_restock.boolean = True
    necesita_restock.short_description = 'Necesita Restock'

@admin.register(MovimientoInventario)
class MovimientoInventarioAdmin(admin.ModelAdmin):
    list_display = ['producto', 'tipo_movimiento', 'cantidad', 'motivo', 'fecha', 'usuario']
    list_filter = ['tipo_movimiento', 'fecha']
    search_fields = ['producto__nombre', 'producto__codigo', 'motivo']
    readonly_fields = ['fecha']
