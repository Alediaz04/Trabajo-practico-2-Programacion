"""Solicitar al usuario que ingrese números, los cuales se guardarán en una lista.
Finalizar al ingresar el número 0, el cual no debe guardarse. Luego de que se
termina la carga de la lista, solicitar al usuario otro número y crear una lista con
los elementos de la lista original que sean menores que el número dado.
Imprimir esta nueva lista, iterando por ella."""

list_1 = []
num = 1
while num != 0:
    num = int(input("Ingresa un numero para guardar: "))
    list_1.append(num) 
    
    print(len(list_1), list_1)

list_1.remove(0)
num_comparar = int(input("Ingresa un número para comparar: "))

nueva_lista = []
for elemento in list_1:
    if elemento < num_comparar:
        nueva_lista.append(elemento)

print("Elementos menores que ", num_comparar, " : ")
for elemento in nueva_lista:
    print(elemento)

#COMPLETADO y Funcionando    