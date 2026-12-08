from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST

from calculadora.forms_utils import bind_post, form_errors_message
from numerical_methods.Calculadora import Calculadora
from .forms import IntervaloRaizForm, NewtonRaphsonForm, PolinomioForm

objCalculadora = Calculadora()


def _page(titulo, secundaria, form=None, extra=None):
    data = {
        'titulo': titulo,
        'paginaPrincipal': 'Raices',
        'paginaSecundaria': secundaria,
        'form': form,
    }
    if extra:
        data.update(extra)
    return data


@require_GET
def vista_raices(request):
    return render(request, 'raices/raices.html', {
        'titulo': 'Raices',
        'paginaPrincipal': 'Raices',
    })


@require_GET
def vista_raices_biseccion(request):
    return render(request, 'raices/biseccion.html', _page('Biseccion', 'Biseccion', IntervaloRaizForm()))


@require_GET
def vista_raices_falsa_posicion(request):
    return render(request, 'raices/falsa_posicion.html', _page('Falsa posicion', 'Falsa posicion', IntervaloRaizForm()))


@require_GET
def vista_raices_newton_raphson(request):
    return render(request, 'raices/newton_raphson.html', _page('Newton Raphson', 'Newton Raphson', NewtonRaphsonForm()))


@require_GET
def vista_raices_secante(request):
    return render(request, 'raices/secante.html', _page('Secante', 'Secante', IntervaloRaizForm()))


@require_GET
def vista_raices_polinomio(request):
    return render(request, 'raices/polinomio.html', _page('Polinomio', 'Polinomio', PolinomioForm()))


@require_POST
def mostrar_calculo_biseccion(request):
    form = IntervaloRaizForm(bind_post(request.POST, IntervaloRaizForm.HTML_MAP))
    if not form.is_valid():
        return render(request, 'raices/biseccion.html', _page('Biseccion', 'Biseccion', form, {'error': form_errors_message(form)}))
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['limite_inferior']
    b = form.cleaned_data['limite_superior']
    err = form.cleaned_data['error_tolerado']
    grafico_base64 = None
    try:
        tabla = objCalculadora.calcular_raices('biseccion', funcion, a, b, err)
        if tabla is not None:
            grafico_base64 = Calculadora.generar_grafico(funcion, -2 * tabla[-1][1], 2 * tabla[-1][1])
    except (TypeError, ValueError, ZeroDivisionError, IndexError) as exc:
        return render(request, 'raices/biseccion.html', _page('Biseccion', 'Biseccion', form, {'error': str(exc), 'funcion': funcion}))
    return render(request, 'raices/biseccion.html', {
        'titulo': 'Biseccion',
        'paginaPrincipal': 'Raices',
        'paginaSecundaria': 'Biseccion',
        'existeResultado': tabla is not None,
        'existeTabla': True,
        'existeGrafico': True,
        'graficoBase64': grafico_base64,
        'existeTeoria': True,
        'funcion': funcion,
        'limiteInferior': a,
        'limiteSuperior': b,
        'errorTolerado': err,
        'raizResultado': tabla[-1][5] if tabla else None,
        'errorResultado': tabla[-1][-1] if tabla else None,
        'tablaResultado': tabla,
        'form': form,
    })


@require_POST
def mostrar_calculo_falsa_posicion(request):
    form = IntervaloRaizForm(bind_post(request.POST, IntervaloRaizForm.HTML_MAP))
    if not form.is_valid():
        return render(request, 'raices/falsa_posicion.html', _page('Falsa Posicion', 'Falsa Posicion', form, {'error': form_errors_message(form)}))
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['limite_inferior']
    b = form.cleaned_data['limite_superior']
    err = form.cleaned_data['error_tolerado']
    grafico_base64 = None
    try:
        tabla = objCalculadora.calcular_raices('regla falsa', funcion, a, b, err)
        if tabla is not None:
            grafico_base64 = Calculadora.generar_grafico(funcion, -2 * tabla[-1][1], 2 * tabla[-1][1])
    except (TypeError, ValueError, ZeroDivisionError, IndexError) as exc:
        return render(request, 'raices/falsa_posicion.html', _page('Falsa Posicion', 'Falsa Posicion', form, {'error': str(exc)}))
    return render(request, 'raices/falsa_posicion.html', {
        'titulo': 'Falsa Posicion',
        'paginaPrincipal': 'Raices',
        'paginaSecundaria': 'Falsa Posicion',
        'existeResultado': tabla is not None,
        'existeTabla': True,
        'existeGrafico': True,
        'graficoBase64': grafico_base64,
        'existeTeoria': True,
        'funcion': funcion,
        'limiteInferior': a,
        'limiteSuperior': b,
        'errorTolerado': err,
        'raizResultado': tabla[-1][5] if tabla else None,
        'errorResultado': tabla[-1][-1] if tabla else None,
        'tablaResultado': tabla,
        'form': form,
    })


@require_POST
def mostrar_calculo_newton_raphson(request):
    form = NewtonRaphsonForm(bind_post(request.POST, NewtonRaphsonForm.HTML_MAP))
    if not form.is_valid():
        return render(request, 'raices/newton_raphson.html', _page('Newton Raphson', 'Newton Raphson', form, {'error': form_errors_message(form)}))
    funcion = form.cleaned_data['funcion']
    x0 = form.cleaned_data['punto_inicial']
    err = form.cleaned_data['error_tolerado']
    grafico_base64 = None
    try:
        tabla = objCalculadora.calcular_raices('newton raphson', funcion, x0, 0, err)
        if tabla is not None:
            grafico_base64 = Calculadora.generar_grafico(funcion, -2 * tabla[-1][1], 2 * tabla[-1][1])
    except (TypeError, ValueError, ZeroDivisionError, IndexError) as exc:
        return render(request, 'raices/newton_raphson.html', _page('Newton Raphson', 'Newton Raphson', form, {'error': str(exc)}))
    return render(request, 'raices/newton_raphson.html', {
        'titulo': 'Newton Raphson',
        'paginaPrincipal': 'Raices',
        'paginaSecundaria': 'Newton Raphson',
        'existeResultado': tabla is not None,
        'existeTabla': True,
        'existeGrafico': True,
        'graficoBase64': grafico_base64,
        'existeTeoria': True,
        'funcion': funcion,
        'puntoInicial': x0,
        'errorTolerado': err,
        'raizResultado': tabla[-1][1] if tabla else None,
        'errorResultado': tabla[-1][-1] if tabla else None,
        'tablaResultado': tabla,
        'form': form,
    })


@require_POST
def mostrar_calculo_secante(request):
    form = IntervaloRaizForm(bind_post(request.POST, IntervaloRaizForm.HTML_MAP))
    if not form.is_valid():
        return render(request, 'raices/secante.html', _page('Secante', 'Secante', form, {'error': form_errors_message(form)}))
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['limite_inferior']
    b = form.cleaned_data['limite_superior']
    err = form.cleaned_data['error_tolerado']
    grafico_base64 = None
    try:
        tabla = objCalculadora.calcular_raices('secante', funcion, a, b, err)
        if tabla is not None:
            grafico_base64 = Calculadora.generar_grafico(funcion, -2 * tabla[-1][1], 2 * tabla[-1][1])
    except (TypeError, ValueError, ZeroDivisionError, IndexError) as exc:
        return render(request, 'raices/secante.html', _page('Secante', 'Secante', form, {'error': str(exc)}))
    return render(request, 'raices/secante.html', {
        'titulo': 'Secante',
        'paginaPrincipal': 'Raices',
        'paginaSecundaria': 'Secante',
        'existeResultado': tabla is not None,
        'existeTabla': True,
        'existeGrafico': True,
        'graficoBase64': grafico_base64,
        'existeTeoria': True,
        'funcion': funcion,
        'limiteInferior': a,
        'limiteSuperior': b,
        'errorTolerado': err,
        'raizResultado': tabla[-1][5] if tabla else None,
        'errorResultado': tabla[-1][-1] if tabla else None,
        'tablaResultado': tabla,
        'form': form,
    })


@require_POST
def mostrar_calculo_polinomio(request):
    form = PolinomioForm(bind_post(request.POST, PolinomioForm.HTML_MAP))
    if not form.is_valid():
        return render(request, 'raices/polinomio.html', _page('Polinomio', 'Polinomio', form, {'error': form_errors_message(form)}))
    funcion = form.cleaned_data['funcion']
    grafico_base64 = None
    try:
        tabla = objCalculadora.calcular_raices('polinomio', funcion, 0, 0, 0)
        if tabla is not None:
            grafico_base64 = Calculadora.generar_grafico(funcion)
    except (TypeError, ValueError, ZeroDivisionError, IndexError) as exc:
        return render(request, 'raices/polinomio.html', _page('Polinomio', 'Polinomio', form, {'error': str(exc)}))
    return render(request, 'raices/polinomio.html', {
        'titulo': 'Polinomio',
        'paginaPrincipal': 'Raices',
        'paginaSecundaria': 'Polinomio',
        'existeResultado': tabla is not None,
        'existeTabla': False,
        'existeGrafico': True,
        'graficoBase64': grafico_base64,
        'existeTeoria': True,
        'funcion': funcion,
        'tablaResultado': tabla,
        'form': form,
    })
