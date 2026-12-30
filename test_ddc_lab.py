import unittest
from fractions import Fraction as F
import ddc_lab as d


class TestDDC(unittest.TestCase):
    def test_retention(self):
        r = d.retention()
        self.assertEqual(r["ddc"], F(317, 399))
        self.assertEqual(r["cache"], F(256, 399))
        self.assertEqual(r["gap_points"], F(61, 399))
        self.assertEqual(r["ratio"], F(317, 256))
        self.assertEqual((r["ddc_lost"], r["cache_lost"]), (82, 143))
        self.assertEqual(r["loss_cut"], F(61, 143))

    def test_speedup_time(self):
        s = d.speedup_reading()
        self.assertEqual(s["time_left"], (F(20, 53), F(50, 203)))
        self.assertEqual(s["saved"], (F(33, 53), F(153, 203)))
        self.assertEqual(s["range_ratio"], F(406, 265))

    def test_implied_full_evals_noninteger(self):
        vals = d.speedup_reading()["implied_full_evals"].values()
        self.assertTrue(all(v.denominator != 1 for v in vals))

    def test_sign_test(self):
        s = d.sign_test()
        self.assertEqual(s["p_independent_12"], F(1, 4096))
        self.assertEqual(s["scenes_if_balanced"], 6)
        self.assertEqual(s["p_if_scene_is_unit"], F(1, 64))

    def test_amortization(self):
        a = d.calibration_amortization()
        self.assertEqual(a[F(265, 100)], F(424, 11))    # ~38,5 ảnh
        self.assertEqual(a[F(406, 100)], F(1624, 51))   # ~31,8 ảnh

    def test_absolute_accuracy_conditional(self):
        a = d.absolute_accuracy(798)  # đồ chơi: full match đúng nửa prompt
        self.assertEqual(a["full"], F(1, 2))
        self.assertEqual(a["ddc"], F(317, 798))

    def test_pooled_toy(self):
        t = d.pooled_hides_distribution()
        self.assertLess(t["ddc"][0], t["cache"][0])  # thua benchmark đầu
        self.assertEqual(sum(t["ddc"]), 317)
        self.assertEqual(sum(t["cache"]), 256)


if __name__ == "__main__":
    unittest.main()
