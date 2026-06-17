from django.urls import path
from . import views

urlpatterns = [
    # Ejemplo: /pedidos/1/detalles/
    path('<int:pedido_id>/detalles/', views.ver_detalles, name='ver_detalles'),
    
    path('<int:pedido_id>/detalles/registro/', views.registro_detalle, name='registro_detalle'),
]