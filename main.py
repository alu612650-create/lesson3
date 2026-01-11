# урок 3
# робота з кількома класами.
# Звязок між класами - коли класи взаємодіють між собою (Школа - Учень, - Клас - Учень, Школа - клас - Керівник - Учні)
from operator import add

# задача1
# class Human:
#
#     def __init__(self,name="Name"):
#         self.name= name
#
# class Car:
#
#     def __init__(self,brand="Brand"):
#         self.brand= brand
#         self.passenger=[]
#
#         def add_car(self, avto):
#             self.cars.append(avto)
#
#     def show(self):
#         if self.passenger!=[]:
#             print(f"Brand:{self.brand} passenger:")
#             for passenger in self.passenger:
#                 print(passenger.name)
#
#
# nick=Human("Nick")
# anna=Human("Anna")
# car=Сar("Audi")
# car.add_passenger(nick)
# car.add_passenger(anna)
# car.show()





# задача2
# class Avto:
#     def __init__(self, brand, model, year, price):
#         self.brand = brand
#         self.model = model
#         self.year = year
#         self.price = price
#
#     def info(self):
#         return f"{self.brand} {self.model}, {self.year} р., ціна: {self.price} грн"
#
#
# class CarDealership:
#     def __init__(self, name):
#         self.name = name
#         self.cars = []
#
#     def add_car(self, car):
#         self.cars.append(car)
#
#     def show_cars(self):
#         print(f"Автосалон: {self.name}")
#         if not self.cars:
#             print("Автомобілі відсутні")
#         else:
#             for car in self.cars:
#                 print(car.info())
#
#
#
# car1 = Avto("Toyota", "Corolla", 2020, 450000)
# car2 = Avto("BMW", "X5", 2022, 1200000)
#
# dealership = CarDealership("АвтоСвіт")
# dealership.add_car(car1)
# dealership.add_car(car2)
#
# dealership.show_cars()






# задача3
# class Student:
#     def __init__(self, name, age, grade):
#         self.name = name
#         self.age = age
#         self.grade = grade
#
#     def info(self):
#         return f"Учень: {self.name}, вік: {self.age}, клас: {self.grade}"
#
#
# class Group:
#     def __init__(self, name):
#         self.name = name
#         self.students = []
#
#     def add_student(self, student):
#         self.students.append(student)
#
#     def show_students(self):
#         print(f"Група: {self.name}")
#         if not self.students:
#             print("Учні відсутні")
#         else:
#             for student in self.students:
#                 print(student.info())
#
#
# # учні
# student1 = Student("Андрій", 14, "9-Г")
# student2 = Student("Олена", 13, "7-А")
#
# # створення групи
# group = Group("Інформатика")
#
# # додавання учнів до групи
# group.add_student(student1)
# group.add_student(student2)

# виведення учнів
# group.show_students()



# урок 4

# Приклад 1

# class Grandparent:
#     eyes = "blue"
#
# class Parent (Grandparent):
#         hair="black"
#         height=170
#
# class Child(Parent):  # Успадкування - передача властивостей від батьківського класу дочірньому (дитині)
#     age=15
#
# anna =Child()
# print(anna.hair)
# print(anna.age)

# Приклад 2

# Множинне успадкування
# class Class1:
#     a=15
#
# class Class2:
#     b=20
#
#
# class Class3(Class1,Class2):
#     c=24
#
# c3=Class3()
# print(c3.a)
# print(c3.b)
# print(c3.c)
#
#
# class Child(Parent):
#     age=15
#
#     def __init__(self):
#         super().about() #super() - передає метод (функцію) з батьківського класу дочірньому
#
# anna =Child()
# print(anna.hair)
# print(anna.age)
# print(anna.about())


#  задача 1

# class Shape:
#     color = "color"
#
#     def area(self):
#         return 0
#
#
# class Circle(Shape):   # успадкування від Shape
#     radius = 0
#
#     def area(self):
#         return 3.14 * self.radius * self.radius
#
#
# class Rectangle(Shape):   # успадкування від Shape
#     width = 0
#     height = 0
#
#     def area(self):
#         return self.width * self.height
#
# circle = Circle()
# circle.color = "red"
# circle.radius = 5
#
#
# rectangle = Rectangle()
# rectangle.color = "blue"
# rectangle.width = 4
# rectangle.height = 6
#
#
#
# print("Коло:")
# print("Колір:", circle.color)
# print("Площа:", circle.area())
#
# print("Прямокутник:")
# print("Колір:", rectangle.color)
# print("Площа:", rectangle.area())



 # задача2

class AudioPlayer:
    def play_audio(self):
        print("Відтворюється аудіо...")


class VideoPlayer:
    def play_video(self):
        print("Відтворюється відео...")



class MultimediaPlayer(AudioPlayer, VideoPlayer):
    def play(self):
        print("Відтворюється мультимедійний файл...")



player = MultimediaPlayer()


player.play_audio()
player.play_video()
player.play()