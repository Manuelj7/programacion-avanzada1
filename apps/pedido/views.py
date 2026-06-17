# Create your views here.
from django.shortcuts import render, redirect
from apps.cliente.models import Cliente
from .models import Pedido

def registrar_pedido(request):
    if request.method == 'POST':
        cliente_id = request.POST.get('cliente_id')
        estado = request.POST.get('estado')
        total = request.POST.get('total')
        
        # Guardamos en la base de datos
        Pedido.objects.create(cliente_id=cliente_id, estado=estado, total=total)
        return redirect('lista_pedidos') # O el nombre que tenga tu URL de listado
        
    clientes = Cliente.objects.all()
    # 🌟 Apuntando al nuevo nombre de archivo dentro de la subcarpeta
    return render(request, 'pedidos/registro_pedidos.html', {'clientes': clientes})

def lista_pedidos(request):
    todos_los_pedidos = Pedido.objects.all()
    return render(request, 'pedidos/lista_pedidos.html', {'pedidos': todos_los_pedidos})