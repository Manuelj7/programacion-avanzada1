from django.contrib import admin

from apps.pedido.models import Pedido

#pedido
@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('cliente', 'fecha', 'estado', 'total')
# Register your models here.
