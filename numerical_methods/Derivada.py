from sympy import Symbol, diff

from numerical_methods.Utilidad import Utilidad
from numerical_methods.results import ComputationResult, ResultCode
from numerical_methods.safe_sympy import parse_user_expr


class Derivada:
    """Numeric and symbolic differentiation with hardened SymPy parsing."""

    @staticmethod
    def derivada_simbolica(expresion, orden):
        try:
            orden = int(orden)
            if orden < 1 or orden > 10:
                return None
            expr = parse_user_expr(expresion)
            x = Symbol('x')
            derivada = expr
            for _ in range(orden):
                derivada = diff(derivada, x)
            return str(derivada)
        except Exception:
            return None

    @staticmethod
    def derivada_simbolica_result(expresion, orden) -> ComputationResult[str]:
        value = Derivada.derivada_simbolica(expresion, orden)
        if value is None:
            return ComputationResult.failure(
                'No se pudo calcular la derivada simbolica',
                code=ResultCode.INVALID_INPUT,
            )
        return ComputationResult.success(value)

    @staticmethod
    def derivada_numerica(expresion, numero, orden):
        try:
            simbolica = Derivada.derivada_simbolica(expresion, orden)
            if simbolica is None:
                return None
            valor = Utilidad.evaluar_expresion(numero, simbolica)
            if valor is None:
                return None
            return round(float(valor), 7)
        except Exception:
            return None
