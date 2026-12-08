import numpy as np
from django.test import SimpleTestCase
from numerical_methods import Matriz


class MatrizTests(SimpleTestCase):
    def test_elevacion_identity_power_000(self):
        a = np.array([[2.0, 0.0], [0.0, 3.0]])
        result = Matriz.elevacion(a, 0)
        np.testing.assert_allclose(result, np.eye(2))

    def test_elevacion_identity_power_001(self):
        a = np.array([[2.0, 0.0], [0.0, 3.0]])
        result = Matriz.elevacion(a, 1)
        np.testing.assert_allclose(result, np.linalg.matrix_power(a, 1))

    def test_elevacion_identity_power_002(self):
        a = np.array([[2.0, 0.0], [0.0, 3.0]])
        result = Matriz.elevacion(a, 2)
        np.testing.assert_allclose(result, np.linalg.matrix_power(a, 2))

    def test_elevacion_identity_power_003(self):
        a = np.array([[2.0, 0.0], [0.0, 3.0]])
        result = Matriz.elevacion(a, 3)
        np.testing.assert_allclose(result, np.linalg.matrix_power(a, 3))

    def test_elevacion_identity_power_004(self):
        a = np.array([[2.0, 0.0], [0.0, 3.0]])
        result = Matriz.elevacion(a, 4)
        np.testing.assert_allclose(result, np.linalg.matrix_power(a, 4))

    def test_elevacion_identity_power_005(self):
        a = np.array([[2.0, 0.0], [0.0, 3.0]])
        result = Matriz.elevacion(a, 5)
        np.testing.assert_allclose(result, np.linalg.matrix_power(a, 5))

    def test_elevacion_identity_power_006(self):
        a = np.array([[2.0, 0.0], [0.0, 3.0]])
        result = Matriz.elevacion(a, 6)
        np.testing.assert_allclose(result, np.linalg.matrix_power(a, 6))

    def test_elevacion_identity_power_007(self):
        a = np.array([[2.0, 0.0], [0.0, 3.0]])
        result = Matriz.elevacion(a, 7)
        np.testing.assert_allclose(result, np.linalg.matrix_power(a, 7))

    def test_elevacion_identity_power_008(self):
        a = np.array([[2.0, 0.0], [0.0, 3.0]])
        result = Matriz.elevacion(a, 8)
        np.testing.assert_allclose(result, np.linalg.matrix_power(a, 8))

    def test_elevacion_identity_power_009(self):
        a = np.array([[2.0, 0.0], [0.0, 3.0]])
        result = Matriz.elevacion(a, 9)
        np.testing.assert_allclose(result, np.linalg.matrix_power(a, 9))

    def test_elevacion_identity_power_010(self):
        a = np.array([[2.0, 0.0], [0.0, 3.0]])
        result = Matriz.elevacion(a, 10)
        np.testing.assert_allclose(result, np.linalg.matrix_power(a, 10))

    def test_elevacion_identity_power_011(self):
        a = np.array([[2.0, 0.0], [0.0, 3.0]])
        result = Matriz.elevacion(a, 11)
        np.testing.assert_allclose(result, np.linalg.matrix_power(a, 11))

    def test_suma_scale_000(self):
        a = np.array([[0.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_001(self):
        a = np.array([[1.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_002(self):
        a = np.array([[2.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_003(self):
        a = np.array([[3.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_004(self):
        a = np.array([[4.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_005(self):
        a = np.array([[5.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_006(self):
        a = np.array([[6.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_007(self):
        a = np.array([[7.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_008(self):
        a = np.array([[8.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_009(self):
        a = np.array([[9.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_010(self):
        a = np.array([[10.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_011(self):
        a = np.array([[11.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_012(self):
        a = np.array([[12.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_013(self):
        a = np.array([[13.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_014(self):
        a = np.array([[14.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_015(self):
        a = np.array([[15.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_016(self):
        a = np.array([[16.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_017(self):
        a = np.array([[17.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_018(self):
        a = np.array([[18.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_019(self):
        a = np.array([[19.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_020(self):
        a = np.array([[20.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_021(self):
        a = np.array([[21.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_022(self):
        a = np.array([[22.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_023(self):
        a = np.array([[23.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_024(self):
        a = np.array([[24.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_025(self):
        a = np.array([[25.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_026(self):
        a = np.array([[26.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_027(self):
        a = np.array([[27.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_028(self):
        a = np.array([[28.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_029(self):
        a = np.array([[29.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_030(self):
        a = np.array([[30.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_031(self):
        a = np.array([[31.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_032(self):
        a = np.array([[32.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_033(self):
        a = np.array([[33.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_034(self):
        a = np.array([[34.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_035(self):
        a = np.array([[35.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_036(self):
        a = np.array([[36.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_037(self):
        a = np.array([[37.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_038(self):
        a = np.array([[38.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_suma_scale_039(self):
        a = np.array([[39.0, 1.0], [2.0, 3.0]])
        b = np.ones((2, 2))
        np.testing.assert_allclose(Matriz.suma(a, b), a + b)

    def test_det_diag_000(self):
        a = np.diag([1.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 2.0, places=8)

    def test_det_diag_001(self):
        a = np.diag([2.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 4.0, places=8)

    def test_det_diag_002(self):
        a = np.diag([3.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 6.0, places=8)

    def test_det_diag_003(self):
        a = np.diag([4.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 8.0, places=8)

    def test_det_diag_004(self):
        a = np.diag([5.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 10.0, places=8)

    def test_det_diag_005(self):
        a = np.diag([6.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 12.0, places=8)

    def test_det_diag_006(self):
        a = np.diag([7.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 14.0, places=8)

    def test_det_diag_007(self):
        a = np.diag([8.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 16.0, places=8)

    def test_det_diag_008(self):
        a = np.diag([9.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 18.0, places=8)

    def test_det_diag_009(self):
        a = np.diag([10.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 20.0, places=8)

    def test_det_diag_010(self):
        a = np.diag([11.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 22.0, places=8)

    def test_det_diag_011(self):
        a = np.diag([12.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 24.0, places=8)

    def test_det_diag_012(self):
        a = np.diag([13.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 26.0, places=8)

    def test_det_diag_013(self):
        a = np.diag([14.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 28.0, places=8)

    def test_det_diag_014(self):
        a = np.diag([15.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 30.0, places=8)

    def test_det_diag_015(self):
        a = np.diag([16.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 32.0, places=8)

    def test_det_diag_016(self):
        a = np.diag([17.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 34.0, places=8)

    def test_det_diag_017(self):
        a = np.diag([18.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 36.0, places=8)

    def test_det_diag_018(self):
        a = np.diag([19.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 38.0, places=8)

    def test_det_diag_019(self):
        a = np.diag([20.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 40.0, places=8)

    def test_det_diag_020(self):
        a = np.diag([21.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 42.0, places=8)

    def test_det_diag_021(self):
        a = np.diag([22.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 44.0, places=8)

    def test_det_diag_022(self):
        a = np.diag([23.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 46.0, places=8)

    def test_det_diag_023(self):
        a = np.diag([24.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 48.0, places=8)

    def test_det_diag_024(self):
        a = np.diag([25.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 50.0, places=8)

    def test_det_diag_025(self):
        a = np.diag([26.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 52.0, places=8)

    def test_det_diag_026(self):
        a = np.diag([27.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 54.0, places=8)

    def test_det_diag_027(self):
        a = np.diag([28.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 56.0, places=8)

    def test_det_diag_028(self):
        a = np.diag([29.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 58.0, places=8)

    def test_det_diag_029(self):
        a = np.diag([30.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 60.0, places=8)

    def test_det_diag_030(self):
        a = np.diag([31.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 62.0, places=8)

    def test_det_diag_031(self):
        a = np.diag([32.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 64.0, places=8)

    def test_det_diag_032(self):
        a = np.diag([33.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 66.0, places=8)

    def test_det_diag_033(self):
        a = np.diag([34.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 68.0, places=8)

    def test_det_diag_034(self):
        a = np.diag([35.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 70.0, places=8)

    def test_det_diag_035(self):
        a = np.diag([36.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 72.0, places=8)

    def test_det_diag_036(self):
        a = np.diag([37.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 74.0, places=8)

    def test_det_diag_037(self):
        a = np.diag([38.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 76.0, places=8)

    def test_det_diag_038(self):
        a = np.diag([39.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 78.0, places=8)

    def test_det_diag_039(self):
        a = np.diag([40.0, 2.0])
        self.assertAlmostEqual(Matriz.determinante(a), 80.0, places=8)

