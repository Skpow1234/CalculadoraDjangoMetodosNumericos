from django.urls import path
from . import views

app_name = 'matrices'

urlpatterns = [
    path('', views.vista_matrices, name='matrices'),
    path('guardar/', views.guardar_matrices, name='guardar_matrices'),
    path('calcular/', views.mostrar_calculo_matrices, name='calcular_matrices'),
]
