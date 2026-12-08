from django.test import Client, SimpleTestCase, TestCase
from django.urls import reverse
from app_matrices.forms import GuardarMatrizForm, CalculoMatrizForm


class MatrizFormTests(SimpleTestCase):
    def test_guardar_ok(self):
        self.assertTrue(GuardarMatrizForm({'nombre': 'A', 'datos': '1,2\n3,4'}).is_valid())

    def test_nombre_x_reserved(self):
        self.assertFalse(GuardarMatrizForm({'nombre': 'X', 'datos': '1'}).is_valid())

    def test_calculo_ok(self):
        self.assertTrue(CalculoMatrizForm({'expresion': 'A + B'}).is_valid())


class MatrizViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_get(self):
        self.assertEqual(self.client.get(reverse('matrices:matrices')).status_code, 200)

    def test_guardar(self):
        response = self.client.post(reverse('matrices:guardar_matrices'), {
            'nombreMatriz': 'A',
            'datosMatriz': '1,0\r\n0,1',
        })
        self.assertEqual(response.status_code, 200)
