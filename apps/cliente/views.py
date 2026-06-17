from django.shortcuts import get_object_or_404, redirect, render
# apps/cliente/views.py
from django.shortcuts import render
from .models import Cliente


def cliente_lista(request):
    clientes = Cliente.objects.all().order_by('nombre')
    return render(request, 'cliente/lista_clientes.html', {'clientes': clientes})
# Create your views here.
def registrar_cliente(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        telefono = request.POST.get('telefono')
        direccion = request.POST.get('direccion')
        Cliente.objects.create(nombre=nombre, telefono=telefono, direccion=direccion)
    return render(request, 'cliente/registrar_cliente.html')
 
def eliminar_cliente(request, cliente_id):
    # Busca el cliente de forma segura
    cliente = get_object_or_404(Cliente, id=cliente_id)
    
    # Lo borra inmediatamente sin importar si es POST o GET
    cliente.delete()
    
    # Redirige de vuelta a la lista (¡este return nunca puede faltar!)
    return redirect('cliente_lista')