from django.urls import include, path

from . import views

urlpatterns = [
    path('registrar/', views.registrar_producto, name='registrar_producto'),
    path('lista/', views.lista_productos, name='lista_productos'),
    path('eliminar/<int:producto_id>/', views.eliminar_producto, name='eliminar_producto'),
    path('editar/<int:producto_id>/', views.editar_producto, name='editar_producto'),
]