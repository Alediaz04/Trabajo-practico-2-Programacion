"""Dado una lista de 10 nombres de personas, realice un programa que cargue la
lista, la ordene de forma ascendente y la muestre por pantalla ordenado. Python
nos brinda la función “sorted” para realizar dicho procedimiento, pero la idea es
que el ejercicio se resuelva utilizando algoritmia propia de algún método de
ordenamiento existente."""

datos = []

for nombres in range(10):
      nombres = input("Ingresa un nombre: ")
      datos.append(nombres)

print("nombres: ", len(datos))
auxiliar = ''

for i in range (len(datos)):
     for j in range(i+1, len(datos)):
        

         if(datos[i].lower()>datos[j].lower()): 
                 auxiliar = datos[i] 
                 datos[i] = datos[j]
                 datos[j] = auxiliar
                 print(datos)

print(datos) 

#COMPLETADO y funcionando


