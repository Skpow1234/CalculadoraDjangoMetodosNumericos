from django.test import SimpleTestCase
from django.urls import reverse


class NamespaceURLTests(SimpleTestCase):
    def test_reverse_000(self):
        self.assertEqual(reverse('inicio:inicio'), '/')

    def test_reverse_001(self):
        self.assertEqual(reverse('evaluador:evaluador'), '/evaluador/')

    def test_reverse_002(self):
        self.assertEqual(reverse('conversion:conversion'), '/conversion/')

    def test_reverse_003(self):
        self.assertEqual(reverse('conversion:conversion_binario'), '/conversion/binario/')

    def test_reverse_004(self):
        self.assertEqual(reverse('raices:raices'), '/raices/')

    def test_reverse_005(self):
        self.assertEqual(reverse('raices:newton_raphson'), '/raices/newton_raphson/')

    def test_reverse_006(self):
        self.assertEqual(reverse('raices:calcular_newton_raphson'), '/raices/newton_raphson/calcular/')

    def test_reverse_007(self):
        self.assertEqual(reverse('derivadas:derivadas'), '/derivadas/')

    def test_reverse_008(self):
        self.assertEqual(reverse('integrales:integrales'), '/integrales/')

    def test_reverse_009(self):
        self.assertEqual(reverse('integrales:simpson3_8'), '/integrales/simpson3_8/')

    def test_reverse_010(self):
        self.assertEqual(reverse('matrices:matrices'), '/matrices/')

    def test_reverse_011(self):
        self.assertEqual(reverse('graficador:graficador'), '/graficador/')

    def test_reverse_extra_000(self):
        self.assertTrue(reverse('conversion:conversion_octal').startswith('/'))

    def test_reverse_extra_001(self):
        self.assertTrue(reverse('conversion:conversion_decimal').startswith('/'))

    def test_reverse_extra_002(self):
        self.assertTrue(reverse('conversion:conversion_hexadecimal').startswith('/'))

    def test_reverse_extra_003(self):
        self.assertTrue(reverse('conversion:conversion_ieee754').startswith('/'))

    def test_reverse_extra_004(self):
        self.assertTrue(reverse('raices:biseccion').startswith('/'))

    def test_reverse_extra_005(self):
        self.assertTrue(reverse('raices:falsa_posicion').startswith('/'))

    def test_reverse_extra_006(self):
        self.assertTrue(reverse('raices:secante').startswith('/'))

    def test_reverse_extra_007(self):
        self.assertTrue(reverse('raices:polinomio').startswith('/'))

    def test_reverse_extra_008(self):
        self.assertTrue(reverse('derivadas:derivada_numerica').startswith('/'))

    def test_reverse_extra_009(self):
        self.assertTrue(reverse('derivadas:derivada_simbolica').startswith('/'))

    def test_reverse_extra_010(self):
        self.assertTrue(reverse('integrales:rectangulos').startswith('/'))

    def test_reverse_extra_011(self):
        self.assertTrue(reverse('integrales:trapecios').startswith('/'))

    def test_reverse_extra_012(self):
        self.assertTrue(reverse('integrales:simpson1_3').startswith('/'))

    def test_reverse_extra_013(self):
        self.assertTrue(reverse('integrales:montecarlo').startswith('/'))

    def test_reverse_extra_014(self):
        self.assertTrue(reverse('evaluador:evaluador_calcular').startswith('/'))

    def test_reverse_extra_015(self):
        self.assertTrue(reverse('graficador:graficar').startswith('/'))

    def test_reverse_extra_016(self):
        self.assertTrue(reverse('matrices:guardar_matrices').startswith('/'))

    def test_reverse_extra_017(self):
        self.assertTrue(reverse('matrices:calcular_matrices').startswith('/'))

