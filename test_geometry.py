import unittest
import math
import circle
import square
import rectangle
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(5), 25 * math.pi)

    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_fraction(self):
        self.assertAlmostEqual(circle.area(0.5), 0.25 * math.pi)

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(5), 10 * math.pi)

    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter_fraction(self):
        self.assertAlmostEqual(circle.perimeter(0.5), math.pi)


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(5), 25)

    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_area_fraction(self):
        self.assertEqual(square.area(0.5), 0.25)

    def test_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_perimeter_zero(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_fraction(self):
        self.assertEqual(square.perimeter(0.5), 2)


class RectangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle.area(4, 5), 20)

    def test_area_zero(self):
        self.assertEqual(rectangle.area(5, 0), 0)

    def test_area_fraction(self):
        self.assertEqual(rectangle.area(0.5, 4), 2)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(4, 5), 18)

    def test_perimeter_zero(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_perimeter_fraction(self):
        self.assertEqual(rectangle.perimeter(0.5, 4), 9)


class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        self.assertEqual(triangle.area(3, 4, 5), 6)

    def test_area_zero(self):
        self.assertEqual(triangle.area(5, 5, 0), 0)

    def test_area_fraction(self):
        self.assertEqual(triangle.area(1.5, 2, 2.5), 1.5)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_zero(self):
        self.assertEqual(triangle.perimeter(0, 100000, 0), 0)

    def test_perimeter_fraction(self):
        self.assertEqual(triangle.perimeter(1.5, 2, 2.5), 6)



if __name__ == '__main__':
    unittest.main()