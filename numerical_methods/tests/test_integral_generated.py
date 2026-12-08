import math
from django.test import SimpleTestCase
from numerical_methods.Integral import Integral


class IntegralEdgeCaseTests(SimpleTestCase):
    def test_rect_left_x_001(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 1, 'izq'), 0.0, places=8)

    def test_rect_right_x_001(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 1, 'der'), 1.0, places=8)

    def test_rect_mid_x_001(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 1, 'med'), 0.5, places=8)

    def test_rect_left_x_002(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 2, 'izq'), 0.25, places=8)

    def test_rect_right_x_002(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 2, 'der'), 0.75, places=8)

    def test_rect_mid_x_002(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 2, 'med'), 0.5, places=8)

    def test_rect_left_x_003(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 3, 'izq'), 0.3333333333333333, places=8)

    def test_rect_right_x_003(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 3, 'der'), 0.6666666666666666, places=8)

    def test_rect_mid_x_003(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 3, 'med'), 0.5, places=8)

    def test_rect_left_x_004(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 4, 'izq'), 0.375, places=8)

    def test_rect_right_x_004(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 4, 'der'), 0.625, places=8)

    def test_rect_mid_x_004(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 4, 'med'), 0.5, places=8)

    def test_rect_left_x_005(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 5, 'izq'), 0.4, places=8)

    def test_rect_right_x_005(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 5, 'der'), 0.6, places=8)

    def test_rect_mid_x_005(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 5, 'med'), 0.5, places=8)

    def test_rect_left_x_006(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 6, 'izq'), 0.4166666666666667, places=8)

    def test_rect_right_x_006(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 6, 'der'), 0.5833333333333334, places=8)

    def test_rect_mid_x_006(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 6, 'med'), 0.5, places=8)

    def test_rect_left_x_007(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 7, 'izq'), 0.42857142857142855, places=8)

    def test_rect_right_x_007(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 7, 'der'), 0.5714285714285714, places=8)

    def test_rect_mid_x_007(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 7, 'med'), 0.5, places=8)

    def test_rect_left_x_008(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 8, 'izq'), 0.4375, places=8)

    def test_rect_right_x_008(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 8, 'der'), 0.5625, places=8)

    def test_rect_mid_x_008(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 8, 'med'), 0.5, places=8)

    def test_rect_left_x_009(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 9, 'izq'), 0.4444444444444444, places=8)

    def test_rect_right_x_009(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 9, 'der'), 0.5555555555555556, places=8)

    def test_rect_mid_x_009(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 9, 'med'), 0.5, places=8)

    def test_rect_left_x_010(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 10, 'izq'), 0.45, places=8)

    def test_rect_right_x_010(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 10, 'der'), 0.55, places=8)

    def test_rect_mid_x_010(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 10, 'med'), 0.5, places=8)

    def test_rect_left_x_011(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 11, 'izq'), 0.45454545454545453, places=8)

    def test_rect_right_x_011(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 11, 'der'), 0.5454545454545454, places=8)

    def test_rect_mid_x_011(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 11, 'med'), 0.5, places=8)

    def test_rect_left_x_012(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 12, 'izq'), 0.4583333333333333, places=8)

    def test_rect_right_x_012(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 12, 'der'), 0.5416666666666666, places=8)

    def test_rect_mid_x_012(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 12, 'med'), 0.5, places=8)

    def test_rect_left_x_013(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 13, 'izq'), 0.46153846153846156, places=8)

    def test_rect_right_x_013(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 13, 'der'), 0.5384615384615384, places=8)

    def test_rect_mid_x_013(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 13, 'med'), 0.5, places=8)

    def test_rect_left_x_014(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 14, 'izq'), 0.4642857142857143, places=8)

    def test_rect_right_x_014(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 14, 'der'), 0.5357142857142857, places=8)

    def test_rect_mid_x_014(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 14, 'med'), 0.5, places=8)

    def test_rect_left_x_015(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 15, 'izq'), 0.4666666666666667, places=8)

    def test_rect_right_x_015(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 15, 'der'), 0.5333333333333333, places=8)

    def test_rect_mid_x_015(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 15, 'med'), 0.5, places=8)

    def test_rect_left_x_016(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 16, 'izq'), 0.46875, places=8)

    def test_rect_right_x_016(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 16, 'der'), 0.53125, places=8)

    def test_rect_mid_x_016(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 16, 'med'), 0.5, places=8)

    def test_rect_left_x_017(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 17, 'izq'), 0.47058823529411764, places=8)

    def test_rect_right_x_017(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 17, 'der'), 0.5294117647058824, places=8)

    def test_rect_mid_x_017(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 17, 'med'), 0.5, places=8)

    def test_rect_left_x_018(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 18, 'izq'), 0.4722222222222222, places=8)

    def test_rect_right_x_018(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 18, 'der'), 0.5277777777777778, places=8)

    def test_rect_mid_x_018(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 18, 'med'), 0.5, places=8)

    def test_rect_left_x_019(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 19, 'izq'), 0.47368421052631576, places=8)

    def test_rect_right_x_019(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 19, 'der'), 0.5263157894736842, places=8)

    def test_rect_mid_x_019(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 19, 'med'), 0.5, places=8)

    def test_rect_left_x_020(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 20, 'izq'), 0.475, places=8)

    def test_rect_right_x_020(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 20, 'der'), 0.525, places=8)

    def test_rect_mid_x_020(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 20, 'med'), 0.5, places=8)

    def test_rect_left_x_021(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 21, 'izq'), 0.47619047619047616, places=8)

    def test_rect_right_x_021(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 21, 'der'), 0.5238095238095238, places=8)

    def test_rect_mid_x_021(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 21, 'med'), 0.5, places=8)

    def test_rect_left_x_022(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 22, 'izq'), 0.4772727272727273, places=8)

    def test_rect_right_x_022(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 22, 'der'), 0.5227272727272727, places=8)

    def test_rect_mid_x_022(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 22, 'med'), 0.5, places=8)

    def test_rect_left_x_023(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 23, 'izq'), 0.4782608695652174, places=8)

    def test_rect_right_x_023(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 23, 'der'), 0.5217391304347826, places=8)

    def test_rect_mid_x_023(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 23, 'med'), 0.5, places=8)

    def test_rect_left_x_024(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 24, 'izq'), 0.4791666666666667, places=8)

    def test_rect_right_x_024(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 24, 'der'), 0.5208333333333334, places=8)

    def test_rect_mid_x_024(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 24, 'med'), 0.5, places=8)

    def test_rect_left_x_025(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 25, 'izq'), 0.48, places=8)

    def test_rect_right_x_025(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 25, 'der'), 0.52, places=8)

    def test_rect_mid_x_025(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 25, 'med'), 0.5, places=8)

    def test_rect_left_x_026(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 26, 'izq'), 0.4807692307692308, places=8)

    def test_rect_right_x_026(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 26, 'der'), 0.5192307692307693, places=8)

    def test_rect_mid_x_026(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 26, 'med'), 0.5, places=8)

    def test_rect_left_x_027(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 27, 'izq'), 0.48148148148148145, places=8)

    def test_rect_right_x_027(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 27, 'der'), 0.5185185185185185, places=8)

    def test_rect_mid_x_027(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 27, 'med'), 0.5, places=8)

    def test_rect_left_x_028(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 28, 'izq'), 0.48214285714285715, places=8)

    def test_rect_right_x_028(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 28, 'der'), 0.5178571428571429, places=8)

    def test_rect_mid_x_028(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 28, 'med'), 0.5, places=8)

    def test_rect_left_x_029(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 29, 'izq'), 0.4827586206896552, places=8)

    def test_rect_right_x_029(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 29, 'der'), 0.5172413793103449, places=8)

    def test_rect_mid_x_029(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 29, 'med'), 0.5, places=8)

    def test_rect_left_x_030(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 30, 'izq'), 0.48333333333333334, places=8)

    def test_rect_right_x_030(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 30, 'der'), 0.5166666666666667, places=8)

    def test_rect_mid_x_030(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 30, 'med'), 0.5, places=8)

    def test_rect_left_x_031(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 31, 'izq'), 0.4838709677419355, places=8)

    def test_rect_right_x_031(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 31, 'der'), 0.5161290322580645, places=8)

    def test_rect_mid_x_031(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 31, 'med'), 0.5, places=8)

    def test_rect_left_x_032(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 32, 'izq'), 0.484375, places=8)

    def test_rect_right_x_032(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 32, 'der'), 0.515625, places=8)

    def test_rect_mid_x_032(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 32, 'med'), 0.5, places=8)

    def test_rect_left_x_033(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 33, 'izq'), 0.48484848484848486, places=8)

    def test_rect_right_x_033(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 33, 'der'), 0.5151515151515151, places=8)

    def test_rect_mid_x_033(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 33, 'med'), 0.5, places=8)

    def test_rect_left_x_034(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 34, 'izq'), 0.4852941176470588, places=8)

    def test_rect_right_x_034(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 34, 'der'), 0.5147058823529411, places=8)

    def test_rect_mid_x_034(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 34, 'med'), 0.5, places=8)

    def test_rect_left_x_035(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 35, 'izq'), 0.4857142857142857, places=8)

    def test_rect_right_x_035(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 35, 'der'), 0.5142857142857142, places=8)

    def test_rect_mid_x_035(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 35, 'med'), 0.5, places=8)

    def test_rect_left_x_036(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 36, 'izq'), 0.4861111111111111, places=8)

    def test_rect_right_x_036(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 36, 'der'), 0.5138888888888888, places=8)

    def test_rect_mid_x_036(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 36, 'med'), 0.5, places=8)

    def test_rect_left_x_037(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 37, 'izq'), 0.4864864864864865, places=8)

    def test_rect_right_x_037(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 37, 'der'), 0.5135135135135135, places=8)

    def test_rect_mid_x_037(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 37, 'med'), 0.5, places=8)

    def test_rect_left_x_038(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 38, 'izq'), 0.4868421052631579, places=8)

    def test_rect_right_x_038(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 38, 'der'), 0.5131578947368421, places=8)

    def test_rect_mid_x_038(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 38, 'med'), 0.5, places=8)

    def test_rect_left_x_039(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 39, 'izq'), 0.48717948717948717, places=8)

    def test_rect_right_x_039(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 39, 'der'), 0.5128205128205128, places=8)

    def test_rect_mid_x_039(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 39, 'med'), 0.5, places=8)

    def test_rect_left_x_040(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 40, 'izq'), 0.4875, places=8)

    def test_rect_right_x_040(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 40, 'der'), 0.5125, places=8)

    def test_rect_mid_x_040(self):
        self.assertAlmostEqual(Integral.integracion_numerica_rectangulos('x', 0, 1, 40, 'med'), 0.5, places=8)

    def test_simpson38_negative_003(self):
        area, _ = Integral.integracion_numerica_simpson3_8('-x', 0, 1, 3)
        self.assertAlmostEqual(area, -0.5, places=4)

    def test_simpson38_negative_006(self):
        area, _ = Integral.integracion_numerica_simpson3_8('-x', 0, 1, 6)
        self.assertAlmostEqual(area, -0.5, places=4)

    def test_simpson38_negative_009(self):
        area, _ = Integral.integracion_numerica_simpson3_8('-x', 0, 1, 9)
        self.assertAlmostEqual(area, -0.5, places=4)

    def test_simpson38_negative_012(self):
        area, _ = Integral.integracion_numerica_simpson3_8('-x', 0, 1, 12)
        self.assertAlmostEqual(area, -0.5, places=4)

    def test_simpson38_negative_015(self):
        area, _ = Integral.integracion_numerica_simpson3_8('-x', 0, 1, 15)
        self.assertAlmostEqual(area, -0.5, places=4)

    def test_simpson38_negative_018(self):
        area, _ = Integral.integracion_numerica_simpson3_8('-x', 0, 1, 18)
        self.assertAlmostEqual(area, -0.5, places=4)

    def test_simpson38_negative_021(self):
        area, _ = Integral.integracion_numerica_simpson3_8('-x', 0, 1, 21)
        self.assertAlmostEqual(area, -0.5, places=4)

    def test_simpson38_negative_024(self):
        area, _ = Integral.integracion_numerica_simpson3_8('-x', 0, 1, 24)
        self.assertAlmostEqual(area, -0.5, places=4)

    def test_simpson38_negative_027(self):
        area, _ = Integral.integracion_numerica_simpson3_8('-x', 0, 1, 27)
        self.assertAlmostEqual(area, -0.5, places=4)

    def test_simpson38_negative_030(self):
        area, _ = Integral.integracion_numerica_simpson3_8('-x', 0, 1, 30)
        self.assertAlmostEqual(area, -0.5, places=4)

    def test_montecarlo_samples_100(self):
        area, samples = Integral.integracion_numerica_montecarlo('x', 0, 1, 100)
        self.assertEqual(samples, 100)
        self.assertTrue(abs(area - 0.5) < 0.15)

    def test_montecarlo_samples_200(self):
        area, samples = Integral.integracion_numerica_montecarlo('x', 0, 1, 200)
        self.assertEqual(samples, 200)
        self.assertTrue(abs(area - 0.5) < 0.15)

    def test_montecarlo_samples_300(self):
        area, samples = Integral.integracion_numerica_montecarlo('x', 0, 1, 300)
        self.assertEqual(samples, 300)
        self.assertTrue(abs(area - 0.5) < 0.15)

    def test_montecarlo_samples_400(self):
        area, samples = Integral.integracion_numerica_montecarlo('x', 0, 1, 400)
        self.assertEqual(samples, 400)
        self.assertTrue(abs(area - 0.5) < 0.15)

    def test_montecarlo_samples_500(self):
        area, samples = Integral.integracion_numerica_montecarlo('x', 0, 1, 500)
        self.assertEqual(samples, 500)
        self.assertTrue(abs(area - 0.5) < 0.15)

    def test_montecarlo_samples_800(self):
        area, samples = Integral.integracion_numerica_montecarlo('x', 0, 1, 800)
        self.assertEqual(samples, 800)
        self.assertTrue(abs(area - 0.5) < 0.15)

    def test_montecarlo_samples_1000(self):
        area, samples = Integral.integracion_numerica_montecarlo('x', 0, 1, 1000)
        self.assertEqual(samples, 1000)
        self.assertTrue(abs(area - 0.5) < 0.15)

    def test_montecarlo_samples_1500(self):
        area, samples = Integral.integracion_numerica_montecarlo('x', 0, 1, 1500)
        self.assertEqual(samples, 1500)
        self.assertTrue(abs(area - 0.5) < 0.15)

    def test_montecarlo_samples_2000(self):
        area, samples = Integral.integracion_numerica_montecarlo('x', 0, 1, 2000)
        self.assertEqual(samples, 2000)
        self.assertTrue(abs(area - 0.5) < 0.15)

    def test_montecarlo_samples_2500(self):
        area, samples = Integral.integracion_numerica_montecarlo('x', 0, 1, 2500)
        self.assertEqual(samples, 2500)
        self.assertTrue(abs(area - 0.5) < 0.15)

    def test_montecarlo_negative_050(self):
        area, samples = Integral.integracion_numerica_montecarlo('-x', 0, 1, 50)
        self.assertEqual(samples, 50)
        self.assertTrue(abs(area + 0.5) < 0.2)

    def test_montecarlo_negative_100(self):
        area, samples = Integral.integracion_numerica_montecarlo('-x', 0, 1, 100)
        self.assertEqual(samples, 100)
        self.assertTrue(abs(area + 0.5) < 0.2)

    def test_montecarlo_negative_150(self):
        area, samples = Integral.integracion_numerica_montecarlo('-x', 0, 1, 150)
        self.assertEqual(samples, 150)
        self.assertTrue(abs(area + 0.5) < 0.2)

    def test_montecarlo_negative_200(self):
        area, samples = Integral.integracion_numerica_montecarlo('-x', 0, 1, 200)
        self.assertEqual(samples, 200)
        self.assertTrue(abs(area + 0.5) < 0.2)

    def test_montecarlo_negative_250(self):
        area, samples = Integral.integracion_numerica_montecarlo('-x', 0, 1, 250)
        self.assertEqual(samples, 250)
        self.assertTrue(abs(area + 0.5) < 0.2)

    def test_montecarlo_negative_300(self):
        area, samples = Integral.integracion_numerica_montecarlo('-x', 0, 1, 300)
        self.assertEqual(samples, 300)
        self.assertTrue(abs(area + 0.5) < 0.2)

    def test_montecarlo_negative_350(self):
        area, samples = Integral.integracion_numerica_montecarlo('-x', 0, 1, 350)
        self.assertEqual(samples, 350)
        self.assertTrue(abs(area + 0.5) < 0.2)

    def test_montecarlo_negative_400(self):
        area, samples = Integral.integracion_numerica_montecarlo('-x', 0, 1, 400)
        self.assertEqual(samples, 400)
        self.assertTrue(abs(area + 0.5) < 0.2)

    def test_montecarlo_negative_450(self):
        area, samples = Integral.integracion_numerica_montecarlo('-x', 0, 1, 450)
        self.assertEqual(samples, 450)
        self.assertTrue(abs(area + 0.5) < 0.2)

    def test_montecarlo_negative_500(self):
        area, samples = Integral.integracion_numerica_montecarlo('-x', 0, 1, 500)
        self.assertEqual(samples, 500)
        self.assertTrue(abs(area + 0.5) < 0.2)

