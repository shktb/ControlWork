# Задание №1
import math


class Person:
    def __init__(self, age=None):
        self.__age = age

    def set_age(self, age):
        if age < 0:
            print("Возраст некорректный")
        else:
            self.__age = age

    def get_age(self):
        return f"Возвраст: {self.__age}"

p = Person()
p.set_age(20)
print(p.get_age())
p.set_age(-9)

#Задание №2

class Animal:
    def __init__(self, name):
        self.name = name


class Dog(Animal):
    def speak(self):
        return f"{self.name}: WOOF!!!"

class Cat(Animal):
    def speak(self):
        return f"{self.name}: MEOW!!!"

dog = Dog('Budyy')
print(dog.speak())
cat = Cat('Tom')
print(cat.speak())

#Задание №3

class Vehicle:
    def move (self):
        return "Vehicle is moving"

class Car(Vehicle):
    def move(self):
        return "Car is driving"
class Bycicle(Vehicle):
    def move(self):
        return "Bycicle is pedaling"

def move(vehicle):
    return vehicle.move()

car = Car()
bike = Bycicle()
print(move(car))
print(move(bike))

#Задание №4

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return round(self.radius * self.radius * math.pi, 2)


rect = Rectangle(10, 20)
print(rect.area())
circ = Circle(7)
print(circ.area())