from django.views.decorators.http import require_GET, require_POST

from calculadora.forms_utils import bind_post, form_errors_message
from calculadora.rate_limit import rate_limit, run_with_timeout
from calculadora.view_helpers import render_page, render_result
from numerical_methods.Calculadora import Calculadora
from .forms import GraficadorForm


@require_GET
def vista_graficador(request):
    return render_page(
        request,
        'graficador/graficador.html',
        'Graficador',
        'Graficador',
        form=GraficadorForm(),
    )


@require_POST
@rate_limit(max_calls=15, period_seconds=60)
def mostrar_grafico(request):
    form = GraficadorForm(bind_post(request.POST, GraficadorForm.HTML_MAP))
    if not form.is_valid():
        return render_page(
            request,
            'graficador/graficador.html',
            'Graficador',
            'Graficador',
            form=form,
            error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    try:
        grafico_base64 = run_with_timeout(Calculadora.generar_grafico, 8, funcion, -10, 10, 7.25, 5)
    except TimeoutError as exc:
        return render_page(
            request,
            'graficador/graficador.html',
            'Graficador',
            'Graficador',
            form=form,
            funcion=funcion,
            error=str(exc),
        )
    except (TypeError, ValueError) as exc:
        return render_page(
            request,
            'graficador/graficador.html',
            'Graficador',
            'Graficador',
            form=form,
            funcion=funcion,
            error=str(exc),
        )
    return render_result(
        request,
        'graficador/graficador.html',
        titulo='Graficador',
        pagina_principal='Graficador',
        form=form,
        existe_resultado=True,
        existe_grafico=True,
        existe_teoria=False,
        resultado=True,
        grafico_base64=grafico_base64,
        funcion=funcion,
    )
