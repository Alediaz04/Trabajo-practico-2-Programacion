#Dadas 2 listas A y B de igual número de elementos, se desea generar e imprimir
#una lista C conteniendo las sumas: A[i] + B[i] = C[i]. También indicar (solo
#imprimir por pantalla) aquellos elementos que están en A y no están en B
# Listas de ejemplo
list_A = [1, 2, 3, 4, 5]
list_B = [5, 2, 0, 4, 1]


list_C = []
for i in range(len(list_A)):
    list_C.append(list_A[i] + list_B[i])

print("Lista C: ", list_C)

print("Elementos en A que no están en B:")
for elemento in list_A:
    if elemento not in list_B:
        print(elemento)

#COMPLETADO y funcionando