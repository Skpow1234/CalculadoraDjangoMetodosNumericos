from django.test import Client, SimpleTestCase, TestCase
from django.urls import reverse
from app_evaluador.forms import EvaluadorForm


class EvaluadorFormTests(SimpleTestCase):
    def test_valid(self):
        form = EvaluadorForm({'funcion': 'x**2', 'numero': 2})
        self.assertTrue(form.is_valid())

    def test_invalid_empty(self):
        form = EvaluadorForm({'funcion': '', 'numero': 2})
        self.assertFalse(form.is_valid())

    def test_invalid_numero(self):
        form = EvaluadorForm({'funcion': 'x', 'numero': 'abc'})
        self.assertFalse(form.is_valid())


class EvaluadorViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_get(self):
        response = self.client.get(reverse('evaluador:evaluador'))
        self.assertEqual(response.status_code, 200)

    def test_post_valid(self):
        response = self.client.post(reverse('evaluador:evaluador_calcular'), {
            'entrada-funcion': 'x**2',
            'entrada-numero': '3',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '9')

    def test_post_invalid(self):
        response = self.client.post(reverse('evaluador:evaluador_calcular'), {
            'entrada-funcion': '',
            'entrada-numero': 'x',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Error', status_code=200)

    def test_get_on_calcular_rejected(self):
        response = self.client.get(reverse('evaluador:evaluador_calcular'))
        self.assertEqual(response.status_code, 405)
