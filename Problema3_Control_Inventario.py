# Fase 5 - Evaluacion Final POA
# Fundamentos de Programacion - UNAD
# Problema 3: Control de inventario
# Estudiante: Jhon Alejandro Posada Rico

# Matriz de inventario:
# [Codigo del articulo, Nombre del articulo, Stock actual, Stock minimo requerido]
inventario = [
    ["A001", "Teclado", 12, 20],
    ["A002", "Mouse", 25, 15],
    ["A003", "Monitor", 4, 10],
    ["A004", "Audifonos", 8, 8],
    ["A005", "Memoria USB", 3, 12]
]


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Determina cuantas unidades se deben solicitar de un articulo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reabastecimiento(matriz_inventario):
    """Muestra el nombre de cada articulo y la cantidad que debe solicitarse."""
    print("=" * 58)
    print("              INFORME DE REABASTECIMIENTO")
    print("=" * 58)
    print(f'{"Articulo":<20} {"Stock actual":>13} {"Cantidad a pedir":>18}')
    print("-" * 58)

    for articulo in matriz_inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<20} {stock_actual:>13} {cantidad_pedir:>18}")

    print("-" * 58)
    print("Proceso finalizado.")


if __name__ == "__main__":
    mostrar_reabastecimiento(inventario)
