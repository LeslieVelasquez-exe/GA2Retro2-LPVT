#RETROALIMENTACIÓN GA2
#Análisis de Sistemas
#Leslie Pamela Velásquez Tzarax (29)

#9. Escribir un programa que pregunte por consola por los productos de una cesta
#de la compra, separados por comas, y muestre por pantalla cada uno de los
#productos en una línea distinta.

cesta = input('Introduce los productos de la cesta de la compra separados por comas: ')

#Solución 1.
print(cesta.replace(',','\n'))

#Solución 2.
print('\n'.join(cesta.split(',')))