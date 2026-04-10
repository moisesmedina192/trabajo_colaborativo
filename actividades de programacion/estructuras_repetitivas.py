# =========================================
# ESTRUCTURAS REPETITIVAS - EJERCICIOS
# =========================================

print("Ejercicio 1: Números impares del 1 al 9")
for i in range(1, 10, 2):
    print(i)

print("\nEjercicio 2: Rectángulo de asteriscos")
resultado = ""

for i in range(3):
    for j in range(2):
        resultado += "*"

print(resultado)

print("\nEjercicio 3: Divisibles por 3 del 1 al 10")
for i in range(1, 11):
    if i % 3 == 0:
        print(i)

print("\nEjercicio 4: Multiplicación del 1 al 5")
multiplicacion = 1

for numero in range(1, 6):
    multiplicacion *= numero

print("Resultado:", multiplicacion)

print("\nEjercicio 5")
result = 1

for num in range(1, 6):
    result *= num
    if result > 10:
        break

print(result)

print("\nEjercicio 6")
x = 0

for i in range(1, 6):
    x += i
    if x > 10:
        break

print(x)

print("\nEjercicio 7")
numero = 5
iteracion = 0
suma = 0

for i in range(numero):
    iteracion += 1
    suma += i

print(f"Iteracion {iteracion}, suma {suma}")

print("\nEjercicio 8")
a = 0
b = 0

for item in range(1,6):
    a += item

c = a

print(c)

print("\nEjercicio 9")
contador = 0

for i in range(5):
    for j in range(3):
        if (i + j) % 2 == 0:
            contador += 1

print(contador)

print("\nEjercicio 10")
for i in range(0, 10, 2):
    if i % 3 == 0:
        print(i)
