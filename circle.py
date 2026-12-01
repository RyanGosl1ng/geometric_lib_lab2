import math

def area(r):
    """
    Вычисляет площадь круга.
    r — радиус круга.
    >>> round(area(2), 2)
    12.57
    """
    return math.pi * r * r

def perimeter(r):
    """
    Вычисляет длину окружности.
    r — радиус круга.
    >>> round(perimeter(2), 2)
    12.57
    """
    return 2 * math.pi * r  