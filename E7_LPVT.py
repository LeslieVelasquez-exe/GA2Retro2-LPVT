#RETROALIMENTACIÓN GA2
#Análisis de Sistemas
#Leslie Pamela Velásquez Tzarax (29)

#7. Escribir un programa que pregunte por consola el precio de un producto en
#quetzales con dos decimales y muestre por pantalla el número de quetzales y
#el número de céntimos del precio introducido.

precio = input("Introduce el precio del producto con dos decimales: ")
print(precio[:precio.find('.')], 'quetzales y', precio[precio.find('.') + 1 :], 'céntimos.')