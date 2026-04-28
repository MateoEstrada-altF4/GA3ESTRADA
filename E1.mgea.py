# MATEO ESTRADA
print("\n -- PROGRAMA 1: Registro de Asistencia")
total_e = int(input("\u001b[32mIngrese el numero de empleados a registrar: "))

# Inicializamos el contador
c = 0

# Lista para almacenar los nombres
asistentes = []

# Inicia el bucle while
while c < total_e:
    n = input(f"\u001b[33mIngrese el nombre # {c + 1}: ")

    # Estas líneas AHORA están dentro del bucle (identadas)
    asistentes.append(n)
    print(f"\u001b[36m{n} ha sido registrado.")

    # Incrementamos el contador para que el bucle eventualmente termine
    c += 1

# Mostramos los empleados registrados
print("\u001b[35mListado completo:")
for persona in asistentes:
    print("- " + persona)


