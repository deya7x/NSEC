import math
import unittest

from circuit_engine import calculate_circuit, make_voltage_sweep


class CircuitEngineTests(unittest.TestCase):
    def test_series_circuit(self):
        result = calculate_circuit("Series", 12, [100, 200])
        self.assertAlmostEqual(result["equivalent_resistance"], 300)
        self.assertAlmostEqual(result["source_current"], 0.04)
        self.assertAlmostEqual(result["resistors"][0]["voltage"], 4)
        self.assertAlmostEqual(result["resistors"][1]["voltage"], 8)

    def test_parallel_circuit(self):
        result = calculate_circuit("Parallel", 12, [100, 200])
        self.assertAlmostEqual(result["equivalent_resistance"], 100 / 1.5)
        self.assertAlmostEqual(result["source_current"], 0.18)
        self.assertAlmostEqual(result["resistors"][0]["current"], 0.12)
        self.assertAlmostEqual(result["resistors"][1]["current"], 0.06)

    def test_open_series_path(self):
        result = calculate_circuit("Series", 12, [100, 200], open_index=1)
        self.assertTrue(math.isinf(result["equivalent_resistance"]))
        self.assertEqual(result["source_current"], 0)
        self.assertEqual(result["resistors"][1]["voltage"], 12)

    def test_open_parallel_branch(self):
        result = calculate_circuit("Parallel", 12, [100, 200], open_index=0)
        self.assertAlmostEqual(result["source_current"], 0.06)
        self.assertEqual(result["resistors"][0]["current"], 0)
        self.assertAlmostEqual(result["resistors"][1]["current"], 0.06)

    def test_all_parallel_branches_open(self):
        result = calculate_circuit("Parallel", 12, [100], open_index=0)
        self.assertTrue(math.isinf(result["equivalent_resistance"]))
        self.assertEqual(result["source_current"], 0)

    def test_voltage_sweep(self):
        points = make_voltage_sweep("Series", [100, 100], 10, steps=10)
        self.assertEqual(len(points), 11)
        self.assertAlmostEqual(points[-1]["Source current (A)"], 0.05)

    def test_invalid_resistance(self):
        with self.assertRaises(ValueError):
            calculate_circuit("Series", 12, [100, 0])


if __name__ == "__main__":
    unittest.main()
