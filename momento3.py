import csv

asistente = []
Cupo_completo = 20

while True:

    print("\n--- EVENT QUINCE AÑOS ---")
    print("1. Registrar asistente")
    print("2. Ver lista de asistentes")
    print("3. Corregir nombre")
    print("4. Retirar asistente")
    print("5. Ver estadísticas")
    print("6. Generar Reporte")
    print("7. Salir")

    try:
        opcion = int(input("Seleccione una opción: "))
    except ValueError:
        print("Debe ingresar un número.")
        continue

    if opcion == 1:

        if len(asistente) >= Cupo_completo:
            print("No hay cupos disponibles")

        else:
            nombre = input("Ingrese el nombre del asistente: ")

            if nombre in asistente:
                print("Ese asistente ya está registrado")

            else:
                asistente.append(nombre)
                print("Asistente registrado correctamente.")

    elif opcion == 2:

        if len(asistente) == 0:
            print("No hay asistentes registrados")

        else:
            print("\nLista de asistentes:")

            for persona in asistente:
                print("-", persona)

    elif opcion == 3:

        nombre_viejo = input("Ingrese el nombre incorrecto: ")

        if nombre_viejo in asistente:

            nombre_nuevo = input("Ingrese el nuevo nombre: ")

            posicion = asistente.index(nombre_viejo)
            asistente[posicion] = nombre_nuevo

            print("Nombre corregido correctamente.")

        else:
            print("El asistente no existe.")

    elif opcion == 4:

        nombre = input("Ingrese el nombre del asistente a retirar: ")

        if nombre in asistente:
            asistente.remove(nombre)
            print("Asistente retirado correctamente.")

        else:
            print("El asistente no está en la lista.")

    elif opcion == 5:

        registrados = len(asistente)
        disponibles = Cupo_completo - registrados

        print("\n===== ESTADÍSTICAS =====")
        print("Personas registradas:", registrados)
        print("Cupos disponibles:", disponibles)
    
    elif opcion == 6:

        if len(asistente) == 0:
            print("No hay asistentes registrados para generar el reporte.")

        else:
            with open("Reporte_Asistentes.csv", "w", newline="", encoding="utf-8") as archivo:
                escritor = csv.writer(archivo)

                escritor.writerow(["N°", "Nombre del asistente"])

                contador = 1
                for persona in asistente:
                    escritor.writerow([contador, persona])
                    contador += 1

            print("Reporte generado correctamente.")
            print("Se creó el archivo 'Reporte_Asistentes.csv'.")

    elif opcion == 7:

        print("Saliendo del sistema...")
        break

    else:
        print("Opción inválida.")