from django.urls import path
from . import views

app_name = 'evaluador'

urlpatterns = [
    path('', views.vista_evaluador, name='evaluador'),
    path('calcular/', views.mostrar_calculo_evaluador, name='evaluador_calcular'),
]
