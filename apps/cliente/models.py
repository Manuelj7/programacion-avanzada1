from django.db import models

# Create your models here.
class Cliente(models.Model):
    nombre = models.CharField(max_length=100, blank=False, null=False)
    telefono = models.CharField(max_length=20, blank=False, null=False)
    direccion = models.CharField(max_length=200, blank=False, null=False)
    def __str__(self):
        return self.nombre
    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
