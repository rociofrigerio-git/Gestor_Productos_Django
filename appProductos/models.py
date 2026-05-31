from django.db import models

class Producto(models.Model):
    nombre = models.TextField(max_length=200)
    marca = models.TextField(max_length=200)
    precio = models.IntegerField()
    color = models.TextField(max_length=200)
    cantidad = models.IntegerField()
    fecha = models.DateField()
