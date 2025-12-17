N=int(input("ingrese un numero rosquilla:"))

suma=0

for i in range(N):
    num=float(input(f"ingrese el numero{i+1}:"))
suma +=num
promedio= suma / N
print(f"el promedio es:{promedio}")