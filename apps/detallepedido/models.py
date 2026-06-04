from django.db import models

from apps.pedido.models import Pedido
from apps.producto.models import Producto

class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(blank=False, null=False   )
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2, blank=False, null=False   )
   
    @property
    def subtotal(self):
        return self.cantidad * self.precio_unitario
    
    def save(self, *args, **kwargs):
        """Guarda el detalle y actualiza el total del pedido"""
        super().save(*args, **kwargs)
        # Actualizar el total del pedido después de guardar
        self.pedido.actualizar_total()

    def delete(self, *args, **kwargs):
        """Elimina el detalle y actualiza el total del pedido"""
        pedido = self.pedido
        super().delete(*args, **kwargs)
        pedido.actualizar_total()

    def __str__(self):
        return f'{self.cantidad} {self.producto.nombre} a {self.subtotal} '
    class Meta:
        verbose_name = 'Detalle de Pedido'
        verbose_name_plural = 'Detalles de Pedidos'
# Create your models here.
