# Функции библиотеки

## Круг
r — радиус.

### `circle.area(r)`
Возвращает площадь круга по радиусу r. Формула: πr².

```pycon
>>> import circle
>>> round(circle.area(3), 4)
28.2743
```

### `circle.perimeter(r)`
Возвращает длину окружности по радиусу r. Формула: 2πr.

```pycon
>>> import circle
>>> round(circle.perimeter(3), 4)
18.8496
```

## Квадрат
a — сторона.

### `square.area(a)`
Возвращает площадь квадрата со стороной a. Формула: a².

```pycon
>>> import square
>>> square.area(5)
25
```

### `square.perimeter(a)`
Возвращает периметр квадрата со стороной a. Формула: 4a.

```pycon
>>> import square
>>> square.perimeter(5)
20
```

## Прямоугольник
a и b — смежные стороны.

### `rectangle.area(a, b)`
Возвращает площадь прямоугольника со сторонами a и b. Формула: ab.

```pycon
>>> import rectangle
>>> rectangle.area(3, 4)
12
```

### `rectangle.perimeter(a, b)`
Возвращает периметр прямоугольника со сторонами a и b. Формула: 2(a + b).

```pycon
>>> import rectangle
>>> rectangle.perimeter(3, 4)
14
```

## Треугольник
a — основание, h — высота к этому основанию. В функции периметра a, b и c — длины трёх сторон.

### `triangle.area(a, h)`
Возвращает площадь треугольника по основанию a и высоте h к нему. Формула: ah / 2.

```pycon
>>> import triangle
>>> triangle.area(3, 4)
6.0
```

### `triangle.perimeter(a, b, c)`
Возвращает периметр треугольника со сторонами a, b и c. Формула: a + b + c.

```pycon
>>> import triangle
>>> triangle.perimeter(3, 4, 5)
12
```

