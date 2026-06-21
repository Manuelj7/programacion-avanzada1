from django.shortcuts import get_object_or_404, redirect, render
# apps/cliente/views.py
from django.shortcuts import render
from .models import Cliente
from django.contrib import messages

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

        return redirect('cliente_lista')  # Redirige a la lista de clientes después de registrar
    return render(request, 'cliente/registrar_cliente.html')
 
def eliminar_cliente(request, cliente_id):
    # Busca el cliente de forma segura
    cliente = get_object_or_404(Cliente, id=cliente_id)
    
    # Lo borra inmediatamente sin importar si es POST o GET
    cliente.delete()
    
    # Redirige de vuelta a la lista (¡este return nunca puede faltar!)
    return redirect('cliente_lista')

def editar_cliente(request, cliente_id):
    # Buscamos el cliente por su ID en la base de datos
    cliente = get_object_or_404(Cliente, id=cliente_id)
    
    if request.method == 'POST':
        # Capturamos y actualizamos los datos dinámicamente
        cliente.nombre = request.POST.get('nombre')
        cliente.telefono = request.POST.get('telefono')
        cliente.direccion = request.POST.get('direccion')
        cliente.save() # Guarda los cambios en la BD
        
        messages.success(request, f"Cliente {cliente.nombre} actualizado con éxito.")
        return redirect('cliente_lista') # Redirección automática a la lista
        
    # Si es GET, enviamos el cliente y cambiamos los textos de la plantilla dinámicamente
    return render(request, 'cliente/registrar_cliente.html', {
        'cliente': cliente,
        'es_edicion': True  # Esto nos servirá para cambiar los títulos en el HTML
    })