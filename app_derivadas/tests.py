from django.test import Client, SimpleTestCase, TestCase
from django.urls import reverse
from app_derivadas.forms import DerivadaNumericaForm, DerivadaSimbolicaForm


class DerivadaFormTests(SimpleTestCase):
    def test_numerica_ok(self):
        self.assertTrue(DerivadaNumericaForm({'funcion': 'x**2', 'orden_derivada': 1, 'numero': 2}).is_valid())

    def test_orden_too_high(self):
        self.assertFalse(DerivadaNumericaForm({'funcion': 'x', 'orden_derivada': 99, 'numero': 1}).is_valid())

    def test_simbolica_ok(self):
        self.assertTrue(DerivadaSimbolicaForm({'funcion': 'x**3', 'orden_derivada': 2}).is_valid())


class DerivadaViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_pages(self):
        for name in ['derivadas', 'derivada_numerica', 'derivada_simbolica']:
            self.assertEqual(self.client.get(reverse(f'derivadas:{name}')).status_code, 200)

    def test_post_simbolica(self):
        response = self.client.post(reverse('derivadas:calcular_derivada_simbolica'), {
            'entrada-funcion': 'x**2',
            'entrada-orden-derivada': '1',
        })
        self.assertEqual(response.status_code, 200)
