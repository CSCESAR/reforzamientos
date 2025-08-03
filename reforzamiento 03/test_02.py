"""
Crea un programa que calcule el Índice de Masa Corporal (IMC) de
una persona.
La fórmula es:
imc = peso/altura^2
En el mensaje también indicar el nombre de la persona indicando su
IMC también
"""
nombre = input("Ingresa tu nombre: ")
peso_masa = float(input("Ingrese el peso de la persona: "))
altura = float(input("Ingrese la altura de la persona: "))
imc = peso_masa / (altura ** 2)

print("Hola {} tu IMC es: {:.2f}".format(nombre, imc))