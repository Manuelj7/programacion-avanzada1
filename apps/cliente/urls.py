from django.urls import include, path

from . import views
urlpatterns = [
    path('lista/', views.cliente_lista, name='cliente_lista'),
    path('registrar/', views.registrar_cliente, name='registrar_cliente'),
    path('eliminar/<int:cliente_id>/', views.eliminar_cliente, name='eliminar_cliente'),
    path('editar/<int:cliente_id>/', views.editar_cliente, name='editar_cliente'),
]