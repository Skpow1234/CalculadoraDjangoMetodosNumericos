from django.urls import path
from django.views.generic import RedirectView
from . import views

app_name = 'raices'

urlpatterns = [
    path('', views.vista_raices, name='raices'),
    path('biseccion/', views.vista_raices_biseccion, name='biseccion'),
    path('falsa_posicion/', views.vista_raices_falsa_posicion, name='falsa_posicion'),
    path('newton_raphson/', views.vista_raices_newton_raphson, name='newton_raphson'),
    path('secante/', views.vista_raices_secante, name='secante'),
    path('polinomio/', views.vista_raices_polinomio, name='polinomio'),
    path('biseccion/calcular/', views.mostrar_calculo_biseccion, name='calcular_biseccion'),
    path('falsa_posicion/calcular/', views.mostrar_calculo_falsa_posicion, name='calcular_falsa_posicion'),
    path('newton_raphson/calcular/', views.mostrar_calculo_newton_raphson, name='calcular_newton_raphson'),
    path('secante/calcular/', views.mostrar_calculo_secante, name='calcular_secante'),
    path('polinomio/calcular/', views.mostrar_calculo_polinomio, name='calcular_polinomio'),
    # Backwards-compatible redirects for the old misspelling
    path(
        'newthon_raphson/',
        RedirectView.as_view(pattern_name='raices:newton_raphson', permanent=True),
    ),
    path(
        'newthon_raphson/calcular/',
        RedirectView.as_view(pattern_name='raices:calcular_newton_raphson', permanent=True),
    ),
]
