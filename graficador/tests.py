from django.test import Client, SimpleTestCase, TestCase
from django.urls import reverse
from graficador.forms import GraficadorForm


class GraficadorFormTests(SimpleTestCase):
    def test_ok(self):
        self.assertTrue(GraficadorForm({'funcion': 'sin(x)'}).is_valid())

    def test_empty(self):
        self.assertFalse(GraficadorForm({'funcion': ''}).is_valid())


class GraficadorViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_get(self):
        self.assertEqual(self.client.get(reverse('graficador:graficador')).status_code, 200)

    def test_post(self):
        response = self.client.post(reverse('graficador:graficar'), {'entrada-funcion': 'x**2'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'data:image/png;base64,')
