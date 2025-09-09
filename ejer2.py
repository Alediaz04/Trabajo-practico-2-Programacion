"""Leer una secuencia de 10 números, almacenarlos en una lista y mostrar la suma
de los elementos que ocupan posiciones pares y el mayor número de los que
ocupan posiciones impares."""

lista = []
suma = 0
mayor = 0
for indice in range(10):
    numero = int(input("Ingresa un número:"))
    lista.append(numero)
    if(numero %2 == 0):
        suma = suma + numero
    else: 
        if numero > mayor:
                mayor = numero

print("La suma es:", suma)
print("El mayor de los impares es", mayor)
#COMPLETADO y funcionando