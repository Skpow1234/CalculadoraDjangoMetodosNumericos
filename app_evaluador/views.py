from django.views.decorators.http import require_GET, require_POST

from calculadora.forms_utils import bind_post, form_errors_message
from calculadora.rate_limit import rate_limit
from calculadora.view_helpers import render_page, render_result
from numerical_methods.Utilidad import Utilidad
from .forms import EvaluadorForm


@require_GET
def vista_evaluador(request):
    return render_page(
        request, 'evaluador/evaluador.html', 'Evaluador', 'Evaluador',
        form=EvaluadorForm(), teoria=False,
    )


@require_POST
@rate_limit(max_calls=40, period_seconds=60)
def mostrar_calculo_evaluador(request):
    form = EvaluadorForm(bind_post(request.POST, EvaluadorForm.HTML_MAP))
    if not form.is_valid():
        return render_page(
            request, 'evaluador/evaluador.html', 'Evaluador', 'Evaluador',
            form=form, teoria=False, error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    numero = form.cleaned_data['numero']
    try:
        resultado = Utilidad.evaluar_expresion(
            float(numero),
            Utilidad.formatear_expresion(funcion),
        )
    except (TypeError, ValueError) as exc:
        return render_page(
            request, 'evaluador/evaluador.html', 'Evaluador', 'Evaluador',
            form=form, teoria=False, error=str(exc), funcion=funcion, numero=numero,
        )
    return render_result(
        request,
        'evaluador/evaluador.html',
        titulo='Evaluador',
        pagina_principal='Evaluador',
        form=form,
        existe_resultado=resultado is not None,
        existe_teoria=False,
        teoria=False,
        funcion=funcion,
        numero=numero,
        resultado=resultado,
        error=None if resultado is not None else 'No se pudo evaluar la expresion',
    )
