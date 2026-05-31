# Ejercicio 3: Inversión de Arreglo
# Almacena 6 números en un arreglo y luego imprime el arreglo en orden inverso

def invertir_arreglo():
    arreglo = []
    n = 6

    print("=== Inversión de Arreglo ===\n")

    # Entrada: Leer 6 números
    for i in range(1, n + 1):
        while True:
            try:
                num = float(input(f"Ingrese el número {i}: "))
                arreglo.append(num)
                break
            except ValueError:
                print("Por favor ingrese un número válido.")

    # Proceso: Invertir el arreglo manualmente (sin usar reversed() o [::-1])
    arreglo_invertido = []
    for i in range(n - 1, -1, -1):
        arreglo_invertido.append(arreglo[i])

    # Salida: Mostrar arreglo original e invertido
    print(f"\nArreglo original:  {arreglo}")
    print(f"Arreglo invertido: {arreglo_invertido}")

invertir_arreglo()