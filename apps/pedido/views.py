# Create your views here.
from django.shortcuts import render,get_object_or_404, redirect
from apps.cliente.models import Cliente
from .models import Pedido
from django.contrib import messages
from datetime import datetime
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth, TruncWeek
from django.shortcuts import render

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

def cambiar_estado_pedido(request, pedido_id):
    if request.method == 'POST':
        pedido = get_object_or_404(Pedido, id=pedido_id)
        nuevo_estado = request.POST.get('nuevo_estado')
        
        # Comprobamos que el estado enviado esté dentro de las opciones de tu modelo (PENDIENTE, EN_PROCESO, etc.)
        if nuevo_estado in Pedido.Estado_choices.values:
            pedido.estado = nuevo_estado
            pedido.save()
            messages.success(request, f"¡Pedido #{pedido.id} actualizado a {pedido.get_estado_display()}!")
        else:
            messages.error(request, "El estado seleccionado no es válido.")
            
    return redirect('lista_pedidos')

def lista_pedidos(request):
    # Empezamos trayendo todos los pedidos ordenados por fecha reciente
    pedidos = Pedido.objects.all().order_by('-fecha')
    
    # Capturamos los datos que vienen del formulario de filtros HTML
    filtro_estado = request.GET.get('estado')
    filtro_fecha = request.GET.get('fecha')
    
    # 1. Filtrar por Estado (si el usuario seleccionó uno)
    if filtro_estado and filtro_estado != 'TODOS':
        pedidos = pedidos.filter(estado=filtro_estado)
        
    # 2. Filtrar por Fecha (si el usuario eligió un día en el calendario)
    if filtro_fecha:
        # Convertimos el texto 'YYYY-MM-DD' a un objeto de fecha para comparar
        fecha_obj = datetime.strptime(filtro_fecha, '%Y-%m-%d').date()
        pedidos = pedidos.filter(fecha__date=fecha_obj)
        
    # Pasamos los pedidos filtrados y las elecciones actuales para mantener el formulario lleno
    contexto = {
        'pedidos': pedidos,
        'estado_actual': filtro_estado,
        'fecha_actual': filtro_fecha,
    }
    
    return render(request, 'pedidos/lista_pedidos.html', contexto)

def reporte_ventas(request):
    # 1. Reporte Mensual: Agrupamos por mes truncando la fecha
    reporte_mensual = (
        Pedido.objects.annotate(mes=TruncMonth('fecha'))
        .values('mes')
        .annotate(total_ventas=Sum('total'), total_pedidos=Count('id'))
        .order_by('-mes')
    )

    # 2. Reporte Semanal: Agrupamos por semana truncando la fecha
    reporte_semanal = (
        Pedido.objects.annotate(semana=TruncWeek('fecha'))
        .values('semana')
        .annotate(total_ventas=Sum('total'), total_pedidos=Count('id'))
        .order_by('-semana')
    )

    contexto = {
        'reporte_mensual': reporte_mensual,
        'reporte_semanal': reporte_semanal,
    }
    
    return render(request, 'pedidos/reporte_ventas.html', contexto)