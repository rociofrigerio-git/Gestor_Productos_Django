from django.contrib import admin
from django.urls import path
from appProductos import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.mostrarIndex),
    path('form_registrar', views.mostrarRegistrar),
    path('form_actualizar/<int:id>', views.mostrarActualizar),
    path('listado', views.mostrarListado),
    path('insertar', views.insertarProducto),
    path('actualizar/<int:id>', views.modificarProducto),
    path('eliminar/<int:id>', views.eliminarProducto),
]

