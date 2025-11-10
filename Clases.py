print('\n\nPRUEBA DE CLASE CON CONSTRUCTOR\n')

class Car:
    total_cars = 1
    
    def __init__(self, car_type, transmission, color):
        self.car_type = car_type
        self.transmission = transmission
        self.color = color
        self.speed = 100

c1 = Car("Sport", "Manual", "red")
c2 = Car("SUV", "CVT", "blue")

print(c1.car_type, c1.transmission, c1.color)
print(c2.car_type, c2.transmission, c2.color)
Car.total_cars=55
print(c1.total_cars,c2.total_cars)


print('\n\nCLASE CON MÉTODO\n')

class Car:
    total_cars = 1

    def __init__(self, car_type, transmission, color):
        self.car_type = car_type
        self.transmission = transmission
        self.color = color
        self.speed = 200

    def description(self):
        print("I am a powerful "+ self.color + " car")

c1 = Car("Sport", "Manual", "red")
c1.description()


print('\n\nUSO DE PARÁMETRO SELF CON NOMBRE PERSONALIZADO\n')

class Car:
    total_cars = 1
    
    def __init__(obj, car_type, transmission, color):
        obj.car_type = car_type
        obj.transmission = transmission
        obj.color = color
        obj.speed = 200
        
    def description(other):
        print("I am a powerful "+ other.color + " car")
        
c1 = Car("Sport", "Manual", "red")
c1.description()


print('\n\nMODIFICACIÓN DE PROPIEDADES DE OBJETO\n')

class Car:
    total_cars = 0
    
    def __init__(obj, car_type="Sedan", transmission="Manual", color="White"):
        obj.car_type = car_type
        obj.transmission = transmission
        obj.color = color
        obj.speed = 130
        Car.total_cars = Car.total_cars + 1
        
    def description(other):
        print("I am a powerful "+ other.color + " car")
        
c1 = Car()
c1.description()
c1.color = "Green"
c1.description()


print('\n\nHERENCIA\n')
print('\nUso de clase padre\n')

class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname
    def printname(self):
        print(self.firstname, self.lastname)

x = Person("John", "Doe")
x.printname()

print('\nUso de clase hija\n')

class Student(Person):
    def __init__(self, fname, lname):
        Person.__init__(self, fname, lname)
        self.graduationyear = 2022

x = Student("John", "Doe")
x.printname()
print(x.graduationyear)