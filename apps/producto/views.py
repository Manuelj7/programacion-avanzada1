
from django.contrib import messages

from django.shortcuts import get_object_or_404, render, redirect
from .models import Producto

def registrar_producto(request):
    if request.method == 'POST':
        # Capturamos los datos del atributo 'name' de los inputs del HTML
        nom = request.POST.get('nombre')
        pre = request.POST.get('precio')
        
        # Creamos y guardamos el registro en la BD
        Producto.objects.create(nombre=nom, precio=pre)
        
        return redirect('lista_productos') # O la ruta a donde quieras redirigir
        
    return render(request, 'producto/registrar_producto.html')

def lista_productos(request):
    productos = Producto.objects.all().order_by('nombre') # Trae todos los productos ordenados por nombre
    return render(request, 'producto/lista_productos.html', {'productos': productos})

def eliminar_producto(request, producto_id):
    # Busca el producto de forma segura
    producto = get_object_or_404(Producto, id=producto_id)
    
    # Lo borra inmediatamente sin importar si es POST o GET
    producto.delete()
    
    # Redirige de vuelta a la lista (¡este return nunca puede faltar!)
    return redirect('lista_productos')

def editar_producto(request, producto_id):
    # Buscamos el producto por su ID en la base de datos
    producto = get_object_or_404(Producto, id=producto_id)
    
    if request.method == 'POST':
        # Capturamos y actualizamos los datos dinámicamente
        producto.nombre = request.POST.get('nombre')
        producto.precio = request.POST.get('precio')
        producto.save() # Guarda los cambios en la BD
        
        messages.success(request, f"Producto '{producto.nombre}' actualizado con éxito.")
        return redirect('lista_productos') # Redirección automática a la lista
        
    # Si es GET, enviamos el producto y cambiamos los textos de la plantilla dinámicamente
    return render(request, 'producto/registrar_producto.html', {
        'producto': producto,
        'es_edicion': True  # Esto nos servirá para cambiar los títulos en el HTML
    })