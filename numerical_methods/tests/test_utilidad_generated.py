from django.test import SimpleTestCase
from numerical_methods.Utilidad import Utilidad


class UtilidadEvalTests(SimpleTestCase):
    def test_eval_basic_000(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(3, 'x'), 3.0, places=7)

    def test_eval_basic_001(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(2, 'x+1'), 3.0, places=7)

    def test_eval_basic_002(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(2, 'x-1'), 1.0, places=7)

    def test_eval_basic_003(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(3, 'x*2'), 6.0, places=7)

    def test_eval_basic_004(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(4, 'x/2'), 2.0, places=7)

    def test_eval_basic_005(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(5, 'x**2'), 25.0, places=7)

    def test_eval_basic_006(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(4, '-x'), -4.0, places=7)

    def test_eval_basic_007(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(4, '+x'), 4.0, places=7)

    def test_eval_basic_008(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-3, 'abs(x)'), 3.0, places=7)

    def test_eval_basic_009(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(9, 'sqrt(x)'), 3.0, places=7)

    def test_eval_basic_010(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(0, 'sin(0)'), 0.0, places=7)

    def test_eval_basic_011(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(0, 'cos(0)'), 1.0, places=7)

    def test_eval_basic_012(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(0, 'tan(0)'), 0.0, places=7)

    def test_eval_basic_013(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(0, 'exp(0)'), 1.0, places=7)

    def test_eval_basic_014(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(1, 'log(e)'), 1.0, places=7)

    def test_eval_basic_015(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(0, 'pi-pi'), 0.0, places=7)

    def test_eval_basic_016(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(1, 'x**2+2*x+1'), 4.0, places=7)

    def test_eval_basic_017(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(3, '(x+1)*(x-1)'), 8.0, places=7)

    def test_eval_basic_018(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(2, 'pow(x,3)'), 8.0, places=7)

    def test_eval_basic_019(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(2.9, 'floor(x)'), 2.0, places=7)

    def test_eval_basic_020(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(2.1, 'ceil(x)'), 3.0, places=7)

    def test_eval_basic_021(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(2.4, 'round(x)'), 2.0, places=7)

    def test_eval_basic_022(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-2.5, 'fabs(x)'), 2.5, places=7)

    def test_eval_basic_023(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(1, 'log10(100)'), 2.0, places=7)

    def test_eval_basic_024(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(1, 'log2(8)'), 3.0, places=7)

    def test_eval_poly_000(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-20.0, 'x**2-x'), 420.0, places=7)

    def test_eval_poly_001(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-19.0, 'x**2-x'), 380.0, places=7)

    def test_eval_poly_002(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-18.0, 'x**2-x'), 342.0, places=7)

    def test_eval_poly_003(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-17.0, 'x**2-x'), 306.0, places=7)

    def test_eval_poly_004(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-16.0, 'x**2-x'), 272.0, places=7)

    def test_eval_poly_005(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-15.0, 'x**2-x'), 240.0, places=7)

    def test_eval_poly_006(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-14.0, 'x**2-x'), 210.0, places=7)

    def test_eval_poly_007(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-13.0, 'x**2-x'), 182.0, places=7)

    def test_eval_poly_008(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-12.0, 'x**2-x'), 156.0, places=7)

    def test_eval_poly_009(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-11.0, 'x**2-x'), 132.0, places=7)

    def test_eval_poly_010(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-10.0, 'x**2-x'), 110.0, places=7)

    def test_eval_poly_011(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-9.0, 'x**2-x'), 90.0, places=7)

    def test_eval_poly_012(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-8.0, 'x**2-x'), 72.0, places=7)

    def test_eval_poly_013(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-7.0, 'x**2-x'), 56.0, places=7)

    def test_eval_poly_014(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-6.0, 'x**2-x'), 42.0, places=7)

    def test_eval_poly_015(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-5.0, 'x**2-x'), 30.0, places=7)

    def test_eval_poly_016(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-4.0, 'x**2-x'), 20.0, places=7)

    def test_eval_poly_017(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-3.0, 'x**2-x'), 12.0, places=7)

    def test_eval_poly_018(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-2.0, 'x**2-x'), 6.0, places=7)

    def test_eval_poly_019(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(-1.0, 'x**2-x'), 2.0, places=7)

    def test_eval_poly_020(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(0.0, 'x**2-x'), 0.0, places=7)

    def test_eval_poly_021(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(1.0, 'x**2-x'), 0.0, places=7)

    def test_eval_poly_022(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(2.0, 'x**2-x'), 2.0, places=7)

    def test_eval_poly_023(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(3.0, 'x**2-x'), 6.0, places=7)

    def test_eval_poly_024(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(4.0, 'x**2-x'), 12.0, places=7)

    def test_eval_poly_025(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(5.0, 'x**2-x'), 20.0, places=7)

    def test_eval_poly_026(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(6.0, 'x**2-x'), 30.0, places=7)

    def test_eval_poly_027(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(7.0, 'x**2-x'), 42.0, places=7)

    def test_eval_poly_028(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(8.0, 'x**2-x'), 56.0, places=7)

    def test_eval_poly_029(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(9.0, 'x**2-x'), 72.0, places=7)

    def test_eval_poly_030(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(10.0, 'x**2-x'), 90.0, places=7)

    def test_eval_poly_031(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(11.0, 'x**2-x'), 110.0, places=7)

    def test_eval_poly_032(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(12.0, 'x**2-x'), 132.0, places=7)

    def test_eval_poly_033(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(13.0, 'x**2-x'), 156.0, places=7)

    def test_eval_poly_034(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(14.0, 'x**2-x'), 182.0, places=7)

    def test_eval_poly_035(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(15.0, 'x**2-x'), 210.0, places=7)

    def test_eval_poly_036(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(16.0, 'x**2-x'), 240.0, places=7)

    def test_eval_poly_037(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(17.0, 'x**2-x'), 272.0, places=7)

    def test_eval_poly_038(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(18.0, 'x**2-x'), 306.0, places=7)

    def test_eval_poly_039(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(19.0, 'x**2-x'), 342.0, places=7)

    def test_eval_poly_040(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(20.0, 'x**2-x'), 380.0, places=7)

    def test_eval_poly_041(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(21.0, 'x**2-x'), 420.0, places=7)

    def test_eval_poly_042(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(22.0, 'x**2-x'), 462.0, places=7)

    def test_eval_poly_043(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(23.0, 'x**2-x'), 506.0, places=7)

    def test_eval_poly_044(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(24.0, 'x**2-x'), 552.0, places=7)

    def test_eval_poly_045(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(25.0, 'x**2-x'), 600.0, places=7)

    def test_eval_poly_046(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(26.0, 'x**2-x'), 650.0, places=7)

    def test_eval_poly_047(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(27.0, 'x**2-x'), 702.0, places=7)

    def test_eval_poly_048(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(28.0, 'x**2-x'), 756.0, places=7)

    def test_eval_poly_049(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(29.0, 'x**2-x'), 812.0, places=7)

    def test_eval_poly_050(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(30.0, 'x**2-x'), 870.0, places=7)

    def test_eval_poly_051(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(31.0, 'x**2-x'), 930.0, places=7)

    def test_eval_poly_052(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(32.0, 'x**2-x'), 992.0, places=7)

    def test_eval_poly_053(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(33.0, 'x**2-x'), 1056.0, places=7)

    def test_eval_poly_054(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(34.0, 'x**2-x'), 1122.0, places=7)

    def test_eval_poly_055(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(35.0, 'x**2-x'), 1190.0, places=7)

    def test_eval_poly_056(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(36.0, 'x**2-x'), 1260.0, places=7)

    def test_eval_poly_057(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(37.0, 'x**2-x'), 1332.0, places=7)

    def test_eval_poly_058(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(38.0, 'x**2-x'), 1406.0, places=7)

    def test_eval_poly_059(self):
        self.assertAlmostEqual(Utilidad.evaluar_expresion(39.0, 'x**2-x'), 1482.0, places=7)

    def test_eval_rejects_000(self):
        self.assertIsNone(Utilidad.evaluar_expresion(1, '__import__("os")'))

    def test_eval_rejects_001(self):
        self.assertIsNone(Utilidad.evaluar_expresion(1, 'os.system'))

    def test_eval_rejects_002(self):
        self.assertIsNone(Utilidad.evaluar_expresion(1, 'open("x")'))

    def test_eval_rejects_003(self):
        self.assertIsNone(Utilidad.evaluar_expresion(1, 'eval("1")'))

    def test_eval_rejects_004(self):
        self.assertIsNone(Utilidad.evaluar_expresion(1, 'exec("1")'))

    def test_eval_rejects_005(self):
        self.assertIsNone(Utilidad.evaluar_expresion(1, '[x for x in [1]]'))

    def test_eval_rejects_006(self):
        self.assertIsNone(Utilidad.evaluar_expresion(1, 'lambda x: x'))

    def test_eval_rejects_007(self):
        self.assertIsNone(Utilidad.evaluar_expresion(1, 'x.__class__'))

    def test_eval_rejects_008(self):
        self.assertIsNone(Utilidad.evaluar_expresion(1, '{"a":1}'))

    def test_eval_rejects_009(self):
        self.assertIsNone(Utilidad.evaluar_expresion(1, 'y+1'))

    def test_format_000(self):
        self.assertEqual(Utilidad.formatear_expresion('sen(x)'), 'sin(x)')

    def test_format_001(self):
        self.assertEqual(Utilidad.formatear_expresion('ln(x)'), 'log(x)')

    def test_format_002(self):
        self.assertEqual(Utilidad.formatear_expresion('x^2'), 'x**2')

    def test_format_003(self):
        self.assertEqual(Utilidad.formatear_expresion('sen(x)^2'), 'sin(x)**2')

