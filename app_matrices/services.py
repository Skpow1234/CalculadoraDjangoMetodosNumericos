"""Matrix expression parsing and evaluation service."""

from __future__ import annotations

import numpy as np

from numerical_methods.Calculadora import Calculadora

_calculadora = Calculadora()


def posicion_matriz(valor, arreglo):
    for i, item in enumerate(arreglo):
        if isinstance(item, str) and item == valor:
            return i
    return -1


def existe_matriz(valor, arreglo):
    return any(isinstance(item, str) and item == valor for item in arreglo)


def solucion_funciones(expresion, matrices):
    for token in list(expresion):
        if not isinstance(token, str):
            continue
        for nombre in matrices:
            ops = {
                f'transpuesta({nombre})': ('transpuesta', ''),
                f'determinante({nombre})': ('determinante', ''),
                f'inversa({nombre})': ('inversa', ''),
                f'rango({nombre})': ('rango', ''),
                f'triangular({nombre})': ('triangular', ''),
                f'lu({nombre})': ('lu', ''),
                f'ajuste({nombre})': ('ajuste curvas', ''),
            }
            if token in ops:
                operacion, numero = ops[token]
                expresion[posicion_matriz(token, expresion)] = _calculadora.calcular_matriz(
                    matrices[nombre], '', operacion, numero,
                )
    return expresion


def reemplazar_nombre_matrices(expresion, matrices):
    for token in list(expresion):
        if isinstance(token, str) and len(token) == 1 and token.isalpha() and token in matrices:
            expresion[posicion_matriz(token, expresion)] = matrices[token]
    return expresion


def elevar_matriz(expresion):
    i = 0
    while i < len(expresion):
        if isinstance(expresion[i], str) and expresion[i] == '**':
            pos_matriz = i - 1 if not isinstance(expresion[i - 1], str) else i + 1
            pos_numero = i + 1 if pos_matriz == (i - 1) else i - 1
            resultado = _calculadora.calcular_matriz(
                expresion[pos_matriz], '', 'elevar', int(expresion[pos_numero]),
            )
            expresion[i - 1] = resultado
            expresion.pop(i)
            expresion.pop(i)
            i = -1
        i += 1
    return expresion


def multiplicar_matriz(expresion):
    i = 0
    while i < len(expresion):
        if isinstance(expresion[i], str) and expresion[i] == '*':
            if not isinstance(expresion[i - 1], str) and not isinstance(expresion[i + 1], str):
                resultado = _calculadora.calcular_matriz(
                    expresion[i - 1], expresion[i + 1], 'multiplicacion', '',
                )
            else:
                pos_matriz = i - 1 if not isinstance(expresion[i - 1], str) else i + 1
                pos_numero = i + 1 if pos_matriz == (i - 1) else i - 1
                resultado = _calculadora.calcular_matriz(
                    expresion[pos_matriz], '', 'escalar', float(expresion[pos_numero]),
                )
            expresion[i - 1] = resultado
            expresion.pop(i)
            expresion.pop(i)
            i = -1
        i += 1
    return expresion


def dividir_matriz(expresion):
    i = 0
    while i < len(expresion):
        if isinstance(expresion[i], str) and expresion[i] == '/':
            left, right = expresion[i - 1], expresion[i + 1]
            if isinstance(left, np.ndarray) and isinstance(right, np.ndarray):
                resultado = _calculadora.calcular_matriz(left, right, 'division', '')
            elif isinstance(left, np.ndarray) and not isinstance(right, str):
                resultado = _calculadora.calcular_matriz(left, float(right), 'division', '')
            elif isinstance(right, np.ndarray) and not isinstance(left, str):
                # scalar / matrix is not supported; keep previous behavior via service error
                raise ValueError('Division escalar/matriz no soportada')
            else:
                resultado = _calculadora.calcular_matriz(left, right, 'division', '')
            expresion[i - 1] = resultado
            expresion.pop(i)
            expresion.pop(i)
            i = -1
        i += 1
    return expresion


def sumar_restar_matriz(expresion):
    i = 0
    while i < len(expresion):
        if isinstance(expresion[i], str) and expresion[i] in ['+', '-']:
            op = 'suma' if expresion[i] == '+' else 'resta'
            if not isinstance(expresion[i - 1], str) and not isinstance(expresion[i + 1], str):
                resultado = _calculadora.calcular_matriz(
                    expresion[i - 1], expresion[i + 1], op, '',
                )
            else:
                pos_matriz = i - 1 if not isinstance(expresion[i - 1], str) else i + 1
                pos_numero = i + 1 if pos_matriz == (i - 1) else i - 1
                resultado = _calculadora.calcular_matriz(
                    expresion[pos_matriz], float(expresion[pos_numero]), op, '',
                )
            expresion[i - 1] = resultado
            expresion.pop(i)
            expresion.pop(i)
            i = -1
        i += 1
    return expresion


def evaluar_expresion_matrices(expresion: str, matrices: dict):
    existe_ajuste = any(
        existe_matriz(f'ajuste({nombre})', expresion.split(' '))
        for nombre in matrices
    )
    if existe_matriz('X', expresion) and '=' in expresion:
        expresiones = expresion.split('=')
        lados = [lado.split(' ') for lado in expresiones]
        lados[0].pop(-1)
        lados[1].pop(0)
        pos_matriz = 0 if existe_matriz('X', lados[0]) else 1
        pos_vector = 1 - pos_matriz
        lados[0] = lados[0][:-2]
        for i in range(len(lados)):
            lados[i] = solucion_funciones(lados[i], matrices)
            lados[i] = reemplazar_nombre_matrices(lados[i], matrices)
            lados[i] = elevar_matriz(lados[i])
            lados[i] = multiplicar_matriz(lados[i])
            lados[i] = sumar_restar_matriz(lados[i])
        return _calculadora.calcular_matriz(
            lados[pos_matriz], lados[pos_vector], 'gauss jordan', None,
        )
    tokens = expresion.split(' ')
    tokens = solucion_funciones(tokens, matrices)
    if existe_ajuste:
        return tokens
    tokens = reemplazar_nombre_matrices(tokens, matrices)
    tokens = elevar_matriz(tokens)
    tokens = multiplicar_matriz(tokens)
    tokens = dividir_matriz(tokens)
    tokens = sumar_restar_matriz(tokens)
    return tokens


def parse_matriz_datos(datos: str, max_cells: int = 400) -> np.ndarray:
    datos_norm = datos.replace('\r\n', ',|,')
    datos_temp = datos_norm.split(',')
    num_cols = 0
    num_fils = 1
    for item in datos_temp:
        if item != '|':
            num_cols += 1
        else:
            break
    for item in datos_temp:
        if item == '|':
            num_fils += 1
    if num_cols <= 0 or num_fils <= 0 or num_fils * num_cols > max_cells:
        raise ValueError('Dimensiones de matriz no validas.')
    matriz = np.zeros((num_fils, num_cols), float)
    fil = 0
    col = 0
    for item in datos_temp:
        if item != '|':
            matriz[fil][col] = float(item)
            col += 1
        else:
            fil += 1
            col = 0
    return matriz
