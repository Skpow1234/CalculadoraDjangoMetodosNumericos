from django.views.decorators.http import require_GET, require_POST

from calculadora.forms_utils import bind_post, form_errors_message
from calculadora.rate_limit import rate_limit, run_with_timeout
from calculadora.view_helpers import render_page, render_result
from numerical_methods.Calculadora import Calculadora
from .forms import IntegralForm, MonteCarloForm

objCalculadora = Calculadora()


@require_GET
def vista_integrales(request):
    return render_page(request, 'integrales/integrales.html', 'Integrales', 'Integrales')


@require_GET
def vista_integracion_numerica_rectangulos(request):
    return render_page(
        request, 'integrales/rectangulos.html', 'Integracion por rectangulos', 'Integrales',
        'Integracion por rectangulos', form=IntegralForm(),
    )


@require_GET
def vista_integracion_numerica_trapecios(request):
    return render_page(
        request, 'integrales/trapecios.html', 'Integracion por trapecios', 'Integrales',
        'Integracion por trapecios', form=IntegralForm(),
    )


@require_GET
def vista_integracion_numerica_simpson1_3(request):
    return render_page(
        request, 'integrales/simpson1_3.html', 'Integracion por Simpson 1/3', 'Integrales',
        'Integracion por Simpson 1/3', form=IntegralForm(),
    )


@require_GET
def vista_integracion_numerica_simpson3_8(request):
    return render_page(
        request, 'integrales/simpson3_8.html', 'Integracion por Simpson 3/8', 'Integrales',
        'Integracion por Simpson 3/8', form=IntegralForm(),
    )


@require_GET
def vista_integracion_numerica_montecarlo(request):
    return render_page(
        request, 'integrales/montecarlo.html', 'Integracion por Montecarlo', 'Integrales',
        'Integracion por Montecarlo', form=MonteCarloForm(),
    )


def _integral_result(request, template, titulo, secundaria, form, funcion, a, b, cantidad, resultado, grafico, cantidad_key):
    return render_result(
        request,
        template,
        titulo=titulo,
        pagina_principal='Integrales',
        pagina_secundaria=secundaria,
        form=form,
        existe_resultado=resultado is not None,
        existe_tabla=False,
        existe_grafico=True,
        grafico_base64=grafico,
        resultado=resultado,
        funcion=funcion,
        extremoIzquierdo=a,
        extremoDerecho=b,
        **{cantidad_key: cantidad},
        error=None if resultado is not None else 'No se pudo calcular la integral',
    )


@require_POST
@rate_limit(max_calls=30, period_seconds=60)
def mostrar_calculo_integracion_numerica_rectangulos(request):
    form = IntegralForm(bind_post(request.POST, IntegralForm.HTML_MAP))
    if not form.is_valid():
        return render_page(
            request, 'integrales/rectangulos.html', 'Integracion por rectangulos', 'Integrales',
            'Integracion por rectangulos', form=form, error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['extremo_izquierdo']
    b = form.cleaned_data['extremo_derecho']
    n = form.cleaned_data['cantidad_divisiones']
    try:
        resultado = {
            'Extremo izquierdo': run_with_timeout(objCalculadora.calcular_integral_numerica, 8, 'izq', funcion, a, b, n),
            'Punto medio': run_with_timeout(objCalculadora.calcular_integral_numerica, 8, 'med', funcion, a, b, n),
            'Extremo derecho': run_with_timeout(objCalculadora.calcular_integral_numerica, 8, 'der', funcion, a, b, n),
        }
        grafico = run_with_timeout(Calculadora.generar_grafico, 8, funcion, a, b)
    except (TimeoutError, TypeError, ValueError, ZeroDivisionError) as exc:
        return render_page(
            request, 'integrales/rectangulos.html', 'Integracion por rectangulos', 'Integrales',
            'Integracion por rectangulos', form=form, error=str(exc),
            funcion=funcion, extremoIzquierdo=a, extremoDerecho=b, cantidadDivisiones=n,
        )
    return _integral_result(
        request, 'integrales/rectangulos.html', 'Integracion por rectangulos',
        'Integracion por rectangulos', form, funcion, a, b, n, resultado, grafico, 'cantidadDivisiones',
    )


@require_POST
@rate_limit(max_calls=30, period_seconds=60)
def mostrar_calculo_integracion_numerica_trapecios(request):
    form = IntegralForm(bind_post(request.POST, IntegralForm.HTML_MAP))
    if not form.is_valid():
        return render_page(
            request, 'integrales/trapecios.html', 'Integracion por trapecios', 'Integrales',
            'Integracion por trapecios', form=form, error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['extremo_izquierdo']
    b = form.cleaned_data['extremo_derecho']
    n = form.cleaned_data['cantidad_divisiones']
    try:
        resultado = run_with_timeout(objCalculadora.calcular_integral_numerica, 8, 'trapecios', funcion, a, b, n)
        grafico = run_with_timeout(Calculadora.generar_grafico, 8, funcion, a, b)
    except (TimeoutError, TypeError, ValueError, ZeroDivisionError) as exc:
        return render_page(
            request, 'integrales/trapecios.html', 'Integracion por trapecios', 'Integrales',
            'Integracion por trapecios', form=form, error=str(exc),
            funcion=funcion, extremoIzquierdo=a, extremoDerecho=b, cantidadDivisiones=n,
        )
    return _integral_result(
        request, 'integrales/trapecios.html', 'Integracion por trapecios',
        'Integracion por trapecios', form, funcion, a, b, n, resultado, grafico, 'cantidadDivisiones',
    )


@require_POST
@rate_limit(max_calls=30, period_seconds=60)
def mostrar_calculo_integracion_numerica_simpson1_3(request):
    form = IntegralForm(bind_post(request.POST, IntegralForm.HTML_MAP))
    if not form.is_valid():
        return render_page(
            request, 'integrales/simpson1_3.html', 'Integracion por Simpson 1/3', 'Integrales',
            'Integracion por Simpson 1/3', form=form, error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['extremo_izquierdo']
    b = form.cleaned_data['extremo_derecho']
    n = form.cleaned_data['cantidad_divisiones']
    try:
        resultado = run_with_timeout(objCalculadora.calcular_integral_numerica, 8, 'simpson 1/3', funcion, a, b, n)
        grafico = run_with_timeout(Calculadora.generar_grafico, 8, funcion, a, b)
    except (TimeoutError, TypeError, ValueError, ZeroDivisionError) as exc:
        return render_page(
            request, 'integrales/simpson1_3.html', 'Integracion por Simpson 1/3', 'Integrales',
            'Integracion por Simpson 1/3', form=form, error=str(exc),
            funcion=funcion, extremoIzquierdo=a, extremoDerecho=b, cantidadDivisiones=n,
        )
    return _integral_result(
        request, 'integrales/simpson1_3.html', 'Integracion por Simpson 1/3',
        'Integracion por Simpson 1/3', form, funcion, a, b, n, resultado, grafico, 'cantidadDivisiones',
    )


@require_POST
@rate_limit(max_calls=30, period_seconds=60)
def mostrar_calculo_integracion_numerica_simpson3_8(request):
    form = IntegralForm(bind_post(request.POST, IntegralForm.HTML_MAP))
    if not form.is_valid():
        return render_page(
            request, 'integrales/simpson3_8.html', 'Integracion por Simpson 3/8', 'Integrales',
            'Integracion por Simpson 3/8', form=form, error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['extremo_izquierdo']
    b = form.cleaned_data['extremo_derecho']
    n = form.cleaned_data['cantidad_divisiones']
    try:
        resultado = run_with_timeout(objCalculadora.calcular_integral_numerica, 8, 'simpson 3/8', funcion, a, b, n)
        grafico = run_with_timeout(Calculadora.generar_grafico, 8, funcion, a, b)
    except (TimeoutError, TypeError, ValueError, ZeroDivisionError) as exc:
        return render_page(
            request, 'integrales/simpson3_8.html', 'Integracion por Simpson 3/8', 'Integrales',
            'Integracion por Simpson 3/8', form=form, error=str(exc),
            funcion=funcion, extremoIzquierdo=a, extremoDerecho=b, cantidadDivisiones=n,
        )
    return _integral_result(
        request, 'integrales/simpson3_8.html', 'Integracion por Simpson 3/8',
        'Integracion por Simpson 3/8', form, funcion, a, b, n, resultado, grafico, 'cantidadDivisiones',
    )


@require_POST
@rate_limit(max_calls=12, period_seconds=60)
def mostrar_calculo_integracion_numerica_montecarlo(request):
    form = MonteCarloForm(bind_post(request.POST, MonteCarloForm.HTML_MAP))
    if not form.is_valid():
        return render_page(
            request, 'integrales/montecarlo.html', 'Integracion por Montecarlo', 'Integrales',
            'Integracion por Montecarlo', form=form, error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['extremo_izquierdo']
    b = form.cleaned_data['extremo_derecho']
    n = form.cleaned_data['cantidad_puntos']
    try:
        resultado = run_with_timeout(
            objCalculadora.calcular_integral_numerica, 10, 'montecarlo', funcion, a, b, n,
        )
        grafico = run_with_timeout(Calculadora.generar_grafico, 8, funcion, a, b)
    except (TimeoutError, TypeError, ValueError, ZeroDivisionError) as exc:
        return render_page(
            request, 'integrales/montecarlo.html', 'Integracion por Montecarlo', 'Integrales',
            'Integracion por Montecarlo', form=form, error=str(exc),
            funcion=funcion, extremoIzquierdo=a, extremoDerecho=b, cantidadPuntos=n,
        )
    return _integral_result(
        request, 'integrales/montecarlo.html', 'Integracion por Montecarlo',
        'Integracion por Montecarlo', form, funcion, a, b, n, resultado, grafico, 'cantidadPuntos',
    )
