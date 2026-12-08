from django.shortcuts import render
from django.views.decorators.http import require_GET, require_POST
import numpy as np
from calculadora.forms_utils import bind_post, form_errors_message
from numerical_methods.Calculadora import Calculadora
from .forms import CalculoMatrizForm, GuardarMatrizForm
from .session_store import load_historial, load_matrices, save_historial, save_matrices

objCalculadora = Calculadora()


@require_GET
def vista_matrices(request):
    return render(request, 'matrices/matrices.html', context={
        'titulo': "Matrices",
        'paginaPrincipal': "Matrices",
        'matrices': load_matrices(request),
        'form_guardar': GuardarMatrizForm(),
        'form_calculo': CalculoMatrizForm(),
    })


@require_POST
def guardar_matrices(request):
    matrices = load_matrices(request)
    form = GuardarMatrizForm(bind_post(request.POST, GuardarMatrizForm.HTML_MAP))
    if not form.is_valid():
        return render(request, 'matrices/matrices.html', {
            'titulo': 'Matrices',
            'paginaPrincipal': 'Matrices',
            'matrices': matrices,
            'error': form_errors_message(form),
            'form_guardar': form,
            'form_calculo': CalculoMatrizForm(),
        })
    nombre = form.cleaned_data['nombre']
    datos = form.cleaned_data['datos']
    try:
        num_cols = 0
        num_fils = 1
        fil = 0
        col = 0
        datos_norm = datos.replace("\r\n", ",|,")
        datos_temp = datos_norm.split(",")
        for i in datos_temp:
            if i != '|':
                num_cols += 1
            else:
                break
        for i in datos_temp:
            if i == '|':
                num_fils += 1
        if num_cols <= 0 or num_fils <= 0 or num_fils * num_cols > 400:
            raise ValueError('Dimensiones de matriz no validas.')
        datos_matriz = np.zeros((num_fils, num_cols), float)
        for i in datos_temp:
            if i != "|":
                datos_matriz[fil][col] = float(i)
                col += 1
            else:
                fil += 1
                col = 0
        if nombre not in matrices:
            matrices[nombre] = datos_matriz
            save_matrices(request, matrices)
    except (TypeError, ValueError) as exc:
        return render(request, 'matrices/matrices.html', {
            'titulo': 'Matrices',
            'paginaPrincipal': 'Matrices',
            'matrices': matrices,
            'error': str(exc),
            'form_guardar': form,
            'form_calculo': CalculoMatrizForm(),
        })
    return render(request, 'matrices/matrices.html', context={
        'titulo': "Matrices",
        'paginaPrincipal': "Matrices",
        'matrices': matrices,
        'form_guardar': GuardarMatrizForm(),
        'form_calculo': CalculoMatrizForm(),
    })


def posicion_matriz(valor, arreglo):
    for i in range(len(arreglo)):
        if isinstance(arreglo[i], str) and arreglo[i] == valor:
            return i
    return -1


def existe_matriz(valor, arreglo):
    for i in range(len(arreglo)):
        if isinstance(arreglo[i], str) and arreglo[i] == valor:
            return True
    return False


def solucion_funciones(expresion, matrices):
    for i in list(expresion):
        if isinstance(i, str):
            for j in matrices.keys():
                if f"transpuesta({j})" == i:
                    expresion[posicion_matriz(i, expresion)] = objCalculadora.calcular_matriz(
                        matrices[j], "", "transpuesta", "")
                if f"determinante({j})" == i:
                    expresion[posicion_matriz(i, expresion)] = objCalculadora.calcular_matriz(
                        matrices[j], "", "determinante", "")
                if f"inversa({j})" == i:
                    expresion[posicion_matriz(i, expresion)] = objCalculadora.calcular_matriz(
                        matrices[j], "", "inversa", "")
                if f"rango({j})" == i:
                    expresion[posicion_matriz(i, expresion)] = objCalculadora.calcular_matriz(
                        matrices[j], "", "rango", "")
                if f"triangular({j})" == i:
                    expresion[posicion_matriz(i, expresion)] = objCalculadora.calcular_matriz(
                        matrices[j], "", "triangular", "")
                if f"lu({j})" == i:
                    expresion[posicion_matriz(i, expresion)] = objCalculadora.calcular_matriz(
                        matrices[j], "", "lu", "")
                if f"ajuste({j})" == i:
                    expresion[posicion_matriz(i, expresion)] = objCalculadora.calcular_matriz(
                        matrices[j], "", "ajuste curvas", "")
    return expresion


def reemplazar_nombre_matrices(expresion, matrices):
    for i in list(expresion):
        if isinstance(i, str) and len(i) == 1 and i.isalpha():
            if existe_matriz(i, expresion):
                expresion[posicion_matriz(i, expresion)] = matrices[i]
    return expresion


def elevar_matriz(expresion):
    i = 0
    while i < len(expresion):
        if isinstance(expresion[i], str) and expresion[i] == "**":
            pos_matriz = i - 1 if not isinstance(expresion[i - 1], str) else i + 1
            pos_numero = i + 1 if pos_matriz == (i - 1) else i - 1
            resultado = objCalculadora.calcular_matriz(
                expresion[pos_matriz], "", "elevar", int(expresion[pos_numero]))
            expresion[i - 1] = resultado
            expresion.pop(i)
            expresion.pop(i)
            i = -1
        i += 1
    return expresion


def multiplicar_matriz(expresion):
    i = 0
    while i < len(expresion):
        if isinstance(expresion[i], str) and expresion[i] == "*":
            if not isinstance(expresion[i - 1], str) and not isinstance(expresion[i + 1], str):
                resultado = objCalculadora.calcular_matriz(
                    expresion[i - 1], expresion[i + 1], "multiplicacion", "")
            else:
                pos_matriz = i - 1 if not isinstance(expresion[i - 1], str) else i + 1
                pos_numero = i + 1 if pos_matriz == (i - 1) else i - 1
                resultado = objCalculadora.calcular_matriz(
                    expresion[pos_matriz], "", "escalar", float(expresion[pos_numero]))
            expresion[i - 1] = resultado
            expresion.pop(i)
            expresion.pop(i)
            i = -1
        i += 1
    return expresion


def dividir_matriz(expresion):
    i = 0
    while i < len(expresion):
        if isinstance(expresion[i], str) and expresion[i] == "/":
            if not isinstance(expresion[i - 1], str) and not isinstance(expresion[i + 1], str):
                resultado = objCalculadora.calcular_matriz(
                    expresion[i - 1], expresion[i + 1], "division", "")
            else:
                pos_matriz = i - 1 if not isinstance(expresion[i - 1], str) else i + 1
                pos_numero = i + 1 if pos_matriz == (i - 1) else i - 1
                resultado = objCalculadora.calcular_matriz(
                    expresion[pos_matriz], float(expresion[pos_numero]), "division", "")
            expresion[i - 1] = resultado
            expresion.pop(i)
            expresion.pop(i)
            i = -1
        i += 1
    return expresion


def sumar_restar_matriz(expresion):
    i = 0
    while i < len(expresion):
        if isinstance(expresion[i], str) and expresion[i] in ["+", "-"]:
            if not isinstance(expresion[i - 1], str) and not isinstance(expresion[i + 1], str):
                if expresion[i] == "+":
                    resultado = objCalculadora.calcular_matriz(
                        expresion[i - 1], expresion[i + 1], "suma", "")
                else:
                    resultado = objCalculadora.calcular_matriz(
                        expresion[i - 1], expresion[i + 1], "resta", "")
            else:
                pos_matriz = i - 1 if not isinstance(expresion[i - 1], str) else i + 1
                pos_numero = i + 1 if pos_matriz == (i - 1) else i - 1
                if expresion[i] == "+":
                    resultado = objCalculadora.calcular_matriz(
                        expresion[pos_matriz], float(expresion[pos_numero]), "suma", "")
                else:
                    resultado = objCalculadora.calcular_matriz(
                        expresion[pos_matriz], float(expresion[pos_numero]), "resta", "")
            expresion[i - 1] = resultado
            expresion.pop(i)
            expresion.pop(i)
            i = -1
        i += 1
    return expresion


def solucion_operaciones_matriz(expresion, matrices):
    existe_ajuste = False
    for i in matrices.keys():
        if existe_matriz(f"ajuste({i})", expresion.split(" ")):
            existe_ajuste = True
    if existe_matriz("X", expresion) and existe_matriz("=", expresion):
        pos_matriz = -1
        pos_vector = -1
        expresiones = expresion.split("=")
        for i in range(len(expresiones)):
            expresiones[i] = expresiones[i].split(" ")
        expresiones[0].pop(-1)
        expresiones[1].pop(0)
        for i in range(len(expresiones)):
            if existe_matriz("X", expresiones[i]):
                pos_matriz = i
            else:
                pos_vector = i
        expresiones[0] = expresiones[0][:-2]
        for i in range(len(expresiones)):
            expresiones[i] = solucion_funciones(expresiones[i], matrices)
            expresiones[i] = reemplazar_nombre_matrices(expresiones[i], matrices)
            expresiones[i] = elevar_matriz(expresiones[i])
            expresiones[i] = multiplicar_matriz(expresiones[i])
            expresiones[i] = sumar_restar_matriz(expresiones[i])
        expresion = objCalculadora.calcular_matriz(
            expresiones[pos_matriz], expresiones[pos_vector], "gauss jordan", None)
    elif existe_ajuste:
        expresion = expresion.split(" ")
        expresion = solucion_funciones(expresion, matrices)
    else:
        expresion = expresion.split(" ")
        expresion = solucion_funciones(expresion, matrices)
        expresion = reemplazar_nombre_matrices(expresion, matrices)
        expresion = elevar_matriz(expresion)
        expresion = multiplicar_matriz(expresion)
        expresion = dividir_matriz(expresion)
        expresion = sumar_restar_matriz(expresion)
    return expresion


@require_POST
def mostrar_calculo_matrices(request):
    matrices = load_matrices(request)
    historial = load_historial(request)
    form = CalculoMatrizForm(bind_post(request.POST, CalculoMatrizForm.HTML_MAP))
    if not form.is_valid():
        return render(request, 'matrices/matrices.html', {
            'titulo': 'Matrices',
            'paginaPrincipal': 'Matrices',
            'matrices': matrices,
            'error': form_errors_message(form),
            'form_guardar': GuardarMatrizForm(),
            'form_calculo': form,
        })
    expresion = form.cleaned_data['expresion']
    matriz_resultado = None
    resultado_unitario = None
    existe_resultado = False
    existe_matriz_resultado = False
    try:
        expresion_resultado = solucion_operaciones_matriz(expresion, matrices)
        if isinstance(expresion_resultado, np.ndarray):
            expresion_resultado = [expresion_resultado]
        if not isinstance(expresion_resultado, list):
            expresion_resultado = [expresion_resultado]
        if len(expresion_resultado) > 1 or expresion_resultado[0] is None:
            existe_resultado = False
        elif not isinstance(expresion_resultado[0], np.ndarray):
            resultado_unitario = expresion_resultado[0]
            existe_matriz_resultado = False
            existe_resultado = True
            historial.append({expresion: round(float(resultado_unitario), 6)})
        else:
            matriz_resultado = expresion_resultado[0]
            existe_matriz_resultado = True
            existe_resultado = True
            historial.append({expresion: matriz_resultado})
        save_historial(request, historial)
        historial_visual = list(reversed(historial[-5:]))
        return render(request, 'matrices/matrices.html', context={
            'titulo': "Matriz",
            'paginaPrincipal': "Matriz",
            'existeResultado': existe_resultado,
            'existeTabla': False,
            'existeGrafico': False,
            'existeTeoria': True,
            'expresionCalculo': expresion,
            'matrizResultado': matriz_resultado,
            'resultadoUnitario': resultado_unitario,
            'existeMatrizResultado': existe_matriz_resultado,
            'matrices': matrices,
            'historial': historial_visual,
            'expresion': expresion,
            'form_guardar': GuardarMatrizForm(),
            'form_calculo': form,
        })
    except (TypeError, ValueError, IndexError, KeyError, np.linalg.LinAlgError) as exc:
        return render(request, 'matrices/matrices.html', {
            'titulo': 'Matrices',
            'paginaPrincipal': 'Matrices',
            'matrices': matrices,
            'error': str(exc),
            'form_guardar': GuardarMatrizForm(),
            'form_calculo': form,
        })
