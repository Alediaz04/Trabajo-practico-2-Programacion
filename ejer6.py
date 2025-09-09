#Cree un diccionario con los nombres de 5 personas de su familia y sus edades.
#Indicar el integrante más grande y el mas chico

familia = {
    "ale" : 51,
    "Jaqui" : 46,
    "narella" : 27,
    "ragnar" : 1,
    "dani" : 20

}

#Buscar edad maxima

max_edad = max(familia.values())

print(f"Edad mayor: {max_edad}")
persona_mayor = [nombre for nombre, edad in familia.items() if edad == max_edad][0]

min_edad = min(familia.values())

print(f"Edad menor: {min_edad}")
persona_menor = [nombre for nombre, edad in familia.items() if edad == min_edad][0]

print(f"La persona mayor es: {persona_mayor} con {max_edad} años")
print(f"La persona mas chica es: {persona_menor} con {min_edad}")

#COMPLETADO y 