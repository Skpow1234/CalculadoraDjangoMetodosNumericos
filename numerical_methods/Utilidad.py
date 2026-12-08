import ast
import math
import operator


class Utilidad:
    """Utility helpers for expression formatting and safe evaluation."""

    _BINARY_OPS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.Mod: operator.mod,
    }
    _UNARY_OPS = {
        ast.UAdd: operator.pos,
        ast.USub: operator.neg,
    }
    _ALLOWED_FUNCS = {
        'sin': math.sin,
        'cos': math.cos,
        'tan': math.tan,
        'asin': math.asin,
        'acos': math.acos,
        'atan': math.atan,
        'sinh': math.sinh,
        'cosh': math.cosh,
        'tanh': math.tanh,
        'exp': math.exp,
        'log': math.log,
        'log10': math.log10,
        'log2': math.log2,
        'sqrt': math.sqrt,
        'abs': abs,
        'fabs': math.fabs,
        'ceil': math.ceil,
        'floor': math.floor,
        'round': round,
        'pow': pow,
    }
    _ALLOWED_NAMES = {
        'pi': math.pi,
        'e': math.e,
        'tau': math.tau,
    }

    @staticmethod
    def quitar_espacios(cadena):
        msjError = "Error: No se pudo quitar los espacios | Utilidad.quitar_espacios(cadena)"
        try:
            return str(cadena).replace(' ', '')
        except Exception:
            print(msjError)
            return None

    @staticmethod
    def formatear_expresion(expresion):
        msjError = "Error: No se pudo fromatear la expresion | Utilidad.formatear_expresion(expresion)"
        try:
            exprFormateada = expresion
            exprFormateada = exprFormateada.replace('ln', 'log')
            exprFormateada = exprFormateada.replace('sen', 'sin')
            exprFormateada = exprFormateada.replace('^', '**')
            return str(exprFormateada)
        except Exception:
            print(msjError)
            return None

    @staticmethod
    def regular_expresion(expresion):
        msjError = "Error: No se pudo regular la expresion | Utilidad.regular_expresion(expresion)"
        try:
            exprRegular = expresion
            exprRegular = exprRegular.replace('log', 'ln')
            exprRegular = exprRegular.replace('sin', 'sen')
            exprRegular = exprRegular.replace('**', '^')
            return str(exprRegular)
        except Exception:
            print(msjError)
            return None

    @classmethod
    def _eval_node(cls, node, variables):
        if isinstance(node, ast.Expression):
            return cls._eval_node(node.body, variables)
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value
            raise ValueError("Constante no permitida")
        if isinstance(node, ast.Name):
            if node.id in variables:
                return variables[node.id]
            if node.id in cls._ALLOWED_NAMES:
                return cls._ALLOWED_NAMES[node.id]
            raise ValueError(f"Nombre no permitido: {node.id}")
        if isinstance(node, ast.BinOp):
            op_type = type(node.op)
            if op_type not in cls._BINARY_OPS:
                raise ValueError("Operador binario no permitido")
            return cls._BINARY_OPS[op_type](
                cls._eval_node(node.left, variables),
                cls._eval_node(node.right, variables),
            )
        if isinstance(node, ast.UnaryOp):
            op_type = type(node.op)
            if op_type not in cls._UNARY_OPS:
                raise ValueError("Operador unario no permitido")
            return cls._UNARY_OPS[op_type](cls._eval_node(node.operand, variables))
        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name) or node.func.id not in cls._ALLOWED_FUNCS:
                raise ValueError("Funcion no permitida")
            if node.keywords:
                raise ValueError("Argumentos con nombre no permitidos")
            args = [cls._eval_node(arg, variables) for arg in node.args]
            return cls._ALLOWED_FUNCS[node.func.id](*args)
        raise ValueError(f"Expresion no permitida: {type(node).__name__}")

    @classmethod
    def evaluar_expresion(cls, numero, expresion):
        msjError = "Error: No se pudo realizar el calculo | Utilidad.evaluar_expresion(numero, expresion)"
        try:
            if not isinstance(expresion, str) or len(expresion) > 200:
                raise ValueError("Expresion invalida")
            tree = ast.parse(expresion, mode='eval')
            resultado = cls._eval_node(tree, {'x': float(numero)})
            return float(round(resultado, 12))
        except Exception:
            print(msjError)
            return None

    @staticmethod
    def redondear_matriz(matriz):
        for i in range(len(matriz)):
            for j in range(len(matriz[i])):
                matriz[i][j] = round(matriz[i][j], 12)
        return matriz
