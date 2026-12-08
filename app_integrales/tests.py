from django.test import Client, SimpleTestCase, TestCase
from django.urls import reverse
from app_integrales.forms import IntegralForm, MonteCarloForm


class IntegralFormTests(SimpleTestCase):
    def test_ok(self):
        form = IntegralForm({
            'funcion': 'x', 'extremo_izquierdo': 0, 'extremo_derecho': 1, 'cantidad_divisiones': 10,
        })
        self.assertTrue(form.is_valid())

    def test_bad_interval(self):
        form = IntegralForm({
            'funcion': 'x', 'extremo_izquierdo': 1, 'extremo_derecho': 0, 'cantidad_divisiones': 10,
        })
        self.assertFalse(form.is_valid())

    def test_montecarlo_ok(self):
        form = MonteCarloForm({
            'funcion': 'x', 'extremo_izquierdo': 0, 'extremo_derecho': 1, 'cantidad_puntos': 100,
        })
        self.assertTrue(form.is_valid())


class IntegralViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_pages(self):
        for name in ['integrales', 'rectangulos', 'trapecios', 'simpson1_3', 'simpson3_8', 'montecarlo']:
            self.assertEqual(self.client.get(reverse(f'integrales:{name}')).status_code, 200)

    def test_simpson38_negative_via_view(self):
        response = self.client.post(reverse('integrales:calcular_integral_numerica_simpson3_8'), {
            'entrada-funcion': '-x',
            'entrada-extremo-izquierdo': '0',
            'entrada-extremo-derecho': '1',
            'entrada-cantidad-divisiones': '6',
        })
        self.assertEqual(response.status_code, 200)

    def test_montecarlo_post(self):
        response = self.client.post(reverse('integrales:calcular_integral_numerica_montecarlo'), {
            'entrada-funcion': 'x',
            'entrada-extremo-izquierdo': '0',
            'entrada-extremo-derecho': '1',
            'entrada-cantidad-puntos': '200',
        })
        self.assertEqual(response.status_code, 200)
