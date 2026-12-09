import math
def is_positive_number(value):
    return type(value) in (int, float) and value > 0
class Shape:
    __shapes = 0
    def __init__(self, color):
        self.color = color
        Shape.__shapes += 1
    @classmethod
    def shapes(cls):
        return Shape.__shapes
    @property
    def color(self):
        return self._color
    @color.setter
    def color(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Цвет должен быть непустой строкой")
        self._color = value
    def area(self):
        return 0
    def perimetr(self):
        return 0
    def more_than(self, other_shape):
        return self.area() > other_shape.area()
    def info(self, name="Фигура"):
        return f"{name} | цвет: {self.color} | площадь: {self.area()} | периметр: {self.perimetr()}"
class Circle(Shape):
    def __init__(self, color, radius):
        if not is_positive_number(radius):
            raise ValueError("Радиус должен быть числом больше 0")
        super().__init__(color)
        self.radius = radius
    def area(self):
        return round(math.pi * self.radius ** 2, 2)
    def perimetr(self):
        return round(2 * math.pi * self.radius, 2)
    def increase(self, kf):
        if not is_positive_number(kf):
            print("Коэффициент должен быть числом больше 0")
            return
        self.radius *= kf
    def info(self):
        return f"{super().info('Круг')} | радиус: {self.radius}"
class Rectangle(Shape):
    def __init__(self, color, width, height):
        if not is_positive_number(width):
            raise ValueError("Ширина должна быть числом больше 0")
        if not is_positive_number(height):
            raise ValueError("Высота должна быть числом больше 0")
        super().__init__(color)
        self.width = width
        self.height = height
    def area(self):
        return round(self.width * self.height, 2)
    def perimetr(self):
        return round(2 * (self.width + self.height), 2)
    def increase(self, kf):
        if not is_positive_number(kf):
            print("Коэффициент должен быть числом больше 0")
            return
        self.width *= kf
        self.height *= kf
    def info(self, name="Прямоугольник"):
        return f"{super().info(name)} | {self.width} x {self.height}"
class Square(Rectangle):
    def __init__(self, color, side):
        super().__init__(color, side, side)
    def info(self):
        return super().info("Квадрат")
class Triangle(Shape):
    def __init__(self, color, side1, side2, side3):
        for side in (side1, side2, side3):
            if not is_positive_number(side):
                raise ValueError("Каждая сторона должна быть числом больше 0")
        if (
            side1 >= side2 + side3
            or side2 >= side1 + side3
            or side3 >= side1 + side2
        ):
            raise ValueError("Такой треугольник не существует")
        super().__init__(color)
        self.side1 = side1
        self.side2 = side2
        self.side3 = side3
    def perimetr(self):
        return round(self.side1 + self.side2 + self.side3, 2)
    def area(self):
        p = (self.side1 + self.side2 + self.side3) / 2
        area = math.sqrt(p * (p - self.side1) * (p - self.side2) * (p - self.side3))
        return round(area, 2)
    def info(self):
        return f"{super().info('Треугольник')} | стороны: {self.side1}, {self.side2}, {self.side3}"
if __name__ == "__main__":
    circle = Circle("красный", 5)
    rectangle = Rectangle("синий", 4, 6)
    square = Square("зелёный", 5)
    triangle = Triangle("жёлтый", 3, 4, 5)
    print("Количество фигур:", Shape.shapes())
    figures = [circle, rectangle, square, triangle]
    for figure in figures:
        print(figure.info())
    print(circle.more_than(square))      
    print(rectangle.more_than(square))    
    print(triangle.more_than(rectangle))  
    largest = figures[0]
    for figure in figures[1:]:
        if figure.more_than(largest):
            largest = figure
    print("Самая большая фигура:", largest.info())
    circle.increase(2)
    square.increase(2)
    print(circle.area())  
    print(square.info())  
    try:
        Triangle("жёлтый", 1, 2, 10)
    except ValueError as error:
        print("Ошибка:", error)

    try:
        Circle("красный", -3)
    except ValueError as error:
        print("Ошибка:", error)

    try:
        circle.color = " "
    except ValueError as error:
        print("Ошибка:", error)
    try:
        circle.increase(0)
    except ValueError as error:
        print("Ошибка:", error)

    print("Цвет круга:", circle.color)      
    print("Радиус круга:", circle.radius)   
    print("Количество фигур:", Shape.shapes())  