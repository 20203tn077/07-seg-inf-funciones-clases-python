print('\n\nIMPORTACIÓN DE UN MÓDULO\n')

import general
my_colors = ["blue", "red", "green", "yellow"]
general.my_function_B(my_colors)
print (general.aStudent)


print('\n\nIMPORTACIÓN DE MÓDULO CON ALIAS\n')

import general as g
my_colors = ["blue", "red", "green", "yellow"]
g.my_function_B(my_colors)
print (g.aStudent)


print('\n\nIMPORTACIÓN DE UNA SOLA PARTE DEL MÓDULO\n')

from general import aStudent
#from general import * <-- De esta forma no haría falta usar "general." para utilizar cada parte
print (aStudent)