"""
1. Escribe un programa que convierta cierta cantidad de soles a dólares,
usando un tipo de cambio que se proporciona en el programa.
Estos valores estarán dentro de sus variables respectivamente.
La salida mostrará tres cambios que hagas respectivamente de tres
montos a convertir.
"""
tipo_cambio = 3.6

monto_soles_1 = 234
monto_soles_2 = 345
monto_soles_3 = 456


monto_dolar_1 = monto_soles_1 / tipo_cambio
monto_dolar_2 = monto_soles_2 / tipo_cambio
monto_dolar_3 = monto_soles_3 / tipo_cambio

print("{} soles es igual a {:.2f} dólares".format(monto_soles_1, monto_dolar_1))
print("{} soles es igual a {:.2f} dólares".format(monto_soles_2, monto_dolar_2))
print("{} soles es igual a {:.2f} dólares".format(monto_soles_3, monto_dolar_3))