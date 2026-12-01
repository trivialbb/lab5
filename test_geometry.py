import math
import unittest

import circle
import rectangle
import square
import triangle


class CircleTests(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(3), 9 * math.pi)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(3), 6 * math.pi)

    def test_zero_area(self):
        self.assertEqual(circle.area(0), 0)

    def test_zero_perimeter(self):
        self.assertEqual(circle.perimeter(0), 0)


class SquareTests(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(5), 20)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_fractional_area(self):
        self.assertEqual(square.area(1.5), 2.25)

    def test_fractional_perimeter(self):
        self.assertEqual(square.perimeter(1.5), 6)


class RectangleTests(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle.area(3, 4), 12)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(3, 4), 14)

    def test_zero_width_area(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_zero_width_perimeter(self):
        self.assertEqual(rectangle.perimeter(10, 0), 20)


class TriangleTests(unittest.TestCase):
    def test_area(self):
        self.assertEqual(triangle.area(3, 4), 6)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_fractional_area(self):
        self.assertEqual(triangle.area(5, 3), 7.5)

    def test_fractional_perimeter(self):
        self.assertEqual(triangle.perimeter(2.5, 3, 4), 9.5)
