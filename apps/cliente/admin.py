from django.contrib import admin

from apps.cliente.models import Cliente

# Register your models here.
#cliente
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'telefono')
    