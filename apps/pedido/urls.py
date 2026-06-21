from django.urls import path
from . import views

urlpatterns = [
    # Ruta para ver el historial de órdenes
    path('lista/', views.lista_pedidos, name='lista_pedidos'),
    
    # Ruta para abrir el formulario y guardar una nueva órden
    path('registrar/', views.registrar_pedido, name='registro_pedido'),
    
    path('cambiar_estado/<int:pedido_id>/', views.cambiar_estado_pedido, name='cambiar_estado_pedido'),
    path('estadisticas/', views.reporte_ventas, name='reporte_ventas'),
]