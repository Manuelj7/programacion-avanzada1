from django.db import models

from apps.cliente.models import Cliente

class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='pedidos')
    fecha = models.DateTimeField(auto_now_add=True)
    class Estado_choices(models.TextChoices):
        PENDIENTE = 'PENDIENTE', 'Pendiente'
        EN_PROCESO = 'EN_PROCESO', 'En Proceso'
        ENTREGADO = 'ENTREGADO', 'Entregado'
        CANCELADO = 'CANCELADO', 'Cancelado'
    estado = models.CharField(max_length=20, choices=Estado_choices.choices, default=Estado_choices.PENDIENTE)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00, blank=False, null=False)  
    def actualizar_total(self):
    # Suma el subtotal de cada detalle asociado a este pedido
        self.total = sum(detalle.subtotal for detalle in self.detalles.all())
        self.save() 
# Create your models here.
