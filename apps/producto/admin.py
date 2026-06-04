from django.contrib import admin

from apps.producto.models import Producto

#producto
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio')
# Register your models here.
