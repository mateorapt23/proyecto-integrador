from django.db import models
from django.contrib.auth.models import User

class Pelicula(models.Model):
    titulo = models.CharField(max_length=100)
    sinopsis = models.TextField()
    duracion = models.IntegerField()
    clasificacion = models.CharField(max_length=10)
    imagen = models.ImageField(upload_to='peliculas/', blank=True, null=True)

    def __str__(self):
        return self.titulo

class Sala(models.Model):
    nombre = models.CharField(max_length=50)
    filas = models.IntegerField()
    columnas = models.IntegerField()

    def __str__(self):
        return self.nombre

class Funcion(models.Model):
    pelicula = models.ForeignKey(Pelicula, on_delete=models.CASCADE)
    sala = models.ForeignKey(Sala, on_delete=models.CASCADE)
    fecha = models.DateField()
    hora = models.TimeField()

    def __str__(self):
        return f"{self.pelicula.titulo} - {self.fecha} {self.hora}"

class Asiento(models.Model):
    funcion = models.ForeignKey(Funcion, on_delete=models.CASCADE)
    fila = models.IntegerField()
    columna = models.IntegerField()
    estado = models.CharField(max_length=10, default='vendido')  # ya no usamos 'disponible'

    def __str__(self):
        return f"F{self.fila}-C{self.columna} ({self.estado})"
    
    class Meta:
        unique_together = ('funcion', 'fila', 'columna')

class Snack(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=5, decimal_places=2)
    imagen = models.ImageField(upload_to='snacks/', blank=True, null=True)

    def __str__(self):
        return self.nombre
    
class Compra(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    funcion = models.ForeignKey(Funcion, on_delete=models.CASCADE)
    asiento = models.OneToOneField(Asiento, on_delete=models.CASCADE)
    fecha_compra = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.usuario} - {self.funcion} - Asiento {self.asiento}"
    
class SnacksCompra(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    snack = models.ForeignKey(Snack, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)
    fecha_compra = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.usuario.username} compró {self.cantidad} x {self.snack.nombre}"