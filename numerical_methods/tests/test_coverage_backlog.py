"""Coverage-focused tests for remaining weak spots."""

from __future__ import annotations

import unittest

import numpy as np
from django.test import Client, SimpleTestCase, TestCase
from django.urls import reverse

from app_matrices.services import evaluar_expresion_matrices, parse_matriz_datos
from numerical_methods.Conversion import Conversion
from numerical_methods.Integral import Integral
from numerical_methods.Matriz import division, elevacion
from numerical_methods.Raiz import Raiz
from numerical_methods.results import ResultCode
from numerical_methods.safe_sympy import parse_user_expr


class SafeSymPyTests(SimpleTestCase):
    def test_allows_basic_poly(self):
        expr = parse_user_expr('x**2 - 4')
        self.assertIsNotNone(expr)

    def test_rejects_import(self):
        with self.assertRaises(ValueError):
            parse_user_expr('__import__("os").system("id")')

    def test_rejects_unknown_name(self):
        with self.assertRaises(ValueError):
            parse_user_expr('foo(x)')

    def test_empty(self):
        with self.assertRaises(ValueError):
            parse_user_expr('   ')


class MatrixServiceTests(SimpleTestCase):
    def test_parse_matrix(self):
        m = parse_matriz_datos('1,2\r\n3,4')
        self.assertEqual(m.shape, (2, 2))
        np.testing.assert_allclose(m, [[1, 2], [3, 4]])

    def test_parse_rejects_huge(self):
        with self.assertRaises(ValueError):
            parse_matriz_datos(','.join(['1'] * 500))

    def test_sum_expression(self):
        matrices = {
            'A': np.array([[1.0, 0.0], [0.0, 1.0]]),
            'B': np.array([[2.0, 0.0], [0.0, 2.0]]),
        }
        result = evaluar_expresion_matrices('A + B', matrices)
        np.testing.assert_allclose(result[0], [[3, 0], [0, 3]])

    def test_division_as_inverse_multiply(self):
        a = np.array([[2.0, 0.0], [0.0, 2.0]])
        b = np.array([[2.0, 0.0], [0.0, 1.0]])
        result = division(a, b)
        np.testing.assert_allclose(result, [[1.0, 0.0], [0.0, 2.0]])

    def test_scalar_division(self):
        a = np.array([[2.0, 4.0]])
        np.testing.assert_allclose(division(a, 2), [[1.0, 2.0]])

    def test_elevacion_zero(self):
        a = np.array([[2.0, 1.0], [0.0, 2.0]])
        np.testing.assert_allclose(elevacion(a, 0), np.eye(2))


class ConversionBasesTests(SimpleTestCase):
    def setUp(self):
        self.c = Conversion()

    def test_decimal_to_bin_oct_hex(self):
        self.assertEqual(self.c.decimal_a(10, 2), '1010')
        self.assertEqual(self.c.decimal_a(10, 8), '12')
        self.assertEqual(self.c.decimal_a(10, 16), 'A')

    def test_binario_a_decimal(self):
        self.assertEqual(self.c.binario_a_decimal('1010'), 10)

    def test_hex_roundtrip_bits(self):
        signo, exp, mant = self.c.base10_a_IEEE32bits(1.0)
        value = float(self.c.IEEE32Bits_a_decimal(signo, exp, mant))
        self.assertAlmostEqual(value, 1.0, places=6)

    def test_invalid_returns_none(self):
        self.assertIsNone(self.c.binario_a_decimal('abc'))


class IntegralConsistencyTests(SimpleTestCase):
    def test_rect_trap_close_for_linear(self):
        # Exact for linear f(x)=x on [0,1] with enough partitions
        izq = Integral.integracion_numerica_rectangulos('x', 0, 1, 200, 'izq')
        der = Integral.integracion_numerica_rectangulos('x', 0, 1, 200, 'der')
        med = Integral.integracion_numerica_rectangulos('x', 0, 1, 20, 'med')
        trap = Integral.integracion_numerica_trapecios('x', 0, 1, 20)
        self.assertIsNotNone(izq)
        self.assertIsNotNone(der)
        self.assertAlmostEqual(med, 0.5, places=6)
        self.assertAlmostEqual(trap[0], 0.5, places=6)
        self.assertAlmostEqual((izq + der) / 2, trap[0], places=5)

    def test_rect_result_typed(self):
        result = Integral.integracion_numerica_rectangulos_result('x', 0, 1, 10, 'med')
        self.assertTrue(result.ok)
        self.assertEqual(result.code, ResultCode.OK)

    def test_trap_invalid(self):
        result = Integral.integracion_numerica_trapecios_result('x', 1, 0, 10)
        self.assertFalse(result.ok)


class RaizTypedResultTests(SimpleTestCase):
    def test_biseccion_result_ok(self):
        raiz = Raiz()
        result = raiz.biseccion_result('x**2 - 2', 0, 2, 1e-4)
        self.assertTrue(result.ok)
        self.assertIsInstance(result.value, list)

    def test_biseccion_result_no_root(self):
        raiz = Raiz()
        result = raiz.biseccion_result('x**2 + 1', 0, 1, 1e-4)
        self.assertFalse(result.ok)
        self.assertEqual(result.code, ResultCode.NO_ROOT)
        self.assertIsNone(result.value)

    def test_polinomio_no_string_failure(self):
        raiz = Raiz()
        value = raiz.polinomio('sin(x)')
        self.assertTrue(value is None or isinstance(value, list))
        if isinstance(value, list):
            for item in value:
                self.assertIsInstance(item, str)


class HealthAndViewPathTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_healthz(self):
        response = self.client.get(reverse('healthz'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['status'], 'ok')

    def test_matrices_calculo_happy(self):
        self.client.post(reverse('matrices:guardar_matrices'), {
            'nombreMatriz': 'A',
            'datosMatriz': '1,0\r\n0,1',
        })
        response = self.client.post(reverse('matrices:calcular_matrices'), {
            'entradaExpresionCalculo': 'A + A',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Resultado')

    def test_matrices_calculo_error(self):
        response = self.client.post(reverse('matrices:calcular_matrices'), {
            'entradaExpresionCalculo': '',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Error')

    def test_conversion_binario_happy(self):
        response = self.client.post(reverse('conversion:convertir_binario'), {
            'entrada-numero': '1010',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Decimal')

    def test_conversion_invalid_shows_error(self):
        response = self.client.post(reverse('conversion:convertir_binario'), {
            'entrada-numero': '',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Error')

    def test_biseccion_happy(self):
        response = self.client.post(reverse('raices:calcular_biseccion'), {
            'entrada-funcion': 'x**2 - 2',
            'entrada-limite-inferior': '0',
            'entrada-limite-superior': '2',
            'entrada-error-tolerado': '0.001',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Resultado')

    def test_derivada_simbolica_happy(self):
        response = self.client.post(reverse('derivadas:calcular_derivada_simbolica'), {
            'entrada-funcion': 'x**2',
            'entrada-orden-derivada': '1',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Resultado')

    def test_evaluador_error_path(self):
        response = self.client.post(reverse('evaluador:evaluador_calcular'), {
            'entrada-funcion': '',
            'entrada-numero': '1',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Error')

    def test_trapecios_happy(self):
        response = self.client.post(reverse('integrales:calcular_integral_numerica_trapecios'), {
            'entrada-funcion': 'x',
            'entrada-extremo-izquierdo': '0',
            'entrada-extremo-derecho': '1',
            'entrada-cantidad-divisiones': '10',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Resultado')


if __name__ == '__main__':
    unittest.main()
