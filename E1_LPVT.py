#RETROALIMENTACIÓN GA2
#Análisis de Sistemas
#Leslie Pamela Velásquez Tzarax (29)

#Escribir un programa que pregunte el nombre del usuario en la consola y un
#número entero e imprima por pantalla en líneas distintas el nombre del
#usuario tantas veces como el número introducido.

nombre = input("¿Cómo te llamas? ")
n = input("Introduce un número entero: ")
print((nombre + "\n") * int(n))