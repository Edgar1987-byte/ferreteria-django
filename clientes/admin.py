from django.contrib import admin
from .models import Cliente

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['codigo', 'nombre', 'apellidos', 'telefono', 'tipo_cliente', 'activo']
    list_filter = ['tipo_cliente', 'activo', 'fecha_registro']
    search_fields = ['codigo', 'nombre', 'apellidos', 'telefono', 'rfc']
    list_editable = ['activo']
    readonly_fields = ['fecha_registro']
