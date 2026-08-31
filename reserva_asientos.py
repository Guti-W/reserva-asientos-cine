# Matriz de 3 filas por 4 columnas con valor de 0, es decir todos los asientos libres
asientos = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]
]

# 2. Pedir al usuario la fila y la columna del asiento que desea reservar
print("--- RESERVA DE ASIENTOS DE CINE ---")
print("Índices válidos: Filas (0 a 2) | Columnas (0 a 3)")

fila = int(input("Ingrese el número de fila: "))
columna = int(input("Ingrese el número de columna: "))

# Validar que los índices estén dentro del rango de la matriz
if 0 <= fila < 3 and 0 <= columna < 4:
    # 3. Marcar ese asiento como reservado asignándole el valor 1
    asientos[fila][columna] = 1
    print(f"\n¡Asiento en la fila {fila}, columna {columna} reservado con éxito!\n")
else:
    print("\nPosición inválida. Asegúrese de ingresar índices dentro del rango.\n")

# 4. Mostrar la matriz completa en formato de tabla utilizando bucles anidados
print("Estado actual de la sala (0 = libre, 1 = reservado):")
for f in range(len(asientos)):
    for c in range(len(asientos[f])):
        print(asientos[f][c], end="  ")
    print()  # Salto de línea al terminar cada fila