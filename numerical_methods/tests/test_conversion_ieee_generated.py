import math
import struct
from django.test import SimpleTestCase
from numerical_methods.Conversion import Conversion


class IEEEConversionTests(SimpleTestCase):
    def setUp(self):
        self.conv = Conversion()

    def test_ieee32_roundtrip_000(self):
        value = 0.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_001(self):
        value = -0.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_002(self):
        value = 1.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_003(self):
        value = -1.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_004(self):
        value = 2.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_005(self):
        value = 0.5
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_006(self):
        value = -0.5
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_007(self):
        value = 3.1415926
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_008(self):
        value = -42.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_009(self):
        value = 1e-40
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_010(self):
        value = -1e-40
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_011(self):
        value = 1e-45
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_012(self):
        value = float('inf')
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_013(self):
        value = float('-inf')
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_014(self):
        value = -5.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_015(self):
        value = -4.875
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_016(self):
        value = -4.75
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_017(self):
        value = -4.625
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_018(self):
        value = -4.5
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_019(self):
        value = -4.375
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_020(self):
        value = -4.25
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_021(self):
        value = -4.125
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_022(self):
        value = -4.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_023(self):
        value = -3.875
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_024(self):
        value = -3.75
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_025(self):
        value = -3.625
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_026(self):
        value = -3.5
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_027(self):
        value = -3.375
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_028(self):
        value = -3.25
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_029(self):
        value = -3.125
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_030(self):
        value = -3.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_031(self):
        value = -2.875
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_032(self):
        value = -2.75
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_033(self):
        value = -2.625
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_034(self):
        value = -2.5
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_035(self):
        value = -2.375
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_036(self):
        value = -2.25
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_037(self):
        value = -2.125
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_038(self):
        value = -2.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_039(self):
        value = -1.875
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_040(self):
        value = -1.75
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_041(self):
        value = -1.625
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_042(self):
        value = -1.5
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_043(self):
        value = -1.375
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_044(self):
        value = -1.25
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_045(self):
        value = -1.125
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_046(self):
        value = -1.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_047(self):
        value = -0.875
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_048(self):
        value = -0.75
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_049(self):
        value = -0.625
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_050(self):
        value = -0.5
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_051(self):
        value = -0.375
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_052(self):
        value = -0.25
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_053(self):
        value = -0.125
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_054(self):
        value = 0.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_055(self):
        value = 0.125
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_056(self):
        value = 0.25
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_057(self):
        value = 0.375
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_058(self):
        value = 0.5
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_059(self):
        value = 0.625
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_060(self):
        value = 0.75
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_061(self):
        value = 0.875
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_062(self):
        value = 1.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_063(self):
        value = 1.125
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_064(self):
        value = 1.25
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_065(self):
        value = 1.375
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_066(self):
        value = 1.5
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_067(self):
        value = 1.625
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_068(self):
        value = 1.75
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_069(self):
        value = 1.875
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_070(self):
        value = 2.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_071(self):
        value = 2.125
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_072(self):
        value = 2.25
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_073(self):
        value = 2.375
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_074(self):
        value = 2.5
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_075(self):
        value = 2.625
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_076(self):
        value = 2.75
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_077(self):
        value = 2.875
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_078(self):
        value = 3.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_079(self):
        value = 3.125
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_080(self):
        value = 3.25
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_081(self):
        value = 3.375
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_082(self):
        value = 3.5
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_083(self):
        value = 3.625
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_084(self):
        value = 3.75
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_085(self):
        value = 3.875
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_086(self):
        value = 4.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_087(self):
        value = 4.125
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_088(self):
        value = 4.25
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_089(self):
        value = 4.375
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_090(self):
        value = 4.5
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_091(self):
        value = 4.625
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_092(self):
        value = 4.75
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_093(self):
        value = 4.875
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee32_roundtrip_094(self):
        value = 5.0
        if math.isnan(value):
            self.skipTest('nan')
        s, e, m = self.conv.base10_a_IEEE32bits(value)
        recovered = float(self.conv.IEEE32Bits_a_decimal(s, e, m))
        packed = struct.pack('>f', float(value))
        expected = struct.unpack('>f', packed)[0]
        if math.isinf(expected):
            self.assertTrue(math.isinf(recovered))
            self.assertEqual(math.copysign(1, recovered), math.copysign(1, expected))
        else:
            self.assertEqual(recovered, expected)

    def test_ieee64_roundtrip_000(self):
        value = 0.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_001(self):
        value = -0.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_002(self):
        value = 1.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_003(self):
        value = -1.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_004(self):
        value = 3.141592653589793
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_005(self):
        value = 1e-320
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_006(self):
        value = -1e-320
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_007(self):
        value = float('inf')
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_008(self):
        value = float('-inf')
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_009(self):
        value = -7.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_010(self):
        value = -7.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_011(self):
        value = -7.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_012(self):
        value = -6.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_013(self):
        value = -6.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_014(self):
        value = -6.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_015(self):
        value = -6.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_016(self):
        value = -5.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_017(self):
        value = -5.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_018(self):
        value = -5.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_019(self):
        value = -5.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_020(self):
        value = -4.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_021(self):
        value = -4.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_022(self):
        value = -4.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_023(self):
        value = -4.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_024(self):
        value = -3.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_025(self):
        value = -3.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_026(self):
        value = -3.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_027(self):
        value = -3.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_028(self):
        value = -2.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_029(self):
        value = -2.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_030(self):
        value = -2.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_031(self):
        value = -2.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_032(self):
        value = -1.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_033(self):
        value = -1.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_034(self):
        value = -1.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_035(self):
        value = -1.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_036(self):
        value = -0.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_037(self):
        value = -0.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_038(self):
        value = -0.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_039(self):
        value = 0.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_040(self):
        value = 0.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_041(self):
        value = 0.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_042(self):
        value = 0.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_043(self):
        value = 1.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_044(self):
        value = 1.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_045(self):
        value = 1.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_046(self):
        value = 1.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_047(self):
        value = 2.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_048(self):
        value = 2.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_049(self):
        value = 2.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_050(self):
        value = 2.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_051(self):
        value = 3.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_052(self):
        value = 3.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_053(self):
        value = 3.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_054(self):
        value = 3.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_055(self):
        value = 4.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_056(self):
        value = 4.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_057(self):
        value = 4.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_058(self):
        value = 4.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_059(self):
        value = 5.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_060(self):
        value = 5.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_061(self):
        value = 5.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_062(self):
        value = 5.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_063(self):
        value = 6.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_064(self):
        value = 6.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_065(self):
        value = 6.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_066(self):
        value = 6.75
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_067(self):
        value = 7.0
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_068(self):
        value = 7.25
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee64_roundtrip_069(self):
        value = 7.5
        s, e, m = self.conv.base10_a_IEEE64bits(value)
        recovered = float(self.conv.IEEE64Bits_a_decimal(s, e, m))
        if math.isinf(value):
            self.assertTrue(math.isinf(recovered))
        else:
            self.assertEqual(recovered, float(value))

    def test_ieee32_zero_bits(self):
        s, e, m = self.conv.base10_a_IEEE32bits(0.0)
        self.assertEqual(s, '0')
        self.assertEqual(e, '00000000')
        self.assertEqual(m, '0' * 23)

    def test_ieee32_neg_zero_bits(self):
        s, e, m = self.conv.base10_a_IEEE32bits(-0.0)
        self.assertEqual(s, '1')
        self.assertEqual(e, '00000000')

    def test_ieee32_subnormal_bits(self):
        s, e, m = self.conv.base10_a_IEEE32bits(1e-45)
        self.assertEqual(e, '00000000')
        self.assertNotEqual(m, '0' * 23)

    def test_ieee32_inf_bits(self):
        s, e, m = self.conv.base10_a_IEEE32bits(float('inf'))
        self.assertEqual(e, '11111111')
        self.assertEqual(m, '0' * 23)

    def test_ieee32_nan_bits(self):
        s, e, m = self.conv.base10_a_IEEE32bits(float('nan'))
        self.assertEqual(e, '11111111')
        self.assertNotEqual(m, '0' * 23)

