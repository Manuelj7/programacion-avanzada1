from django.shortcuts import render, redirect, get_object_or_404
from apps.pedido.models import Pedido
from apps.producto.models import Producto
from .models import DetallePedido
from django.contrib import messages
def ver_detalles(request, pedido_id):
    # Obtenemos el pedido específico
    pedido = get_object_or_404(Pedido, id=pedido_id)
    # Traemos todos los artículos que pertenecen a este pedido
    detalles = pedido.detalles.all() 
    
    return render(request, 'detalles/ver_detalles.html', {
        'pedido': pedido,
        'detalles': detalles
    })

def registro_detalle(request, pedido_id):
    pedido = get_object_or_404(Pedido, id=pedido_id)
    
    if request.method == 'POST':
        producto_id = request.POST.get('producto_id')
        cantidad_raw = request.POST.get('cantidad')
        
        if not producto_id or not cantidad_raw:
            messages.error(request, "Por favor, completa todos los campos.")
            return redirect('registro_detalle', pedido_id=pedido.id)
            
        try:
            cantidad = int(cantidad_raw)
        except ValueError:
            cantidad = 1
            
        producto = get_object_or_404(Producto, id=producto_id)
        
        # Creamos el detalle
        DetallePedido.objects.create(
            pedido=pedido,
            producto=producto,
            cantidad=cantidad,
            precio_unitario=producto.precio 
        )
        # Regresamos a ver la lista de artículos de este pedido
        return redirect('ver_detalles', pedido_id=pedido.id)
        
    # Fuera del IF para manejar la petición GET
    productos = Producto.objects.all()
    
    # IMPORTANTE: Asegúrate de que el nombre del archivo aquí coincida 
    # exactamente con el que tienes guardado en tu carpeta templates/detalles/
    return render(request, 'detalles/registro_detalles.html', {
        'pedido': pedido,
        'productos': productos
    })
