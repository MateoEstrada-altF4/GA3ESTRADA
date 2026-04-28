#MATEO ESTRADA
print("PROGRAMA 2: Registro de tareas")
can=int(input("¿cuantas T deseas ingresar? : "))
ts= []

#Iniciamos un bucle
for i in range (can):
    t = input(f"Ingrese la tarea #{i+1} :")
    ts.append(t)
    #MOSTRAMOS
    print("TAREAS REGISTRADAS: ")

for i in range(len(ts)):
    print(f"Tarea{i+1} : {ts[i]}")



    