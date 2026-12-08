import random

from numerical_methods.Derivada import Derivada
from numerical_methods.Utilidad import Utilidad
from numerical_methods.results import ComputationResult, ResultCode


class Integral:
    """Numerical integration helpers."""

    @staticmethod
    def integracion_numerica_rectangulos_result(funcion, a, b, n, metodo) -> ComputationResult[float]:
        value = Integral.integracion_numerica_rectangulos(funcion, a, b, n, metodo)
        if value is None:
            return ComputationResult.failure(
                'No se pudo integrar por rectangulos',
                code=ResultCode.INVALID_INPUT,
            )
        return ComputationResult.success(value)

    @staticmethod
    def integracion_numerica_trapecios_result(funcion, a, b, n) -> ComputationResult[tuple]:
        value = Integral.integracion_numerica_trapecios(funcion, a, b, n)
        if value is None:
            return ComputationResult.failure(
                'No se pudo integrar por trapecios',
                code=ResultCode.INVALID_INPUT,
            )
        return ComputationResult.success(value)

    @staticmethod
    def integracion_numerica_rectangulos(funcion, a, b, n, metodo):
        try:
            n = int(n)
            a = float(a)
            b = float(b)
            if n <= 0 or a >= b:
                return None
            delta_x = (b - a) / n
            valores_x = [a + i * delta_x for i in range(n + 1)]
            if metodo == "izq":
                puntos = valores_x[:-1]
            elif metodo == "der":
                puntos = valores_x[1:]
            elif metodo == "med":
                puntos = [
                    (valores_x[i - 1] + valores_x[i]) / 2
                    for i in range(1, len(valores_x))
                ]
            else:
                return None
            area = 0.0
            for x in puntos:
                valor = Utilidad.evaluar_expresion(x, funcion)
                if valor is None:
                    return None
                area += valor
            return round(float(area * delta_x), 12)
        except (TypeError, ValueError, ZeroDivisionError):
            return None

    @staticmethod
    def integracion_numerica_trapecios(funcion, a, b, n):
        try:
            n = int(n)
            a = float(a)
            b = float(b)
            if n <= 0 or a >= b:
                return None
            delta_x = (b - a) / n
            puntos = [a + i * delta_x for i in range(n + 1)]
            area = 0.0
            for i in range(1, n + 1):
                izq = Utilidad.evaluar_expresion(puntos[i - 1], funcion)
                der = Utilidad.evaluar_expresion(puntos[i], funcion)
                if izq is None or der is None:
                    return None
                area += izq + der
            area *= delta_x / 2
            epsilon = a + random.random() * (b - a)
            error = -((delta_x ** 3) / 12) * Derivada.derivada_numerica(funcion, epsilon, 2)
            return round(float(area), 12), round(float(error), 12)
        except (TypeError, ValueError, ZeroDivisionError):
            return None

    @staticmethod
    def integracion_numerica_simpson1_3(funcion, a, b, n):
        try:
            n = int(n)
            a = float(a)
            b = float(b)
            if n <= 0 or a >= b:
                return None
            if n % 2 != 0:
                n += 1
            delta_x = (b - a) / n
            puntos = [a + i * delta_x for i in range(n + 1)]
            area = 0.0
            for i, x in enumerate(puntos):
                valor = Utilidad.evaluar_expresion(x, funcion)
                if valor is None:
                    return None
                if i == 0 or i == len(puntos) - 1:
                    area += valor
                elif i % 2 != 0:
                    area += 4 * valor
                else:
                    area += 2 * valor
            area *= delta_x / 3
            epsilon = a + random.random() * (b - a)
            error = -((delta_x ** 5) / 90) * Derivada.derivada_numerica(funcion, epsilon, 4)
            return round(float(area), 7), round(float(error), 12)
        except (TypeError, ValueError, ZeroDivisionError):
            return None

    @staticmethod
    def integracion_numerica_simpson3_8(funcion, a, b, n):
        """Simpson 3/8 rule. Supports any continuous sign of f on [a, b]."""
        try:
            n = int(n)
            a = float(a)
            b = float(b)
            if n <= 0 or a >= b:
                return None
            while n % 3 != 0:
                n += 1
            delta_x = (b - a) / n
            valores_x = [a + i * delta_x for i in range(n + 1)]
            area = 0.0
            for i in range(3, n + 1, 3):
                v0 = Utilidad.evaluar_expresion(valores_x[i - 3], funcion)
                v1 = Utilidad.evaluar_expresion(valores_x[i - 2], funcion)
                v2 = Utilidad.evaluar_expresion(valores_x[i - 1], funcion)
                v3 = Utilidad.evaluar_expresion(valores_x[i], funcion)
                if None in (v0, v1, v2, v3):
                    return None
                area += (3 / 8) * delta_x * (v0 + 3 * v1 + 3 * v2 + v3)
            epsilon = a + random.random() * (b - a)
            error = -(3 / 80) * (delta_x ** 5) * Derivada.derivada_numerica(funcion, epsilon, 4)
            return round(float(area), 7), round(float(error), 12)
        except (TypeError, ValueError, ZeroDivisionError):
            return None

    @staticmethod
    def integracion_numerica_montecarlo(funcion, a, b, n):
        """
        Mean-value Monte Carlo integration.

        Uses exactly ``n`` samples (no off-by-one bias) and works for
        positive or negative functions.
        """
        try:
            n = int(n)
            a = float(a)
            b = float(b)
            if n <= 0 or a >= b:
                return None
            total = 0.0
            valid = 0
            for _ in range(n):
                x = a + (b - a) * random.random()
                valor = Utilidad.evaluar_expresion(x, funcion)
                if valor is None:
                    continue
                total += valor
                valid += 1
            if valid == 0:
                return None
            area = (b - a) * (total / valid)
            return float(area), valid
        except (TypeError, ValueError, ZeroDivisionError):
            return None
