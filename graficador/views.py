from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from calculadora.forms_utils import bind_post, form_errors_message
from numerical_methods.Calculadora import Calculadora
from .forms import GraficadorForm


@require_GET
def vista_graficador(request):
    return render(request, 'graficador/graficador.html', {
        'titulo': 'Graficador',
        'paginaPrincipal': 'Graficador',
        'form': GraficadorForm(),
    })


@require_POST
def mostrar_grafico(request):
    form = GraficadorForm(bind_post(request.POST, GraficadorForm.HTML_MAP))
    context = {
        'titulo': 'Graficador',
        'paginaPrincipal': 'Graficador',
        'form': form,
    }
    if not form.is_valid():
        context['error'] = form_errors_message(form)
        return render(request, 'graficador/graficador.html', context)
    funcion = form.cleaned_data['funcion']
    try:
        grafico_base64 = Calculadora.generar_grafico(funcion, -10, 10, 7.25, 5)
    except (TypeError, ValueError) as exc:
        context.update({'funcion': funcion, 'error': str(exc)})
        return render(request, 'graficador/graficador.html', context)
    context.update({
        'existeResultado': True,
        'existeTabla': False,
        'existeGrafico': True,
        'existeTeoria': False,
        'resultado': True,
        'graficoBase64': grafico_base64,
        'funcion': funcion,
    })
    return render(request, 'graficador/graficador.html', context)
