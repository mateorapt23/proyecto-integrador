from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout, authenticate
from .models import Pelicula, Funcion, Asiento, Snack
from django.contrib.auth.decorators import login_required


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

def contacto(request):
    return render(request, 'micine/contacto.html')

def funciones_por_pelicula(request, pelicula_id):
    pelicula = get_object_or_404(Pelicula, id=pelicula_id)
    funciones = Funcion.objects.filter(pelicula=pelicula).order_by('fecha', 'hora')
    return render(request, 'micine/funciones.html', {'pelicula': pelicula, 'funciones': funciones})

def asientos(request, funcion_id):
    funcion = get_object_or_404(Funcion, id=funcion_id)
    asientos = Asiento.objects.filter(funcion=funcion).order_by('fila', 'columna')
    
    # Para visualización sencilla, podemos hacer una matriz de asientos
    filas = funcion.sala.filas
    columnas = funcion.sala.columnas
    
    matriz_asientos = []
    for fila_num in range(1, filas + 1):
        fila_asientos = []
        for col_num in range(1, columnas + 1):
            asiento = asientos.filter(fila=fila_num, columna=col_num).first()
            fila_asientos.append(asiento)
        matriz_asientos.append(fila_asientos)
    
    return render(request, 'micine/asientos.html', {
        'funcion': funcion,
        'matriz_asientos': matriz_asientos,
    })