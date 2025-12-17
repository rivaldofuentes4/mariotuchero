n=int(input("cuantos numeros desea ingresar mamawuevo:"))
 
for i in range(1, n+1):
    numero=float(input (f"ingrese el numero {i}:"))
    cuadrado= numero**2
    cubo=numero**3
    print(f"el cuadrado de {numero}es {cuadrado} y el cubo es {cubo}")