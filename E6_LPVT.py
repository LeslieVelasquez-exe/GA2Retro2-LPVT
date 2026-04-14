#RETROALIMENTACIÓN GA2
#Análisis de Sistemas
#Leslie Pamela Velásquez Tzarax (29)

#6. Escribir un programa que pregunte el correo electrónico del usuario en la
#consola y muestre por pantalla otro correo electrónico con el mismo nombre
#(la parte delante de la arroba @) pero con dominio edu.gt

email = input("Introduce tu correo electrónico: ")
print(email[:email.find('@')] + '@edu.gt')