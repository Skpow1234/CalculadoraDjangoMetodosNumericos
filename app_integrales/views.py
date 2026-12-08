from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from calculadora.forms_utils import bind_post, form_errors_message
from numerical_methods.Calculadora import Calculadora
from .forms import IntegralForm, MonteCarloForm

objCalculadora = Calculadora()


def _base_page(titulo, secundaria, form=None, extra=None):
    data = {
        'titulo': titulo,
        'paginaPrincipal': 'Integrales',
        'paginaSecundaria': secundaria,
        'form': form,
    }
    if extra:
        data.update(extra)
    return data


@require_GET
def vista_integrales(request):
    return render(request, 'integrales/integrales.html', {
        'titulo': 'Integrales',
        'paginaPrincipal': 'Integrales',
    })


@require_GET
def vista_integracion_numerica_rectangulos(request):
    return render(
        request,
        'integrales/rectangulos.html',
        _base_page('Integracion por rectangulos', 'Integracion por rectangulos', IntegralForm()),
    )


@require_GET
def vista_integracion_numerica_trapecios(request):
    return render(
        request,
        'integrales/trapecios.html',
        _base_page('Integracion por trapecios', 'Integracion por trapecios', IntegralForm()),
    )


@require_GET
def vista_integracion_numerica_simpson1_3(request):
    return render(
        request,
        'integrales/simpson1_3.html',
        _base_page('Integracion por Simpson 1/3', 'Integracion por Simpson 1/3', IntegralForm()),
    )


@require_GET
def vista_integracion_numerica_simpson3_8(request):
    return render(
        request,
        'integrales/simpson3_8.html',
        _base_page('Integracion por Simpson 3/8', 'Integracion por Simpson 3/8', IntegralForm()),
    )


@require_GET
def vista_integracion_numerica_montecarlo(request):
    return render(
        request,
        'integrales/montecarlo.html',
        _base_page('Integracion por Montecarlo', 'Integracion por Montecarlo', MonteCarloForm()),
    )


def _contexto_resultado(titulo, secundaria, funcion, a, b, cantidad, resultado, grafico, cantidad_key):
    return {
        'titulo': titulo,
        'paginaPrincipal': 'Integrales',
        'paginaSecundaria': secundaria,
        'existeResultado': resultado is not None,
        'existeTabla': False,
        'existeGrafico': True,
        'graficoBase64': grafico,
        'existeTeoria': True,
        'resultado': resultado,
        'funcion': funcion,
        'extremoIzquierdo': a,
        'extremoDerecho': b,
        cantidad_key: cantidad,
    }


@require_POST
def mostrar_calculo_integracion_numerica_rectangulos(request):
    form = IntegralForm(bind_post(request.POST, IntegralForm.HTML_MAP))
    if not form.is_valid():
        return render(
            request,
            'integrales/rectangulos.html',
            _base_page('Integracion por rectangulos', 'Integracion por rectangulos', form, {'error': form_errors_message(form)}),
        )
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['extremo_izquierdo']
    b = form.cleaned_data['extremo_derecho']
    n = form.cleaned_data['cantidad_divisiones']
    try:
        resultado = {
            'Extremo izquierdo': objCalculadora.calcular_integral_numerica('izq', funcion, a, b, n),
            'Punto medio': objCalculadora.calcular_integral_numerica('med', funcion, a, b, n),
            'Extremo derecho': objCalculadora.calcular_integral_numerica('der', funcion, a, b, n),
        }
        grafico = Calculadora.generar_grafico(funcion, a, b)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        return render(
            request,
            'integrales/rectangulos.html',
            _base_page('Integracion por rectangulos', 'Integracion por rectangulos', form, {
                'error': str(exc), 'funcion': funcion, 'extremoIzquierdo': a, 'extremoDerecho': b, 'cantidadDivisiones': n,
            }),
        )
    return render(
        request,
        'integrales/rectangulos.html',
        _contexto_resultado('Integracion por rectangulos', 'Integracion por rectangulos', funcion, a, b, n, resultado, grafico, 'cantidadDivisiones'),
    )


@require_POST
def mostrar_calculo_integracion_numerica_trapecios(request):
    form = IntegralForm(bind_post(request.POST, IntegralForm.HTML_MAP))
    if not form.is_valid():
        return render(
            request,
            'integrales/trapecios.html',
            _base_page('Integracion por trapecios', 'Integracion por trapecios', form, {'error': form_errors_message(form)}),
        )
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['extremo_izquierdo']
    b = form.cleaned_data['extremo_derecho']
    n = form.cleaned_data['cantidad_divisiones']
    try:
        resultado = objCalculadora.calcular_integral_numerica('trapecios', funcion, a, b, n)
        grafico = Calculadora.generar_grafico(funcion, a, b)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        return render(
            request,
            'integrales/trapecios.html',
            _base_page('Integracion por trapecios', 'Integracion por trapecios', form, {'error': str(exc)}),
        )
    return render(
        request,
        'integrales/trapecios.html',
        _contexto_resultado('Integracion por trapecios', 'Integracion por trapecios', funcion, a, b, n, resultado, grafico, 'cantidadDivisiones'),
    )


@require_POST
def mostrar_calculo_integracion_numerica_simpson1_3(request):
    form = IntegralForm(bind_post(request.POST, IntegralForm.HTML_MAP))
    if not form.is_valid():
        return render(
            request,
            'integrales/simpson1_3.html',
            _base_page('Integracion por Simpson 1/3', 'Integracion por Simpson 1/3', form, {'error': form_errors_message(form)}),
        )
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['extremo_izquierdo']
    b = form.cleaned_data['extremo_derecho']
    n = form.cleaned_data['cantidad_divisiones']
    try:
        resultado = objCalculadora.calcular_integral_numerica('simpson 1/3', funcion, a, b, n)
        grafico = Calculadora.generar_grafico(funcion, a, b)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        return render(
            request,
            'integrales/simpson1_3.html',
            _base_page('Integracion por Simpson 1/3', 'Integracion por Simpson 1/3', form, {'error': str(exc)}),
        )
    return render(
        request,
        'integrales/simpson1_3.html',
        _contexto_resultado('Integracion por Simpson 1/3', 'Integracion por Simpson 1/3', funcion, a, b, n, resultado, grafico, 'cantidadDivisiones'),
    )


@require_POST
def mostrar_calculo_integracion_numerica_simpson3_8(request):
    form = IntegralForm(bind_post(request.POST, IntegralForm.HTML_MAP))
    if not form.is_valid():
        return render(
            request,
            'integrales/simpson3_8.html',
            _base_page('Integracion por Simpson 3/8', 'Integracion por Simpson 3/8', form, {'error': form_errors_message(form)}),
        )
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['extremo_izquierdo']
    b = form.cleaned_data['extremo_derecho']
    n = form.cleaned_data['cantidad_divisiones']
    try:
        resultado = objCalculadora.calcular_integral_numerica('simpson 3/8', funcion, a, b, n)
        grafico = Calculadora.generar_grafico(funcion, a, b)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        return render(
            request,
            'integrales/simpson3_8.html',
            _base_page('Integracion por Simpson 3/8', 'Integracion por Simpson 3/8', form, {'error': str(exc)}),
        )
    return render(
        request,
        'integrales/simpson3_8.html',
        _contexto_resultado('Integracion por Simpson 3/8', 'Integracion por Simpson 3/8', funcion, a, b, n, resultado, grafico, 'cantidadDivisiones'),
    )


@require_POST
def mostrar_calculo_integracion_numerica_montecarlo(request):
    form = MonteCarloForm(bind_post(request.POST, MonteCarloForm.HTML_MAP))
    if not form.is_valid():
        return render(
            request,
            'integrales/montecarlo.html',
            _base_page('Integracion por Montecarlo', 'Integracion por Montecarlo', form, {'error': form_errors_message(form)}),
        )
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['extremo_izquierdo']
    b = form.cleaned_data['extremo_derecho']
    n = form.cleaned_data['cantidad_puntos']
    try:
        resultado = objCalculadora.calcular_integral_numerica('montecarlo', funcion, a, b, n)
        grafico = Calculadora.generar_grafico(funcion, a, b)
    except (TypeError, ValueError, ZeroDivisionError) as exc:
        return render(
            request,
            'integrales/montecarlo.html',
            _base_page('Integracion por Montecarlo', 'Integracion por Montecarlo', form, {'error': str(exc)}),
        )
    return render(
        request,
        'integrales/montecarlo.html',
        _contexto_resultado('Integracion por Montecarlo', 'Integracion por Montecarlo', funcion, a, b, n, resultado, grafico, 'cantidadPuntos'),
    )
