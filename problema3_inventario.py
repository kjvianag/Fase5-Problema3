# UNAD - Fundamentos de Programacion - Fase 5
# Problema 3: Control de inventario y reabastecimiento

# Matriz: [Codigo, Nombre, Stock actual, Stock minimo requerido]
inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Cable HDMI", 12, 12],
    ["A005", "Disco SSD", 4, 10],
]

def calcular_reabastecimiento(stock_actual, stock_minimo):
    """Calcula la cantidad exacta que debe solicitarse."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0

def mostrar_reporte(matriz):
    """Recorre el inventario y muestra el reporte."""
    print("\nREPORTE DE REABASTECIMIENTO")
    print("-" * 55)
    print(f"{'Articulo':<20}{'Stock actual':>15}{'Cantidad a pedir':>20}")
    print("-" * 55)

    for articulo in matriz:
        codigo, nombre, actual, minimo = articulo
        cantidad = calcular_reabastecimiento(actual, minimo)
        print(f"{nombre:<20}{actual:>15}{cantidad:>20}")

    print("-" * 55)

if __name__ == "__main__":
    mostrar_reporte(inventario)
