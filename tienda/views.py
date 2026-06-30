from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Producto, ProductoPremium
from .forms import ProductoForms, ProductoPremiumForms
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# Create your views here.

def index(request):
    return render(request, 'index.html')

#crud
#C CREATE
def crear_producto(request):
    #si el usuario envio el formulario
    if request.method == 'POST':
        form =ProductoForms(request.POST,  request.FILES)# request.POST SON TODOS LOS DATOS QUE VIENEN DEL FORMULARIO, request.FILES SON TODOS LOS ARCHIVOS QUE VIENEN DEL FORMULARIO
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto creado correctamente')
            return redirect('lista_productos')
    else:
        form = ProductoForms()
    return render(request, 'crear_producto.html', {'form': form})
        
        
       
#R READ LECTURA DE DATOS
def lista_productos(request):
    productos = Producto.objects.all()
    return render(request, 'productos.html', {'productos': productos})

#U UPDATE ACTUALIZAR DATOS
def actualizar_producto(request, id):
    producto = Producto.objects.get(id=id)
    if request.method == 'POST':
        form = ProductoForms(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto actualizado correctamente')
            return redirect('lista_productos')
    else:
        form = ProductoForms(instance=producto)
    return render(request, 'actualizar_productos.html', {'form': form})

#delete eliminar datos
def borrar_producto(request, id):
    producto = Producto.objects.get(id=id)
    producto.delete()
    messages.success(request, 'Producto eliminado correctamente')
    return redirect('lista_productos')






#crud premium
#c create
def crear_premium(request):
   # si el request llega por el metodo post, es decir que el usuario envio el formulario, pasa algo
   if request.method == 'POST':
        #llega en request con los datos desde el navegador, y se cargan en el formulario
        form = ProductoPremiumForms(request.POST,  request.FILES)
        # de lo contrario entrega el formulario vacio
        #si el formulario es valido, se guarda en la base de datos y se redirige a la lista de productos premium
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto premium creado correctamente')
            return redirect('lista_productos_premium')
   else:
        form = ProductoPremiumForms()
   return render(request, 'premium/formulario_premium.html', {'form': form})



#read  lectura de datos
def lista_productos_premium(request):
    productosPremium = ProductoPremium.objects.all()
    return render(request, 'premium/lista_premium.html', {'premium': productosPremium})

#update actualizar datos
def actualizar_premium(request, id):
    premium = ProductoPremium.objects.get(id=id)
    if request.method == 'POST':
        form = ProductoPremiumForms(request.POST, request.FILES, instance=premium)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto premium actualizado correctamente')
            return redirect('lista_productos_premium')
    else:
        form = ProductoPremiumForms(instance=premium)
    return render(request, 'premium/actualizar_productos_premium.html', {'form': form})

#delete eliminar datos
def borrar_premium(request, id):
    premium = ProductoPremium.objects.get(id=id)
    premium.delete()
    messages.success(request, 'Producto premium eliminado correctamente')
    return redirect('lista_productos_premium')