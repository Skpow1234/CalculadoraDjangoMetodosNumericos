from django.views.decorators.http import require_GET, require_POST

from calculadora.forms_utils import bind_post, form_errors_message
from calculadora.rate_limit import rate_limit, run_with_timeout
from calculadora.view_helpers import render_page, render_result
from numerical_methods.Calculadora import Calculadora
from .forms import IntervaloRaizForm, NewtonRaphsonForm, PolinomioForm

objCalculadora = Calculadora()


@require_GET
def vista_raices(request):
    return render_page(request, 'raices/raices.html', 'Raices', 'Raices')


@require_GET
def vista_raices_biseccion(request):
    return render_page(
        request, 'raices/biseccion.html', 'Biseccion', 'Raices', 'Biseccion', form=IntervaloRaizForm(),
    )


@require_GET
def vista_raices_falsa_posicion(request):
    return render_page(
        request, 'raices/falsa_posicion.html', 'Falsa posicion', 'Raices', 'Falsa posicion', form=IntervaloRaizForm(),
    )


@require_GET
def vista_raices_newton_raphson(request):
    return render_page(
        request, 'raices/newton_raphson.html', 'Newton Raphson', 'Raices', 'Newton Raphson', form=NewtonRaphsonForm(),
    )


@require_GET
def vista_raices_secante(request):
    return render_page(
        request, 'raices/secante.html', 'Secante', 'Raices', 'Secante', form=IntervaloRaizForm(),
    )


@require_GET
def vista_raices_polinomio(request):
    return render_page(
        request, 'raices/polinomio.html', 'Polinomio', 'Raices', 'Polinomio', form=PolinomioForm(),
    )


def _raiz_error(request, template, titulo, secundaria, form, **extra):
    return render_page(
        request, template, titulo, 'Raices', secundaria, form=form, **extra,
    )


@require_POST
@rate_limit(max_calls=25, period_seconds=60)
def mostrar_calculo_biseccion(request):
    form = IntervaloRaizForm(bind_post(request.POST, IntervaloRaizForm.HTML_MAP))
    if not form.is_valid():
        return _raiz_error(
            request, 'raices/biseccion.html', 'Biseccion', 'Biseccion', form,
            error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['limite_inferior']
    b = form.cleaned_data['limite_superior']
    err = form.cleaned_data['error_tolerado']
    try:
        tabla = run_with_timeout(objCalculadora.calcular_raices, 8, 'biseccion', funcion, a, b, err)
        grafico_base64 = None
        if tabla is not None:
            grafico_base64 = Calculadora.generar_grafico(funcion, -2 * tabla[-1][1], 2 * tabla[-1][1])
    except (TimeoutError, TypeError, ValueError, ZeroDivisionError, IndexError) as exc:
        return _raiz_error(
            request, 'raices/biseccion.html', 'Biseccion', 'Biseccion', form,
            error=str(exc), funcion=funcion, limiteInferior=a, limiteSuperior=b, errorTolerado=err,
        )
    return render_result(
        request,
        'raices/biseccion.html',
        titulo='Biseccion',
        pagina_principal='Raices',
        pagina_secundaria='Biseccion',
        form=form,
        existe_resultado=tabla is not None,
        existe_tabla=True,
        existe_grafico=True,
        grafico_base64=grafico_base64,
        funcion=funcion,
        limiteInferior=a,
        limiteSuperior=b,
        errorTolerado=err,
        raizResultado=tabla[-1][5] if tabla else None,
        errorResultado=tabla[-1][-1] if tabla else None,
        tablaResultado=tabla,
        error=None if tabla is not None else 'No se encontro raiz en el intervalo',
    )


@require_POST
@rate_limit(max_calls=25, period_seconds=60)
def mostrar_calculo_falsa_posicion(request):
    form = IntervaloRaizForm(bind_post(request.POST, IntervaloRaizForm.HTML_MAP))
    if not form.is_valid():
        return _raiz_error(
            request, 'raices/falsa_posicion.html', 'Falsa Posicion', 'Falsa Posicion', form,
            error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['limite_inferior']
    b = form.cleaned_data['limite_superior']
    err = form.cleaned_data['error_tolerado']
    try:
        tabla = run_with_timeout(objCalculadora.calcular_raices, 8, 'regla falsa', funcion, a, b, err)
        grafico_base64 = None
        if tabla is not None:
            grafico_base64 = Calculadora.generar_grafico(funcion, -2 * tabla[-1][1], 2 * tabla[-1][1])
    except (TimeoutError, TypeError, ValueError, ZeroDivisionError, IndexError) as exc:
        return _raiz_error(
            request, 'raices/falsa_posicion.html', 'Falsa Posicion', 'Falsa Posicion', form,
            error=str(exc), funcion=funcion, limiteInferior=a, limiteSuperior=b, errorTolerado=err,
        )
    return render_result(
        request,
        'raices/falsa_posicion.html',
        titulo='Falsa Posicion',
        pagina_principal='Raices',
        pagina_secundaria='Falsa Posicion',
        form=form,
        existe_resultado=tabla is not None,
        existe_tabla=True,
        existe_grafico=True,
        grafico_base64=grafico_base64,
        funcion=funcion,
        limiteInferior=a,
        limiteSuperior=b,
        errorTolerado=err,
        raizResultado=tabla[-1][5] if tabla else None,
        errorResultado=tabla[-1][-1] if tabla else None,
        tablaResultado=tabla,
        error=None if tabla is not None else 'No se encontro raiz en el intervalo',
    )


@require_POST
@rate_limit(max_calls=25, period_seconds=60)
def mostrar_calculo_newton_raphson(request):
    form = NewtonRaphsonForm(bind_post(request.POST, NewtonRaphsonForm.HTML_MAP))
    if not form.is_valid():
        return _raiz_error(
            request, 'raices/newton_raphson.html', 'Newton Raphson', 'Newton Raphson', form,
            error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    x0 = form.cleaned_data['punto_inicial']
    err = form.cleaned_data['error_tolerado']
    try:
        tabla = run_with_timeout(objCalculadora.calcular_raices, 8, 'newton raphson', funcion, x0, 0, err)
        grafico_base64 = None
        if tabla is not None:
            grafico_base64 = Calculadora.generar_grafico(funcion, -2 * tabla[-1][1], 2 * tabla[-1][1])
    except (TimeoutError, TypeError, ValueError, ZeroDivisionError, IndexError) as exc:
        return _raiz_error(
            request, 'raices/newton_raphson.html', 'Newton Raphson', 'Newton Raphson', form,
            error=str(exc), funcion=funcion, puntoInicial=x0, errorTolerado=err,
        )
    return render_result(
        request,
        'raices/newton_raphson.html',
        titulo='Newton Raphson',
        pagina_principal='Raices',
        pagina_secundaria='Newton Raphson',
        form=form,
        existe_resultado=tabla is not None,
        existe_tabla=True,
        existe_grafico=True,
        grafico_base64=grafico_base64,
        funcion=funcion,
        puntoInicial=x0,
        errorTolerado=err,
        raizResultado=tabla[-1][1] if tabla else None,
        errorResultado=tabla[-1][-1] if tabla else None,
        tablaResultado=tabla,
        error=None if tabla is not None else 'El metodo no convergio',
    )


@require_POST
@rate_limit(max_calls=25, period_seconds=60)
def mostrar_calculo_secante(request):
    form = IntervaloRaizForm(bind_post(request.POST, IntervaloRaizForm.HTML_MAP))
    if not form.is_valid():
        return _raiz_error(
            request, 'raices/secante.html', 'Secante', 'Secante', form,
            error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    a = form.cleaned_data['limite_inferior']
    b = form.cleaned_data['limite_superior']
    err = form.cleaned_data['error_tolerado']
    try:
        tabla = run_with_timeout(objCalculadora.calcular_raices, 8, 'secante', funcion, a, b, err)
        grafico_base64 = None
        if tabla is not None:
            grafico_base64 = Calculadora.generar_grafico(funcion, -2 * tabla[-1][1], 2 * tabla[-1][1])
    except (TimeoutError, TypeError, ValueError, ZeroDivisionError, IndexError) as exc:
        return _raiz_error(
            request, 'raices/secante.html', 'Secante', 'Secante', form,
            error=str(exc), funcion=funcion, limiteInferior=a, limiteSuperior=b, errorTolerado=err,
        )
    return render_result(
        request,
        'raices/secante.html',
        titulo='Secante',
        pagina_principal='Raices',
        pagina_secundaria='Secante',
        form=form,
        existe_resultado=tabla is not None,
        existe_tabla=True,
        existe_grafico=True,
        grafico_base64=grafico_base64,
        funcion=funcion,
        limiteInferior=a,
        limiteSuperior=b,
        errorTolerado=err,
        raizResultado=tabla[-1][5] if tabla else None,
        errorResultado=tabla[-1][-1] if tabla else None,
        tablaResultado=tabla,
        error=None if tabla is not None else 'El metodo no convergio',
    )


@require_POST
@rate_limit(max_calls=20, period_seconds=60)
def mostrar_calculo_polinomio(request):
    form = PolinomioForm(bind_post(request.POST, PolinomioForm.HTML_MAP))
    if not form.is_valid():
        return _raiz_error(
            request, 'raices/polinomio.html', 'Polinomio', 'Polinomio', form,
            error=form_errors_message(form),
        )
    funcion = form.cleaned_data['funcion']
    try:
        tabla = run_with_timeout(objCalculadora.calcular_raices, 8, 'polinomio', funcion, 0, 0, 0)
        grafico_base64 = Calculadora.generar_grafico(funcion) if tabla is not None else None
    except (TimeoutError, TypeError, ValueError, ZeroDivisionError, IndexError) as exc:
        return _raiz_error(
            request, 'raices/polinomio.html', 'Polinomio', 'Polinomio', form,
            error=str(exc), funcion=funcion,
        )
    return render_result(
        request,
        'raices/polinomio.html',
        titulo='Polinomio',
        pagina_principal='Raices',
        pagina_secundaria='Polinomio',
        form=form,
        existe_resultado=tabla is not None,
        existe_tabla=False,
        existe_grafico=True,
        grafico_base64=grafico_base64,
        funcion=funcion,
        tablaResultado=tabla,
        error=None if tabla is not None else 'No se pudieron calcular las raices',
    )
