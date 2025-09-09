"""Cree un diccionario que contenga el nombre de una ciudad, el país al que
pertenece y la cantidad de habitantes que tiene. Hacer un menú iterativo que
permita al usuario realizar las siguientes operaciones:
 Agregar ciudades
 Eliminar ciudades
 Indicar la cantidad de habitantes en un país en particular
 El porcentaje de habitantes en una ciudad de acuerdo al total registrado"""

diccionario = {
    "mendoza": {"pais": "Argentina", "Habitantes": 3000},
    "madrid": {"pais": "España", "Habitantes" : 2000}

}

option = 1
while option != 5:
    print("1- Agregar ciudades")
    print("2- Eliminar ciudades")
    print("3- Cantidad de habitantes")
    print("4- Porcentaje Habitantes")
    print("5- Salir del programa")
    
    option = int(input("Ingresa una opcion: "))
    match option:
        case 1:
            print("Agregando ciudades")
            ciudad = input("Ingresa el nombre de la ciudad: ").lower()
            pais =  input("Ingresa el nombre del pais: ").lower()
            habitantes = int(input("Ingresa el numero de habitantes: "))

            diccionario[ciudad] = {"Pais" : pais,  "Habitantes" : habitantes}

            print(diccionario)


        case 2:
            print("Eliminar Ciudades")
            valor = input("Ingresa el nombre de la ciudad a borrar: ").lower()
            

            del(diccionario[valor])

            print(diccionario)



        case 3:
            print("Cantidad DE HABITANTES")
            pais = input("Ingresa el nombre de la ciudad que deseas ver su numero de habitantes: ").lower()
            if pais in diccionario:
                 print(f"La ciudad {pais} tiene {diccionario[pais]['Habitantes']} habitantes ")
            else:
                print("Esa ciudad no esta registrada")

           


        case 4:
            print("Porcentaje de habitantes en una ciudad")

            ciudad = input("Ingresa el nombre de la ciudad: ").lower()

            if ciudad in diccionario:
                total_habitantes = sum(datos["Habitantes"] for datos in diccionario.values())
                habitantes_ciudad = diccionario[ciudad]["Habitantes"]
                porcentaje = (habitantes_ciudad / total_habitantes) * 100

                print(f"La ciudad {ciudad} representa el {porcentaje:.2f}% del total de habitantes ({habitantes_ciudad} de {total_habitantes}).")
            else:
                print("Esa ciudad no está registrada.")

        case 5:
            print("SALIR DEL PROGRAMA")                

    