from django.db import models

# Create your models here.

class Producto(models.Model):
    nombre = models.CharField(max_length=100, blank=False, null=False)
    precio = models.DecimalField(max_digits=10, decimal_places=2, blank=False, null=False   )

    def __str__(self):
        return self.nombre
    class Meta:
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'