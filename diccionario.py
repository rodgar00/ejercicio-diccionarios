nombre_general = input("Ingrese el nombre del diccionario general: ")

diccionario_general = {nombre_general: []}

cantidad_elementos = int(input(f"¿Cuántos elementos quieres que tenga {nombre_general}? >> "))

for numero_elemento in range(cantidad_elementos):
    print(f"\nElemento {numero_elemento + 1}")
    subdiccionario = {}

    cantidad_claves = int(input("¿Cuántas claves tendrá? >> "))

    for numero_clave in range(cantidad_claves):
        clave = input(f"Ingresa el nombre de la clave {numero_clave + 1}: ")
        tipo_valor = input("Ingresa el tipo de valor (str, int, float, list): ")

        try:
            if tipo_valor == "list":
                print("Introduce los elementos separados por coma:")
                valor = input(">> ").split(",")

            elif tipo_valor == "int":
                valor = int(input("Ingresa el valor: "))

            elif tipo_valor == "float":
                valor = float(input("Ingresa el valor: "))

            elif tipo_valor == "str":
                valor = input("Ingresa el valor: ")

            else:
                raise ValueError("Tipo de valor no válido")

            subdiccionario[clave] = valor

        except ValueError as e:
            print(f"Error: {e}")

    diccionario_general[nombre_general].append(subdiccionario)

print(f"\nDiccionario general {nombre_general}:")

contador_elemento = 1
for elemento in diccionario_general[nombre_general]:
    print(f"\nElemento {contador_elemento}:")
    contador_elemento += 1

    for clave in elemento:
        valor = elemento[clave]
        print(f"  {clave}: {valor}")
