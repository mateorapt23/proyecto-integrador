from django.urls import path
from . import views

urlpatterns = [
    path('', views.registro, name='registro'),  # raíz va a registro
    path('registro/', views.registro, name='registro'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('snacks/', views.snacks, name='snacks'),
    path('contacto/', views.contacto, name='contacto'),
    path('funciones/<int:pelicula_id>/', views.funciones_por_pelicula, name='funciones_por_pelicula'),
    path('funcion/<int:funcion_id>/asientos/', views.asientos, name='asientos'),
    path('comprar_asientos/<int:funcion_id>/', views.comprar_asientos, name='comprar_asientos'),
    path('home/', views.home, name='home'),  # cartelera queda en /home/
    path('comprar_snack/<int:snack_id>/', views.comprar_snack, name='comprar_snack'),
]
