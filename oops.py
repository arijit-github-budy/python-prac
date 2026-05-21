# class Animal:
#     anm = ""

#     def  __init__(self, anm=""):
#         self.anm = anm

#     def display(self):
#         print("This is an animal")

# Animals = Animal("Dog")
# print(Animals)
# print(Animals.anm)
# Animals.display()

## Getter setter
# class MyClass:
#     company="selll"
#     def __init__(self, value):
#         self._value = value
#         self.__firstname = "Arijit"
    
#     def show(self):
#         print(f"Value is {self._value}")

#     ## Getter
#     @property
#     def ten_value(self):
#         return 10 * self._value
    
#     ## Setter
#     @ten_value.setter
#     def ten_value(self, new_value):
#         self._value = new_value / 10

# obj1 = MyClass(10)
# obj1.show()
# print(obj1.ten_value)
# obj1._value = 67
# print(obj1.ten_value)
# print(obj1._MyClass__firstname) ## Name mangling
# print(MyClass.company)

# ## Class method
# class Employee:
#     company = "Apple"

#     ## associate to instance
#     def show(self):
#         print(f"The name is {self.name} and company is {self.company}")

#     ## Associate to class
#     @classmethod
#     def changeComapny(cls, newCompany):
#         cls.company = newCompany

# e1 = Employee()
# e1.name = "Arijit"
# e1.show()
# e1.changeComapny("Tesla")
# e1.show()
# print(Employee.company)

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         self.version = 1

# p = Person("John", 30)
# print(dir(p))
# print(p.__dict__)
# print(help(Person))

## Dunder  / Magic method
class Person:
    def __init__(self, name):
        self.name = name

    def __len__(self):
        l = 0
        for chr in self.name:
            l += 1
        
        return l

    def __str__(self):
        return f"The name of the person is {self.name} str"
    
    def __repr__(self):
        return f"Employee('{self.name}')"
    
    def __call__(self, *args, **kwds):
        return f"Employee name {self.name} is being called"
    
p1 = Person("Arijit Roy")
print(p1)
print(len(p1))
print(str(p1))
print(p1())

# class Animal:
#     def __init__(self, name):
#         self.name = name

# class Human:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# class Robot(Human, Animal):
#     def __init__(self, name, age, model):
#         # Animal.__init__(self, name)
#         # Human.__init__(self, name, age)
#         super().__init__(name, age)
#         self.model = model

# robot1 = Robot("Robo", 5, "X1000")
# print(robot1.name)  # Output: Robo
# print(robot1.age)   # Output: 5
# print(robot1.model) # Output: X1000


# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass

# class Rectangle(Shape):
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height
    
# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return 3.14 * self.radius ** 2
    
# rect = Rectangle(5, 10)
# print("Area of Rectangle:", rect.area())
# circle = Circle(7)
# print("Area of Circle:", circle.area())


# class Animal:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     ## Dunder method to return a string representation of the object
#     def __str__(self):
#         return f"Animal: {self.name}"
    
#     def __add__(self, other):
#         sum = self.age
#         for obj in other:
#             sum += obj.age
#         return f"sum of ages: {sum}"


# obj1 = Animal("Dog", 5)
# obj2 = Animal("Cat", 3)
# obj3 = Animal("Mouse", 5)
# print(obj1)  # Output: Animal: Dog
# print(obj2)  # Output: Animal: Cat
# print(obj1 + (obj2, obj3))  # Output: sum of ages: 13

# def decorator(func):
#     def wrapper(*args):
#         print("Before the function call")
#         func(*args)
#         print("After the function call")
#     return wrapper

# @decorator
# def selfHello(*args):
#     print(f"Hello, I am a self function! {args[0]}, {args[1]}")

# selfHello("Argument 1", "Argument 2")

# def information(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")

# information(name="John", age=30, city="New York")


# lists = []

# for i in range(21):
#     if i % 2 == 0:
#         lists.append(i)

# print(lists)

# results = [i for i in range(21) if i % 2 == 0]
# dicts = {i: i**2 for i in range(21) if i % 2 == 0}
# print(results)
# print(dicts)


# addition = lambda x,y: x+y
# print(addition(5, 10))

# mod_results = lambda num: "even" if num % 2 == 0 else "odd"
# print(mod_results(5))
# print(mod_results(10))

# ## Map function
# numbers = [1, 2, 3, 4, 5]
# squared = list(map(lambda x: x**2, numbers))
# print(squared)

# ## filter function
# even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
# print(even_numbers)


# ## reduce funcion
# from functools import reduce
# total_num = reduce(lambda x,y: x+y, numbers)
# print(total_num)

# ##zip function
# list1 = [1, 2, 3]   
# list2 = ['a', 'b', 'c']
# zipped = list(zip(list1, list2))
# print(zipped)