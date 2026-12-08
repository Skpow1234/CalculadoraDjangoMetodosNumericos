from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from calculadora.forms_utils import bind_post, form_errors_message
from numerical_methods.Utilidad import Utilidad
from .forms import EvaluadorForm


@require_GET
def vista_evaluador(request):
    return render(request, 'evaluador/evaluador.html', {
        'titulo': 'Evaluador',
        'paginaPrincipal': 'Evaluador',
        'teoria': False,
        'form': EvaluadorForm(),
    })


@require_POST
def mostrar_calculo_evaluador(request):
    form = EvaluadorForm(bind_post(request.POST, EvaluadorForm.HTML_MAP))
    context = {
        'titulo': 'Evaluador',
        'paginaPrincipal': 'Evaluador',
        'teoria': False,
        'form': form,
    }
    if not form.is_valid():
        context['error'] = form_errors_message(form)
        return render(request, 'evaluador/evaluador.html', context)
    funcion = form.cleaned_data['funcion']
    numero = form.cleaned_data['numero']
    try:
        resultado = Utilidad.evaluar_expresion(
            float(numero),
            Utilidad.formatear_expresion(funcion),
        )
    except (TypeError, ValueError) as exc:
        context.update({'funcion': funcion, 'numero': numero, 'error': str(exc)})
        return render(request, 'evaluador/evaluador.html', context)
    context.update({
        'funcion': funcion,
        'numero': numero,
        'resultado': resultado,
    })
    return render(request, 'evaluador/evaluador.html', context)
