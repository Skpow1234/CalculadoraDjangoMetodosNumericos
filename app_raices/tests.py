from django.test import Client, SimpleTestCase, TestCase
from django.urls import reverse, resolve
from app_raices.forms import IntervaloRaizForm, NewtonRaphsonForm


class RaicesFormTests(SimpleTestCase):
    def test_intervalo_ok(self):
        form = IntervaloRaizForm({
            'funcion': 'x-1', 'limite_inferior': 0, 'limite_superior': 2, 'error_tolerado': 1e-4,
        })
        self.assertTrue(form.is_valid())

    def test_intervalo_order(self):
        form = IntervaloRaizForm({
            'funcion': 'x-1', 'limite_inferior': 2, 'limite_superior': 0, 'error_tolerado': 1e-4,
        })
        self.assertFalse(form.is_valid())

    def test_newton_ok(self):
        form = NewtonRaphsonForm({'funcion': 'x**2-2', 'punto_inicial': 1.0, 'error_tolerado': 1e-5})
        self.assertTrue(form.is_valid())


class RaicesURLTests(SimpleTestCase):
    def test_newton_path(self):
        self.assertEqual(reverse('raices:newton_raphson'), '/raices/newton_raphson/')

    def test_old_spelling_redirect(self):
        match = resolve('/raices/newthon_raphson/')
        self.assertTrue(match)


class RaicesViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_pages(self):
        for name in ['raices', 'biseccion', 'falsa_posicion', 'newton_raphson', 'secante', 'polinomio']:
            with self.subTest(name=name):
                self.assertEqual(self.client.get(reverse(f'raices:{name}')).status_code, 200)

    def test_biseccion_post(self):
        response = self.client.post(reverse('raices:calcular_biseccion'), {
            'entrada-funcion': 'x-1',
            'entrada-limite-inferior': '0',
            'entrada-limite-superior': '2',
            'entrada-error-tolerado': '0.0001',
        })
        self.assertEqual(response.status_code, 200)

    def test_newton_post(self):
        response = self.client.post(reverse('raices:calcular_newton_raphson'), {
            'entrada-funcion': 'x**2-2',
            'entrada-punto-inicial': '1.5',
            'entrada-error-tolerado': '0.0001',
        })
        self.assertEqual(response.status_code, 200)

    def test_old_url_redirect(self):
        response = self.client.get('/raices/newthon_raphson/')
        self.assertIn(response.status_code, (301, 302))
