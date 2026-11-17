import math

def area(r):
    """
    Вычисляет площадь круга.
    r — радиус круга.
    Пример: area(2) возвращает примерно 12.57.
    """
    return math.pi * r * r

def perimeter(r):
    """
    Вычисляет длину окружности.
    r — радиус круга.
    Пример: perimeter(2) возвращает примерно 12.57.
    """
    return 2 * math.pi * r  