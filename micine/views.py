from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout, authenticate
from .models import Pelicula, Funcion, Asiento, Snack
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from .models import Compra
from django.contrib import messages
import json
from django.utils import timezone



def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()  # Guarda el usuario
            return redirect('login')  # Redirige a login
    else:
        form = UserCreationForm()
    return render(request, 'micine/registro.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'micine/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def home(request):
    peliculas = Pelicula.objects.all()
    return render(request, 'micine/cartelera.html', {'peliculas': peliculas})

def snacks(request):
    snacks = Snack.objects.all()
    return render(request, 'micine/snacks.html', {'snacks': snacks})

@login_required
def comprar_snack(request, snack_id):
    """
    Vista para comprar un snack desde la página de snacks.
    Espera un POST con 'cantidad'. Crea un registro de SnacksCompra asociado al usuario.
    """
    snack = get_object_or_404(Snack, id=snack_id)
    if not request.user.is_authenticated:
        messages.error(request, "Debes iniciar sesión para comprar snacks.")
        return redirect('login')
    if request.method == 'POST':
        try:
            cantidad = int(request.POST.get('cantidad', 1))
            if cantidad < 1:
                cantidad = 1
        except Exception:
            cantidad = 1
        # Crear la compra de snacks
        SnacksCompra.objects.create(
            usuario=request.user,
            snack=snack,
            cantidad=cantidad
        )
        messages.success(request, f"Se agregaron {cantidad} x {snack.nombre} a tu compra.")
        return redirect('snacks')
    # Si no es POST, redirigir
    return redirect('snacks')

def contacto(request):
    return render(request, 'micine/contacto.html')

def funciones_por_pelicula(request, pelicula_id):
    pelicula = get_object_or_404(Pelicula, id=pelicula_id)
    funciones = Funcion.objects.filter(pelicula=pelicula).order_by('fecha', 'hora')
    return render(request, 'micine/funciones.html', {'pelicula': pelicula, 'funciones': funciones})

def asientos(request, funcion_id):
    funcion = get_object_or_404(Funcion, id=funcion_id)
    filas = funcion.sala.filas
    columnas = funcion.sala.columnas
    asientos_vendidos = Asiento.objects.filter(funcion=funcion).values_list('fila', 'columna')

    if request.method == 'POST':
        fila = int(request.POST.get('fila'))
        columna = int(request.POST.get('columna'))
        return redirect('comprar_asientos', funcion_id=funcion.id)

    matriz_asientos = []
    for fila_num in range(1, filas + 1):
        fila_asientos = []
        for col_num in range(1, columnas + 1):
            vendido = (fila_num, col_num) in asientos_vendidos
            fila_asientos.append({
                'fila': fila_num,
                'columna': col_num,
                'vendido': vendido,
            })
        matriz_asientos.append(fila_asientos)

    return render(request, 'micine/asientos.html', {
        'funcion': funcion,
        'matriz_asientos': matriz_asientos,
    })

def comprar_asientos(request, funcion_id):
    funcion = get_object_or_404(Funcion, id=funcion_id)

    if request.method == 'POST':
        asientos_seleccionados = json.loads(request.POST.get('asientos', '[]'))
        exitos = 0
        errores = 0

        for asiento_str in asientos_seleccionados:
            fila, columna = map(int, asiento_str.split('-'))

            # Verifica si el asiento ya existe (vendido)
            ya_existente = Asiento.objects.filter(
                funcion=funcion,
                fila=fila,
                columna=columna
            ).exists()

            if not ya_existente:
                # Crear el asiento como vendido
                asiento = Asiento.objects.create(
                    funcion=funcion,
                    fila=fila,
                    columna=columna,
                    estado='vendido'
                )
                # Registrar la compra
                Compra.objects.create(
                    usuario=request.user,
                    funcion=funcion,
                    asiento=asiento,
                    fecha_compra=timezone.now()
                )
                exitos += 1
            else:
                errores += 1

        if exitos:
            messages.success(request, f'{exitos} asiento(s) comprado(s) exitosamente.')
        if errores:
            messages.warning(request, f'{errores} asiento(s) ya estaban ocupados.')

        return redirect('asientos', funcion_id=funcion.id)