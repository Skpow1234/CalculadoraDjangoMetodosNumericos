from django.views.decorators.http import require_GET, require_POST

from calculadora.forms_utils import bind_post, form_errors_message
from calculadora.rate_limit import rate_limit, run_with_timeout
from calculadora.view_helpers import render_page, render_result
from numerical_methods.Calculadora import Calculadora
from numerical_methods.Utilidad import Utilidad
from .forms import DerivadaNumericaForm, DerivadaSimbolicaForm

objCalculadora = Calculadora()


@require_GET
def vista_derivadas(request):
    return render_page(request, 'derivadas/derivadas.html', 'Derivadas', 'Derivadas')


@require_GET
def vista_derivada_numerica(request):
    return render_page(
        request, 'derivadas/derivada_numerica.html', 'Derivada numerica', 'Derivadas',
        'Derivada numerica', form=DerivadaNumericaForm(),
    )


@require_GET
def vista_derivada_simbolica(request):
    return render_page(
        request, 'derivadas/derivada_simbolica.html', 'Derivada simbolica', 'Derivadas',
        'Derivada simbolica', form=DerivadaSimbolicaForm(),
    )


@require_POST
@rate_limit(max_calls=30, period_seconds=60)
def mostrar_calculo_derivada_numerica(request):
    form = DerivadaNumericaForm(bind_post(request.POST, DerivadaNumericaForm.HTML_MAP))
    if not form.is_valid():
        return render_page(
            request, 'derivadas/derivada_numerica.html', 'Derivada Numerica', 'Derivadas',
            'Derivada Numerica', form=form, error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    orden = form.cleaned_data['orden_derivada']
    numero = form.cleaned_data['numero']
    try:
        resultado = run_with_timeout(
            objCalculadora.calcular_derivada_numerica, 8, funcion, float(numero), int(orden),
        )
        grafico_base64 = None
        if resultado is not None:
            simbolica = objCalculadora.calcular_derivada_simbolica(funcion, int(orden))
            grafico_base64 = Calculadora.generar_grafico(simbolica)
    except (TimeoutError, TypeError, ValueError, ZeroDivisionError) as exc:
        return render_page(
            request, 'derivadas/derivada_numerica.html', 'Derivada Numerica', 'Derivadas',
            'Derivada Numerica', form=form, error=str(exc),
            funcion=funcion, ordenDerivada=orden, numero=numero,
        )
    return render_result(
        request,
        'derivadas/derivada_numerica.html',
        titulo='Derivada Numerica',
        pagina_principal='Derivadas',
        pagina_secundaria='Derivada Numerica',
        form=form,
        existe_resultado=resultado is not None,
        existe_tabla=False,
        existe_grafico=True,
        grafico_base64=grafico_base64,
        resultado=resultado,
        funcion=funcion,
        ordenDerivada=orden,
        numero=numero,
        error=None if resultado is not None else 'No se pudo calcular la derivada',
    )


@require_POST
@rate_limit(max_calls=20, period_seconds=60)
def mostrar_calculo_derivada_simbolica(request):
    form = DerivadaSimbolicaForm(bind_post(request.POST, DerivadaSimbolicaForm.HTML_MAP))
    if not form.is_valid():
        return render_page(
            request, 'derivadas/derivada_simbolica.html', 'Derivada Simbolica', 'Derivadas',
            'Derivada Simbolica', form=form, error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    orden = form.cleaned_data['orden_derivada']
    try:
        resultado = run_with_timeout(objCalculadora.calcular_derivada_simbolica, 8, funcion, int(orden))
        grafico_base64 = Calculadora.generar_grafico(resultado) if resultado is not None else None
        resultado_mostrar = (
            Utilidad.quitar_espacios(Utilidad.regular_expresion(resultado)) if resultado else None
        )
    except (TimeoutError, TypeError, ValueError) as exc:
        return render_page(
            request, 'derivadas/derivada_simbolica.html', 'Derivada Simbolica', 'Derivadas',
            'Derivada Simbolica', form=form, error=str(exc),
            funcion=funcion, ordenDerivada=orden,
        )
    return render_result(
        request,
        'derivadas/derivada_simbolica.html',
        titulo='Derivada Simbolica',
        pagina_principal='Derivadas',
        pagina_secundaria='Derivada Simbolica',
        form=form,
        existe_resultado=resultado is not None,
        existe_tabla=False,
        existe_grafico=True,
        grafico_base64=grafico_base64,
        resultado=resultado_mostrar,
        funcion=funcion,
        ordenDerivada=orden,
        error=None if resultado is not None else 'No se pudo calcular la derivada simbolica',
    )
