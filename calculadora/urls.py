from django.contrib import admin
from django.urls import path, include

from app_calculadora.health import healthcheck

urlpatterns = [
    path('admin/', admin.site.urls),
    path('healthz/', healthcheck, name='healthz'),
    path('', include(('app_calculadora.urls', 'app_calculadora'), namespace='inicio')),
    path('conversion/', include(('app_conversion.urls', 'app_conversion'), namespace='conversion')),
    path('raices/', include(('app_raices.urls', 'app_raices'), namespace='raices')),
    path('derivadas/', include(('app_derivadas.urls', 'app_derivadas'), namespace='derivadas')),
    path('evaluador/', include(('app_evaluador.urls', 'app_evaluador'), namespace='evaluador')),
    path('integrales/', include(('app_integrales.urls', 'app_integrales'), namespace='integrales')),
    path('matrices/', include(('app_matrices.urls', 'app_matrices'), namespace='matrices')),
    path('', include(('graficador.urls', 'graficador'), namespace='graficador')),
]
