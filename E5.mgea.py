#Mateo Estrada
print("\u001b[35mP R O G R A M A # 5: Puestos x depa")
d=int(input("¿Cuantos d hay?"))
nd=[]
#BUCLE
for i in range(d):
    n=input(f"N del depa #{i+1} :")
    #APPEND
    nd.append(n)

p=int(input(f"¿Cuantos p tiene {n}?"))

print(f"puestos en {n}")

