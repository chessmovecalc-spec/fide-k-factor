import unittest
from fide_k_factor import k_factor, expected_score, rating_change


class T(unittest.TestCase):
    def test_new_player_k40(self):
        self.assertEqual(k_factor(1500, 10), 40)
        self.assertEqual(k_factor(1500, 29), 40)

    def test_established_k20(self):
        self.assertEqual(k_factor(1500, 30), 20)
        self.assertEqual(k_factor(2399, 500), 20)

    def test_master_k10(self):
        self.assertEqual(k_factor(2400, 500), 10)
        self.assertEqual(k_factor(2350, 500, reached_2400=True), 10)

    def test_junior_k40_until_2300(self):
        self.assertEqual(k_factor(2000, 100, age=15), 40)
        self.assertEqual(k_factor(2300, 100, age=15), 20)
        self.assertEqual(k_factor(2000, 100, age=18), 20)

    def test_equal_ratings_expected_half(self):
        self.assertAlmostEqual(expected_score(1800, 1800), 0.5)

    def test_100_points_higher(self):
        self.assertAlmostEqual(expected_score(1600, 1500), 0.6401, places=4)

    def test_400_cap(self):
        self.assertAlmostEqual(expected_score(2000, 1200), expected_score(2000, 1600))
        self.assertAlmostEqual(expected_score(2000, 1200, cap=False), 0.9901, places=4)

    def test_rating_change_worked_example(self):
        # 1600 beats 1500 with K=20: 20 * (1 - 0.6401) = +7.2
        self.assertAlmostEqual(rating_change(1600, 1500, 1, 20), 7.198, places=2)
        # and loses 12.8 if they lose
        self.assertAlmostEqual(rating_change(1600, 1500, 0, 20), -12.802, places=2)

    def test_bad_score(self):
        with self.assertRaises(ValueError):
            rating_change(1500, 1500, 2, 20)


if __name__ == "__main__":
    unittest.main()
