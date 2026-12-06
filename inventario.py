
# PROBLEMA 3: SISTEMA DE CONTROL DE INVENTARIO

# Matriz con información de los artículos
inventario = [
    [101, "Arroz", 10, 30],
    [102, "Azucar", 25, 40],
    [103, "Aceite", 50, 20],
    [104, "Leche", 8, 25],
    [105, "Cafe", 15, 35]
]

# Funcion para calcular la cantidad que se debe pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Mostrar resultados
print("========================================")
print("       SISTEMA DE CONTROL DE INVENTARIO")
print("========================================")

print("\nLISTA DE ARTICULOS Y CANTIDADES A PEDIR")
print("----------------------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(f"\nCodigo: {codigo}")
    print(f"Articulo: {nombre}")
    print(f"Stock actual: {stock_actual}")
    print(f"Stock minimo: {stock_minimo}")
    print(f"Cantidad exacta a pedir: {cantidad_pedir}")

    if cantidad_pedir > 0:
        print("Estado: NECESITA REABASTECIMIENTO")
    else:
        print("Estado: STOCK SUFICIENTE")

print("\n========================================")
print("       FIN DEL REPORTE DE INVENTARIO")
print("========================================")
