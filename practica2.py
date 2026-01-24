
print("Menu")
print("1. Suma")
print("2. Resta")
print("3. Multiplicacion")
print("4. Divicion")


opcion = input("Elige una opción: ")
res= 0
op =""

if opcion =="1":
    print("Eligiste Suma")
    num1 = int(input("Ingresa el primer numero: "))
    num2 = int(input("Ingresa el segundo numero: "))
    res = num1 + num2

elif opcion =="2":
    print("Eligiste Resta")
    num1 = int(input("Ingresa el primer numero: "))
    num2 = int(input("Ingresa el segundo numero: "))
    res = num1 - num2


elif opcion ==("3"):
    print("Eligiste Multiplicacion")
    num1 = int(input("Ingresa el primer numero: "))
    num2 = int(input("Ingresa el segundo numero: "))
    res = (num1)*(num2)


elif opcion =="4":
    print("Eligiste Divicion")
    num1 = int(input("Ingresa el primer numero: "))
    num2 = int(input("Ingresa el segundo numero: "))
    res = num1 / num2

else:
    print("Opcion invalida")

print(op)
print("El resultado es:", res)
