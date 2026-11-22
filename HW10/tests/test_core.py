import unittest

import nqu_statkit as ns


class TestNQUStatKit(unittest.TestCase):
    def setUp(self):
        self.data = [10, 20, 20, 30, 40]

    def test_mean(self):
        self.assertEqual(ns.mean(self.data), 24)

    def test_median_odd_and_even(self):
        self.assertEqual(ns.median([5, 1, 3]), 3)
        self.assertEqual(ns.median([1, 2, 3, 4]), 2.5)

    def test_mode(self):
        self.assertEqual(ns.mode(self.data), [20])
        self.assertEqual(ns.mode([1, 1, 2, 2, 3]), [1, 2])

    def test_minimum_maximum_and_range(self):
        self.assertEqual(ns.minimum(self.data), 10)
        self.assertEqual(ns.maximum(self.data), 40)
        self.assertEqual(ns.data_range(self.data), 30)

    def test_variance_and_standard_deviation(self):
        self.assertEqual(ns.population_variance([2, 4, 4, 4, 5, 5, 7, 9]), 4)
        self.assertEqual(ns.sample_variance([1, 2, 3]), 1)
        self.assertEqual(ns.population_stddev([2, 4, 4, 4, 5, 5, 7, 9]), 2)
        self.assertEqual(ns.sample_stddev([1, 2, 3]), 1)

    def test_percentile(self):
        self.assertEqual(ns.percentile([10, 20, 30, 40], 0), 10)
        self.assertEqual(ns.percentile([10, 20, 30, 40], 50), 25)
        self.assertEqual(ns.percentile([10, 20, 30, 40], 100), 40)

    def test_frequency_table(self):
        self.assertEqual(ns.frequency_table([3, 1, 3, 2, 1, 3]), {1: 2, 2: 1, 3: 3})

    def test_describe(self):
        result = ns.describe([1, 2, 3])
        self.assertEqual(result["count"], 3)
        self.assertEqual(result["mean"], 2)
        self.assertEqual(result["median"], 2)
        self.assertEqual(result["mode"], [1, 2, 3])

    def test_empty_data(self):
        with self.assertRaises(ValueError):
            ns.mean([])

    def test_non_numeric_data(self):
        with self.assertRaises(TypeError):
            ns.mean([1, "two", 3])

    def test_sample_variance_requires_two_values(self):
        with self.assertRaises(ValueError):
            ns.sample_variance([5])

    def test_percentile_range(self):
        with self.assertRaises(ValueError):
            ns.percentile([1, 2, 3], 120)


if __name__ == "__main__":
    unittest.main()
