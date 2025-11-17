import math
from abc import ABC, abstractmethod
from math import pi

class Shape(ABC):
    def __init__(self, name):
        self.name = name

    """Добавь абстрактные методы:
    calculate_area() - для расчёта площади"""
    @abstractmethod
    def calculate_area(self):
        pass

    """Добавь абстрактные методы:
    calculate_perimeter() - для расчёта периметра"""
    @abstractmethod
    def calculate_perimeter(self):
        pass

    """Добавь обычный метод:
    info() - возвращает строку с названием фигуры"""
    def info(self,name):
        return 'Фигура'

class Square(Shape):

    def __init__(self, name,side):
        super().__init__(name)
        self.side = side


    def calculate_area(self):
        return self.side * self.side


    def calculate_perimeter(self):
        return 4 * self.side


    def info(self):
        return self.name


    """__str__ - должен возвращать красивое описание фигуры
    Пример: Квадрат со стороной 5 см"""
    def __str__(self):
        return f'Квадрат со стороной {self.side} см'


    """__len__ - должен возвращать значение периметр 
    (или длины окружности)
    Пример: 20"""
    def __len__(self):
        return int(self.calculate_perimeter())


    """__eq__ - должен сравнивать фигуры по площади
    Пример: square1 == square2 → True, если площади равны"""
    def __eq__(self, other):
        self.calculate_area() == other.calculate_area()


class Circle(Shape):

    def __init__(self, name,radius):
        super().__init__(name)
        self.radius = radius


    def calculate_area(self):
        return pi*(self.radius**2)


    def calculate_perimeter(self):
        return 2* pi * self.radius


    def info(self):
        return self.name


    """__str__ - должен возвращать красивое описание фигуры
        Пример: Квадрат со стороной 5 см"""
    def __str__(self):
        return f'Круг с радиусом {self.radius} см'


    """__len__ - должен возвращать значение периметр 
    (или длины окружности)
    Пример: 20"""
    def __len__(self):
        return int(self.calculate_perimeter())


    """__eq__ - должен сравнивать фигуры по площади
    Пример: square1 == square2 → True, если площади равны"""
    def __eq__(self, other):
        self.calculate_area() == other.calculate_area()


class GeometryCalculator:
    @staticmethod
    def validate_positive(number):
        if number <= 0:
            raise ValueError('Число должно быть положительным')

    @staticmethod
    def calculate_diagonal(length,width):
        GeometryCalculator.validate_positive(length)
        GeometryCalculator.validate_positive(width)
        return math.sqrt(length**2 + width**2)

    @staticmethod
    def is_larger(shape1, shape2):
        return shape1.calculate_area() < shape2.calculate_area()


square1 = Square("Квадрат", 5)
square2 = Square("Квадрат", 10)
circle1 = Circle("Круг", 7)

print("--- Описание фигур ---")
print(square1)
print(circle1)

print("\n--- Площадь и периметр ---")
print("Площадь квадрата:", square1.calculate_area())
print("Периметр квадрата:", square1.calculate_perimeter())
print("Площадь круга:", circle1.calculate_area())

print("\n--- Магические методы ---")
print("len(square1) =", len(square1))
print("len(circle1) =", len(circle1))
print("square1 == square2 ?", square1 == square2)

print("\n--- Статические методы ---")
print("Диагональ прямоугольника 3x4:", GeometryCalculator.calculate_diagonal(3, 4))
print("Какая фигура больше по площади? (square2 > circle1):",
      GeometryCalculator.is_larger(square2, circle1))

