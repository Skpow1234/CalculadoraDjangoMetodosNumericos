"""Strict SymPy parsing for user-provided expressions."""

from __future__ import annotations

import ast

from sympy import (
    E,
    Float,
    Integer,
    Rational,
    Symbol,
    acos,
    asin,
    atan,
    cos,
    cosh,
    exp,
    log,
    pi,
    sin,
    sinh,
    sqrt,
    tan,
    tanh,
)
from sympy.core.expr import Expr
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

# Names SymPy's transformer injects into evaluated code (not user-facing).
_SYMPY_GLOBALS = {
    '__builtins__': {},
    'Integer': Integer,
    'Float': Float,
    'Rational': Rational,
    'Symbol': Symbol,
}

_ALLOWED_NAMES = {
    'x': Symbol('x'),
    'sin': sin,
    'cos': cos,
    'tan': tan,
    'asin': asin,
    'acos': acos,
    'atan': atan,
    'sinh': sinh,
    'cosh': cosh,
    'tanh': tanh,
    'exp': exp,
    'log': log,
    'ln': log,
    'sqrt': sqrt,
    'pi': pi,
    'E': E,
    'e': E,
}

_TRANSFORMATIONS = standard_transformations + (
    convert_xor,
    implicit_multiplication_application,
)

_ALLOWED_AST_NODES = (
    ast.Expression,
    ast.BinOp,
    ast.UnaryOp,
    ast.Call,
    ast.Name,
    ast.Load,
    ast.Constant,
    ast.Add,
    ast.Sub,
    ast.Mult,
    ast.Div,
    ast.Pow,
    ast.Mod,
    ast.UAdd,
    ast.USub,
)


def _assert_safe_ast(expression: str) -> None:
    tree = ast.parse(expression, mode='eval')
    for node in ast.walk(tree):
        if not isinstance(node, _ALLOWED_AST_NODES):
            raise ValueError(f'Expresion no permitida: {type(node).__name__}')
        if isinstance(node, ast.Call):
            if not isinstance(node.func, ast.Name) or node.func.id not in _ALLOWED_NAMES:
                raise ValueError('Funcion no permitida en expresion simbolica')
            if node.keywords:
                raise ValueError('Argumentos con nombre no permitidos')
        if isinstance(node, ast.Name) and node.id not in _ALLOWED_NAMES:
            raise ValueError(f'Simbolo no permitido: {node.id}')


def parse_user_expr(expression: str) -> Expr:
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError('Expresion vacia')
    if len(expression) > 200:
        raise ValueError('Expresion demasiado larga')
    cleaned = (
        expression.replace('^', '**')
        .replace('sen', 'sin')
        .replace('ln', 'log')
    )
    _assert_safe_ast(cleaned)
    return parse_expr(
        cleaned,
        local_dict=dict(_ALLOWED_NAMES),
        global_dict=dict(_SYMPY_GLOBALS),
        transformations=_TRANSFORMATIONS,
        evaluate=True,
    )
