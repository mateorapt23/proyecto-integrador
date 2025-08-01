from django.contrib import admin
from .models import Pelicula, Sala, Funcion, Asiento, Snack, Compra

@admin.register(Pelicula)
class PeliculaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'clasificacion', 'duracion')
    search_fields = ('titulo', 'clasificacion')

@admin.register(Sala)
class SalaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'filas', 'columnas')

@admin.register(Funcion)
class FuncionAdmin(admin.ModelAdmin):
    list_display = ('pelicula', 'sala', 'fecha', 'hora')
    list_filter = ('fecha', 'pelicula')

@admin.register(Asiento)
class AsientoAdmin(admin.ModelAdmin):
    list_display = ('funcion', 'fila', 'columna', 'estado')
    list_filter = ('estado',)

@admin.register(Snack)
class SnackAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio')

@admin.register(Compra)
class CompraAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'get_pelicula', 'funcion', 'asiento', 'fecha_compra')
    list_filter = ('fecha_compra',)

    def get_pelicula(self, obj):
        return obj.funcion.pelicula.titulo
    get_pelicula.short_description = 'Película'