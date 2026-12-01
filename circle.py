import math



def area(r):
    """Возвращает площадь круга по радиусу r.

    >>> round(area(3), 4)
    28.2743
    """
    return math.pi * r * r


def perimeter(r):
    """Возвращает длину окружности по радиусу r.

    >>> round(perimeter(3), 4)
    18.8496
    """
    return 2 * math.pi * r

