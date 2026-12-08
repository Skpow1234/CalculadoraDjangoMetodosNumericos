from django.urls import path
from . import views

app_name = 'graficador'

urlpatterns = [
    path('graficador/', views.vista_graficador, name='graficador'),
    path('graficador/graficar/', views.mostrar_grafico, name='graficar'),
]
