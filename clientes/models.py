from django.db import models

class Cliente(models.Model):
    TIPO_CLIENTE = [
        ('particular', 'Particular'),
        ('empresa', 'Empresa'),
    ]
    
    codigo = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=200)
    apellidos = models.CharField(max_length=200, blank=True)
    telefono = models.CharField(max_length=15, blank=True)
    email = models.EmailField(blank=True)
    direccion = models.TextField(blank=True)
    tipo_cliente = models.CharField(max_length=10, choices=TIPO_CLIENTE, default='particular')
    rfc = models.CharField(max_length=13, blank=True)
    limite_credito = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    activo = models.BooleanField(default=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
    
    def __str__(self):
        if self.apellidos:
            return f"{self.codigo} - {self.nombre} {self.apellidos}"
        return f"{self.codigo} - {self.nombre}"
