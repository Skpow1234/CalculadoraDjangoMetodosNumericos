from django.views.decorators.http import require_GET, require_POST
import numpy as np

from calculadora.forms_utils import bind_post, form_errors_message
from calculadora.rate_limit import rate_limit, run_with_timeout
from calculadora.view_helpers import render_page, render_result
from .forms import CalculoMatrizForm, GuardarMatrizForm
from .services import evaluar_expresion_matrices, parse_matriz_datos
from .session_store import load_historial, load_matrices, save_historial, save_matrices


@require_GET
def vista_matrices(request):
    return render_page(
        request,
        'matrices/matrices.html',
        'Matrices',
        'Matrices',
        matrices=load_matrices(request),
        form_guardar=GuardarMatrizForm(),
        form_calculo=CalculoMatrizForm(),
    )


@require_POST
@rate_limit(max_calls=30, period_seconds=60)
def guardar_matrices(request):
    matrices = load_matrices(request)
    form = GuardarMatrizForm(bind_post(request.POST, GuardarMatrizForm.HTML_MAP))
    if not form.is_valid():
        return render_page(
            request,
            'matrices/matrices.html',
            'Matrices',
            'Matrices',
            error=form_errors_message(form),
            matrices=matrices,
            form_guardar=form,
            form_calculo=CalculoMatrizForm(),
        )
    try:
        datos_matriz = parse_matriz_datos(form.cleaned_data['datos'])
        nombre = form.cleaned_data['nombre']
        if nombre not in matrices:
            matrices[nombre] = datos_matriz
            save_matrices(request, matrices)
    except (TypeError, ValueError) as exc:
        return render_page(
            request,
            'matrices/matrices.html',
            'Matrices',
            'Matrices',
            error=str(exc),
            matrices=matrices,
            form_guardar=form,
            form_calculo=CalculoMatrizForm(),
        )
    return render_page(
        request,
        'matrices/matrices.html',
        'Matrices',
        'Matrices',
        matrices=matrices,
        form_guardar=GuardarMatrizForm(),
        form_calculo=CalculoMatrizForm(),
    )


@require_POST
@rate_limit(max_calls=20, period_seconds=60)
def mostrar_calculo_matrices(request):
    matrices = load_matrices(request)
    historial = load_historial(request)
    form = CalculoMatrizForm(bind_post(request.POST, CalculoMatrizForm.HTML_MAP))
    if not form.is_valid():
        return render_page(
            request,
            'matrices/matrices.html',
            'Matrices',
            'Matrices',
            error=form_errors_message(form),
            matrices=matrices,
            form_guardar=GuardarMatrizForm(),
            form_calculo=form,
        )
    expresion = form.cleaned_data['expresion']
    try:
        expresion_resultado = run_with_timeout(evaluar_expresion_matrices, 10, expresion, matrices)
        if isinstance(expresion_resultado, np.ndarray):
            expresion_resultado = [expresion_resultado]
        if not isinstance(expresion_resultado, list):
            expresion_resultado = [expresion_resultado]
        matriz_resultado = None
        resultado_unitario = None
        existe_resultado = False
        existe_matriz_resultado = False
        if len(expresion_resultado) == 1 and expresion_resultado[0] is not None:
            if isinstance(expresion_resultado[0], np.ndarray):
                matriz_resultado = expresion_resultado[0]
                existe_matriz_resultado = True
                existe_resultado = True
                historial.append({expresion: matriz_resultado})
            else:
                resultado_unitario = expresion_resultado[0]
                existe_resultado = True
                historial.append({expresion: round(float(resultado_unitario), 6)})
        save_historial(request, historial)
        return render_result(
            request,
            'matrices/matrices.html',
            titulo='Matriz',
            pagina_principal='Matriz',
            form=form,
            existe_resultado=existe_resultado,
            existe_teoria=True,
            expresionCalculo=expresion,
            matrizResultado=matriz_resultado,
            resultadoUnitario=resultado_unitario,
            existeMatrizResultado=existe_matriz_resultado,
            matrices=matrices,
            historial=list(reversed(historial[-5:])),
            expresion=expresion,
            form_guardar=GuardarMatrizForm(),
            form_calculo=form,
        )
    except TimeoutError as exc:
        return render_page(
            request,
            'matrices/matrices.html',
            'Matrices',
            'Matrices',
            error=str(exc),
            matrices=matrices,
            form_guardar=GuardarMatrizForm(),
            form_calculo=form,
        )
    except (TypeError, ValueError, IndexError, KeyError, np.linalg.LinAlgError) as exc:
        return render_page(
            request,
            'matrices/matrices.html',
            'Matrices',
            'Matrices',
            error=str(exc),
            matrices=matrices,
            form_guardar=GuardarMatrizForm(),
            form_calculo=form,
        )
