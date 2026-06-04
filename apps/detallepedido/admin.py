from django.contrib import admin

from apps.detallepedido.models import DetallePedido

@admin.register(DetallePedido)
class DetallePedidoAdmin(admin.ModelAdmin):
    list_display = ('pedido', 'producto', 'cantidad', 'precio_unitario',)
    def subtotal(self, obj):
        return obj.subtotal
    subtotal.short_description = 'Subtotal'
# Register your models here.
