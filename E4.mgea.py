#MATEO ESTRADA

print("\u001b[36mP R O G R A M A # 4: carga de servidores")

s=int(input("¿Cuantos s desea simular? : "))

p= int(input("¿Cuantos p para el servidor? : "))

#BUCLE
for i in range(1, s +1):
    print(f"\nServidor #{i}:")

#BUCLE ANIDADO
for j in range(1, p+1):
    print(f"cargando proceso {j}...")
