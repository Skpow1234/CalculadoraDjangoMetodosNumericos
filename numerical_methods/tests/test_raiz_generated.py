from django.test import SimpleTestCase
from numerical_methods.Raiz import Raiz


class RaizTests(SimpleTestCase):
    def setUp(self):
        self.raiz = Raiz()

    def test_biseccion_linear_000(self):
        tabla = self.raiz.biseccion('x-1', -1.0, 1.5, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_001(self):
        tabla = self.raiz.biseccion('x-1', -1.05, 1.55, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_002(self):
        tabla = self.raiz.biseccion('x-1', -1.1, 1.6, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_003(self):
        tabla = self.raiz.biseccion('x-1', -1.15, 1.65, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_004(self):
        tabla = self.raiz.biseccion('x-1', -1.2, 1.7, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_005(self):
        tabla = self.raiz.biseccion('x-1', -1.25, 1.75, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_006(self):
        tabla = self.raiz.biseccion('x-1', -1.3, 1.8, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_007(self):
        tabla = self.raiz.biseccion('x-1', -1.35, 1.85, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_008(self):
        tabla = self.raiz.biseccion('x-1', -1.4, 1.9, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_009(self):
        tabla = self.raiz.biseccion('x-1', -1.45, 1.95, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_010(self):
        tabla = self.raiz.biseccion('x-1', -1.5, 2.0, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_011(self):
        tabla = self.raiz.biseccion('x-1', -1.55, 2.05, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_012(self):
        tabla = self.raiz.biseccion('x-1', -1.6, 2.1, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_013(self):
        tabla = self.raiz.biseccion('x-1', -1.65, 2.15, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_014(self):
        tabla = self.raiz.biseccion('x-1', -1.7, 2.2, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_015(self):
        tabla = self.raiz.biseccion('x-1', -1.75, 2.25, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_016(self):
        tabla = self.raiz.biseccion('x-1', -1.8, 2.3, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_017(self):
        tabla = self.raiz.biseccion('x-1', -1.85, 2.35, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_018(self):
        tabla = self.raiz.biseccion('x-1', -1.9, 2.4, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_019(self):
        tabla = self.raiz.biseccion('x-1', -1.95, 2.45, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_020(self):
        tabla = self.raiz.biseccion('x-1', -2.0, 2.5, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_021(self):
        tabla = self.raiz.biseccion('x-1', -2.05, 2.55, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_022(self):
        tabla = self.raiz.biseccion('x-1', -2.1, 2.6, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_023(self):
        tabla = self.raiz.biseccion('x-1', -2.15, 2.65, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_024(self):
        tabla = self.raiz.biseccion('x-1', -2.2, 2.7, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_025(self):
        tabla = self.raiz.biseccion('x-1', -2.25, 2.75, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_026(self):
        tabla = self.raiz.biseccion('x-1', -2.3, 2.8, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_027(self):
        tabla = self.raiz.biseccion('x-1', -2.35, 2.85, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_028(self):
        tabla = self.raiz.biseccion('x-1', -2.4, 2.9, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_biseccion_linear_029(self):
        tabla = self.raiz.biseccion('x-1', -2.45, 2.95, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(float(tabla[-1][5]), 1.0, places=4)

    def test_newton_sqrtish_000(self):
        tabla = self.raiz.newton_raphson('x**2-2', 0.5, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_001(self):
        tabla = self.raiz.newton_raphson('x**2-2', 0.6, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_002(self):
        tabla = self.raiz.newton_raphson('x**2-2', 0.7, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_003(self):
        tabla = self.raiz.newton_raphson('x**2-2', 0.8, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_004(self):
        tabla = self.raiz.newton_raphson('x**2-2', 0.9, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_005(self):
        tabla = self.raiz.newton_raphson('x**2-2', 1.0, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_006(self):
        tabla = self.raiz.newton_raphson('x**2-2', 1.1, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_007(self):
        tabla = self.raiz.newton_raphson('x**2-2', 1.2, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_008(self):
        tabla = self.raiz.newton_raphson('x**2-2', 1.3, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_009(self):
        tabla = self.raiz.newton_raphson('x**2-2', 1.4, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_010(self):
        tabla = self.raiz.newton_raphson('x**2-2', 1.5, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_011(self):
        tabla = self.raiz.newton_raphson('x**2-2', 1.6, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_012(self):
        tabla = self.raiz.newton_raphson('x**2-2', 1.7, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_013(self):
        tabla = self.raiz.newton_raphson('x**2-2', 1.8, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_014(self):
        tabla = self.raiz.newton_raphson('x**2-2', 1.9, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_015(self):
        tabla = self.raiz.newton_raphson('x**2-2', 2.0, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_016(self):
        tabla = self.raiz.newton_raphson('x**2-2', 2.1, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_017(self):
        tabla = self.raiz.newton_raphson('x**2-2', 2.2, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_018(self):
        tabla = self.raiz.newton_raphson('x**2-2', 2.3, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_019(self):
        tabla = self.raiz.newton_raphson('x**2-2', 2.4, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_020(self):
        tabla = self.raiz.newton_raphson('x**2-2', 2.5, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_021(self):
        tabla = self.raiz.newton_raphson('x**2-2', 2.6, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_022(self):
        tabla = self.raiz.newton_raphson('x**2-2', 2.7, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_023(self):
        tabla = self.raiz.newton_raphson('x**2-2', 2.8, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_024(self):
        tabla = self.raiz.newton_raphson('x**2-2', 2.9, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_025(self):
        tabla = self.raiz.newton_raphson('x**2-2', 3.0, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_026(self):
        tabla = self.raiz.newton_raphson('x**2-2', 3.1, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_027(self):
        tabla = self.raiz.newton_raphson('x**2-2', 3.2, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_028(self):
        tabla = self.raiz.newton_raphson('x**2-2', 3.3, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)

    def test_newton_sqrtish_029(self):
        tabla = self.raiz.newton_raphson('x**2-2', 3.4, 1e-6)
        self.assertIsInstance(tabla, list)
        self.assertAlmostEqual(abs(float(tabla[-1][1])), 2**0.5, places=3)
