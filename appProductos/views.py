from django.shortcuts import render
from appProductos.models import Producto

def mostrarIndex(request):
    return render(request, 'index.html')

def mostrarRegistrar(request):
    return render(request, 'form_registrar.html')

def mostrarActualizar(request, id):
    pro = Producto.objects.get(id=id)
    datos = {'pro':pro}
    return render(request, 'form_actualizar.html', datos)

def mostrarListado(request):
    pro = Producto.objects.all().values()
    datos = {'pro':pro}
    return render(request, 'listado.html', datos)

def insertarProducto(request):
    nom = request.POST['nombre']
    mar = request.POST['marca']
    pre = request.POST['precio']
    col = request.POST['color']
    can = request.POST['cantidad']
    fecha = request.POST['txtapa']
    
    pro = Producto(nombre = nom, marca = mar, precio = pre, color=col, cantidad = can, fec = fecha)
    pro.save() #SE almacena en la BD el objeto producto
    
    datos = {'r':'Producto registrado correctamente!'}
    return render(request, 'form_registrar.html', datos)

def modificarProducto(request, id):
    nom = request.POST['txtnom']
    mar = request.POST['cbomar']
    pre = request.POST['txtpre']
    col = request.POST['txtcol']
    can = request.POST['txtcan']
    fecha  = request.POST['txtapa']

    
    dia = ""; mes = ""; fecha_final = ""
    
    if fecha.day>=1 and fecha.day<=9:
        dia = "0"+str(fecha.day)
    else:
        dia = str(fecha.day)
        
    if fecha.month>=1 and fecha.month<=9:
        mes = "0" + str(fecha.month)
    else:
        mes = str(fecha.month)
        
    fecha = str(fecha.year) + "-" + mes + "-" + dia
    pro = Producto.objects.get(id=id)
    pro.nombre = nom
    pro.marca = mar
    pro.precio = pre
    pro.color = col
    pro.cantidad = can
    pro.fecha =  fecha
    pro.save() #se actualiza el registro en la BD
    
    pro = Producto.objects.all().values()
    datos = {'pro':pro, 'r':'Producto actualizado correctamente!'}
    return render(request, 'listado.html', datos)
    
def eliminarProducto(request, id):
    pro = Producto.objects.get(id=id)
    pro.delete() #Se borra el registro en la BD
    
    pro = Producto.objects.all().values()
    datos = {'pro':pro, 'r':'Producto eliminado correctamente!'}
    return render(request, 'listado.html', datos)