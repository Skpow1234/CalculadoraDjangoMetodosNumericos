from django.test import Client, SimpleTestCase, TestCase
from django.urls import reverse
from app_conversion.forms import NumeroConversionForm, IEEE32BitsForm


class ConversionFormTests(SimpleTestCase):
    def test_numero_ok(self):
        self.assertTrue(NumeroConversionForm({'numero': '10'}).is_valid())

    def test_numero_empty(self):
        self.assertFalse(NumeroConversionForm({'numero': ''}).is_valid())

    def test_ieee32_ok(self):
        form = IEEE32BitsForm({'signo': '0', 'exponente': '10000000', 'mantisa': '0'*23})
        self.assertTrue(form.is_valid())

    def test_ieee32_bad(self):
        form = IEEE32BitsForm({'signo': '2', 'exponente': '1', 'mantisa': '1'})
        self.assertFalse(form.is_valid())


class ConversionViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_pages(self):
        for name in ['conversion', 'conversion_binario', 'conversion_octal', 'conversion_decimal', 'conversion_hexadecimal', 'conversion_ieee754']:
            self.assertEqual(self.client.get(reverse(f'conversion:{name}')).status_code, 200)

    def test_decimal_post(self):
        response = self.client.post(reverse('conversion:convertir_decimal'), {'entrada-numero': '10'})
        self.assertEqual(response.status_code, 200)

    def test_ieee_post(self):
        response = self.client.post(reverse('conversion:convertir_ieee754'), {'entrada-numero': '1'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Signo')
