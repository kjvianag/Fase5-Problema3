"""
UNAD - Fundamentos de Programación - Fase 5
Problema 3: Control de inventario y reabastecimiento

Enunciado:
    Se dispone de una matriz que contiene información de inventario, con el
    siguiente formato:
        [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    Se requiere desarrollar una herramienta que determine qué artículos
    necesitan ser reabastecidos.

Requisitos de desarrollo:
    - Matriz: crear una matriz con al menos 5 artículos (variable ``inventario``).
    - Módulos: función que determine la cantidad exacta a pedir por artículo
      (``calcular_reabastecimiento``).
    - Lógica de negocio:
        * Si stock actual < stock mínimo requerido → cantidad a pedir =
          stock mínimo requerido − stock actual.
        * Si stock actual >= stock mínimo → cantidad a pedir = 0.
    - Salida: lista con el nombre de cada artículo y la cantidad exacta a solicitar
      (``mostrar_reporte``).
"""

# Cada fila: [código, nombre, stock actual, stock mínimo requerido]
inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Cable HDMI", 12, 12],
    ["A005", "Disco SSD", 4, 10],
]


def calcular_reabastecimiento(stock_actual, stock_minimo):
    """
    Módulo requerido: cantidad exacta a pedir para un artículo.

    Lógica de negocio del problema:
        stock_actual < stock_minimo  →  stock_minimo - stock_actual
        stock_actual >= stock_minimo →  0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def mostrar_reporte(matriz):
    """
    Salida del problema: por cada fila de la matriz de inventario, muestra
    el nombre del artículo y la cantidad exacta que debe solicitarse.
    """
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