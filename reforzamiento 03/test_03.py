"""
Escribe un programa que reciba dos flotantes, luego estos pasarán a
ser convertidos en enteros. Indique si el primero es múltiplo del
segundo. Usar mod para la verificación si el residuo es 0

"""

numero_1 = int(input("Ingrese un numero: "))
numero_2 = int(input("Ingrese un numero: "))

if numero_2 !=0:
    if  numero_1 % numero_2 == 0:
        print("El número {} es múltiplo de {}".format(numero_1, numero_2))
    else:
        print("El número {} no es multiplo de {}".format(numero_1, numero_2))
else:
    print("No se puede dividir entre un numero cero".format(numero_1, numero_2))