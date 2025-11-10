print('\n\nFUNCIÓN QUE IMPRIME NÚMEROS EN UN RANGO\n')

def my_function():
    print("Inside my_funtion()")
    x = range(5,50,2)
    for n in x:
        print(n,end="-")

print("Out of the function")
my_function()
print("\nOther operations")
my_function()
print("\nEnd of the program")


print('\n\nFUNCIÓN QUE IMPRIME COLORES DE UN ARREGLO\n')

def my_function_B(colors):
    for x in colors:
        print(x)
        
my_colors = ["blue", "red", "green", "yellow"]
my_function_B(my_colors)


print('\n\nFUNCIÓN CON ARGUMENTOS\n')

def my_function2(fname):
    print(fname + " Student")
my_function2("Luis")
my_function2("Gina")
my_function2("Carlos")
my_function2("Diana")


print('\n\nFUNCIÓN CON ARGUMENTOS QUE CONDICIONAN EL RESULTADO\n')

def my_function3(fname, quarter):
    if quarter > 6:
        print(fname + " is going to be an engineer")
    else:
        print(fname + " is going to be a technician")

my_function3("Luis",4)
my_function3("Gina",8)
my_function3("Carlos",10)
my_function3("Diana",3)


print('\n\nLLAMADA A FUNCIÓN CON ARGUMENTOS NOMBRADOS\n')

def my_function4(student1, student2, student3):
    print("The youngest child is " + student3)
    
my_function4(student3 = "Gaby", student1 = "Alberto", student2 = "Angel")


print('\n\nFUNCIÓN CON VALOR POR DEFECTO EN ARGUMENTO\n')

def my_function5(language = "Python"):
    print("I am programming in " + language)

my_function5("Java")
my_function5()
my_function5("C")
my_function5()
my_function5("Ruby")


print('\n\nUSO DE RETURN EN FUNCIONES\n')

def my_function6(x = 1):
    return 5 * x

variable1=my_function6(3)
variable2=my_function6(7)

print(variable1, variable2, my_function6(9))


print('\n\nFUNCIÓN RECURSIVA\n')

def factorial(n):
    if n == 1:
        return n
    else:
        return n*factorial(n-1)

print(factorial(2))
print(factorial(4))
print(factorial(6))
print(factorial(10))