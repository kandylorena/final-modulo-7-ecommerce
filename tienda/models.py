from django.db import models

# Create your models here.

class Producto(models.Model):
    nombre = models.CharField(max_length=30)
    precio = models.IntegerField()
    imagen = models.ImageField(upload_to='productos/', null=True, blank=True)
    descripcion = models.TextField(blank=True, null=True)
    #isPremium = models.BooleanField(default=False, verbose_name="Premium") si queremos dos tipos de clientes q muestren diferente productos, evitamos crear productos premium para clientes normales, y viceversa.
    
    def __str__(self):
        return self.nombre


class ProductoPremium(models.Model):
    nombre = models.CharField(max_length=30)
    precio = models.IntegerField()
    imagen = models.ImageField(upload_to='premium/', null=True, blank=True)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nombre