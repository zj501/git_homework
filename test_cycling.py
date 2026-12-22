import argparse
import unittest

from cycling import average_speed, positive_number, trip_distance, trip_minutes


class CyclingTests(unittest.TestCase):
    def test_average_speed(self):
        self.assertAlmostEqual(average_speed(30, 90), 20)

    def test_trip_distance(self):
        self.assertAlmostEqual(trip_distance(24, 75), 30)

    def test_trip_minutes(self):
        self.assertAlmostEqual(trip_minutes(30, 20), 90)

    def test_invalid_measurements(self):
        for value in ("0", "-1", "nan", "inf"):
            with self.subTest(value=value):
                with self.assertRaises(argparse.ArgumentTypeError):
                    positive_number(value)


if __name__ == "__main__":
    unittest.main()
