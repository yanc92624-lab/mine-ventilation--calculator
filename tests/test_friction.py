"""Tests for mine_vent.friction (stdlib unittest, no third-party deps)."""

import unittest

from mine_vent.friction import friction_resistance, pressure_drop, summarize


class TestFrictionResistance(unittest.TestCase):
    def test_known_value(self):
        # R = 0.004 * 100 * 12 / 10**3 = 0.0048
        r = friction_resistance(alpha=0.004, length=100, perimeter=12, area=10)
        self.assertAlmostEqual(r, 0.0048, places=6)

    def test_pressure_drop(self):
        # h = 0.0048 * 10**2 = 0.48 Pa
        h = pressure_drop(0.0048, airflow=10)
        self.assertAlmostEqual(h, 0.48, places=6)

    def test_main_intake_roadway(self):
        # A realistic main intake: α=0.0035, L=500, U=14.5, S=12, Q=30
        result = summarize(0.0035, 500, 14.5, 12, 30)
        self.assertAlmostEqual(result["R"], 0.0035 * 500 * 14.5 / 12 ** 3, places=6)
        self.assertAlmostEqual(result["h"], result["R"] * 30 ** 2, places=4)
        self.assertGreater(result["h"], 0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            friction_resistance(alpha=0.004, length=100, perimeter=12, area=0)
        with self.assertRaises(ValueError):
            friction_resistance(alpha=-0.004, length=100, perimeter=12, area=10)
        with self.assertRaises(ValueError):
            pressure_drop(-0.1, airflow=10)


if __name__ == "__main__":
    unittest.main()
