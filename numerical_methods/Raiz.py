from __future__ import annotations

from sympy import Poly, Symbol, roots as sympy_roots

from numerical_methods.Derivada import Derivada
from numerical_methods.Utilidad import Utilidad
from numerical_methods.results import ComputationResult, ResultCode
from numerical_methods.safe_sympy import parse_user_expr


def _rel_error(anterior, actual):
    if actual == 0:
        return abs(anterior - actual)
    return abs((anterior - actual) / actual)


class Raiz:
    def __init__(self, cantidadIteraciones=100, cantidadDecimales=7):
        self.iteraciones = 50 if cantidadIteraciones <= 0 else cantidadIteraciones
        self.cantidadDecimales = 7 if cantidadDecimales <= 0 else cantidadDecimales

    def biseccion_result(self, expresion, a, b, errorTolerancia) -> ComputationResult[list]:
        tabla = self.biseccion(expresion, a, b, errorTolerancia)
        if tabla is None:
            return ComputationResult.failure(
                'No hay raices en el intervalo o el metodo fallo',
                code=ResultCode.NO_ROOT,
            )
        return ComputationResult.success(tabla)

    def biseccion(self, expresion, a, b, errorTolerancia):
        try:
            fa = Utilidad.evaluar_expresion(a, expresion)
            fb = Utilidad.evaluar_expresion(b, expresion)
            if fa is None or fb is None or fa * fb > 0:
                return None
            iterador = 0
            raiz_anterior = b
            tabla = []
            while iterador <= self.iteraciones:
                raiz = (a + b) / 2
                fr = Utilidad.evaluar_expresion(raiz, expresion)
                if fr is None:
                    return None
                if fr * Utilidad.evaluar_expresion(b, expresion) > 0:
                    b = raiz
                else:
                    a = raiz
                error_relativo = _rel_error(raiz_anterior, raiz)
                fila = [
                    iterador,
                    round(float(a), self.cantidadDecimales),
                    round(float(b), self.cantidadDecimales),
                    round(float(Utilidad.evaluar_expresion(a, expresion)), 12),
                    round(float(Utilidad.evaluar_expresion(b, expresion)), 12),
                    round(raiz, self.cantidadDecimales),
                    round(float(fr), 12),
                    round(float(error_relativo), 12),
                ]
                tabla.append(fila)
                if fr == 0 or errorTolerancia > error_relativo:
                    return tabla
                iterador += 1
                raiz_anterior = raiz
            return tabla or None
        except Exception:
            return None

    def regla_falsa(self, expresion, a, b, errorTolerancia):
        try:
            fa = Utilidad.evaluar_expresion(a, expresion)
            fb = Utilidad.evaluar_expresion(b, expresion)
            if fa is None or fb is None or fa * fb >= 0:
                return None
            iterador = 0
            error_relativo = abs(b - a)
            raiz_anterior = 0.0
            tabla = []
            while iterador <= self.iteraciones and error_relativo >= errorTolerancia:
                iterador += 1
                fa = Utilidad.evaluar_expresion(a, expresion)
                fb = Utilidad.evaluar_expresion(b, expresion)
                if fa is None or fb is None or fb - fa == 0:
                    return None
                raiz = ((a * fb) - (b * fa)) / (fb - fa)
                fr = Utilidad.evaluar_expresion(raiz, expresion)
                if fr is None:
                    return None
                tabla.append([
                    iterador,
                    round(float(a), self.cantidadDecimales),
                    round(float(b), self.cantidadDecimales),
                    round(float(fa), 12),
                    round(float(fb), 12),
                    round(raiz, self.cantidadDecimales),
                    round(float(fr), 12),
                    round(float(error_relativo), 12),
                ])
                if fr * fb < 0:
                    a = raiz
                else:
                    b = raiz
                error_relativo = _rel_error(raiz_anterior, raiz)
                raiz_anterior = raiz
            return tabla or None
        except Exception:
            return None

    def newton_raphson(self, expresion, x, errorTolerancia):
        try:
            iterador = 0
            raiz_anterior = x
            error_relativo = errorTolerancia
            tabla = []
            while error_relativo >= errorTolerancia and iterador <= self.iteraciones:
                iterador += 1
                fx = Utilidad.evaluar_expresion(x, expresion)
                dfx = Derivada.derivada_numerica(expresion, x, 1)
                if fx is None or dfx is None or dfx == 0:
                    return None
                raiz = x - (fx / dfx)
                error_relativo = _rel_error(raiz_anterior, raiz)
                raiz_anterior = raiz
                fr = Utilidad.evaluar_expresion(raiz, expresion)
                tabla.append([
                    iterador,
                    round(x, self.cantidadDecimales),
                    round(raiz, self.cantidadDecimales),
                    round(float(fr if fr is not None else 0), 12),
                    round(float(error_relativo), 12),
                ])
                x = raiz
            return tabla or None
        except Exception:
            return None

    def secante(self, expresion, a, b, errorTolerancia):
        try:
            raiz_anterior = b
            error_relativo = errorTolerancia
            iterador = 0
            tabla = []
            while error_relativo >= errorTolerancia and iterador <= self.iteraciones:
                iterador += 1
                fa = Utilidad.evaluar_expresion(a, expresion)
                fb = Utilidad.evaluar_expresion(b, expresion)
                if fa is None or fb is None or fb - fa == 0:
                    return None
                raiz = ((a * fb) - (b * fa)) / (fb - fa)
                error_relativo = _rel_error(raiz_anterior, raiz)
                raiz_anterior = raiz
                fr = Utilidad.evaluar_expresion(raiz, expresion)
                tabla.append([
                    iterador,
                    round(float(a), self.cantidadDecimales),
                    round(float(b), self.cantidadDecimales),
                    round(float(fa), 12),
                    round(float(fb), 12),
                    round(raiz, self.cantidadDecimales),
                    round(float(fr if fr is not None else 0), 12),
                    round(float(error_relativo), 12),
                ])
                a = b
                b = raiz
            return tabla or None
        except Exception:
            return None

    def polinomio(self, expresion):
        try:
            expr = parse_user_expr(expresion)
            x = Symbol('x')
            poly = Poly(expr, x)
            root_dict = sympy_roots(poly)
            raices = []
            for root, multiplicity in root_dict.items():
                for _ in range(int(multiplicity)):
                    text = str(root).replace('I', 'i')
                    raices.append(text)
            return raices or None
        except Exception:
            return None

    def _grado_polinomio(self, expresion):
        try:
            expr = parse_user_expr(expresion)
            return int(Poly(expr, Symbol('x')).degree())
        except Exception:
            return None
