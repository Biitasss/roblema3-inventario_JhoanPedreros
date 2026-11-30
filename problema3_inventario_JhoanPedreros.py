# Fase 5 - Evaluación Final POA - Fundamentos de Programación (213022)
# Problema 3: Reabastecimiento de inventario


def calcular_cantidad_pedir(stock_actual, stock_minimo):
  """Calcula la cantidad exacta a pedir para un artículo según su stock.

  Si stock_actual < stock_minimo, retorna (stock_minimo - stock_actual). De lo
  contrario, retorna 0.
  """
  if stock_actual < stock_minimo:
    return stock_minimo - stock_actual
  else:
    return 0


def generar_reporte_reabastecimiento(inventario):
  """Recorre la matriz de inventario e imprime el informe de pedidos."""
  print("=========================================================")
  print("       REPORTE DE REABASTECIMIENTO DE INVENTARIO         ")
  print("=========================================================")
  print(f"{'ARTÍCULO':<28} | {'CANTIDAD A SOLICITAR':>20}")
  print("-" * 57)

  for articulo in inventario:
    # Desempaquetado de cada fila de la matriz:
    # [Código, Nombre, Stock actual, Stock mínimo requerido]
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
    print(f"{nombre:<28} | {cantidad_pedir:>12} unidades")

  print("=========================================================")


# Matriz de datos: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
matriz_inventario = [
    ["ART-001", "Cuaderno Argollado 100H", 12, 30],
    ["ART-002", "Caja Esferos Negros x12", 25, 20],
    ["ART-003", "Resma Papel Carta 75g", 8, 25],
    ["ART-004", "Carpeta Plástica Oficio", 15, 15],
    ["ART-005", "Marcador Permanente Negro", 4, 18],
    ["ART-006", "Block Cuadriculado Carta", 10, 10],
]

# Ejecución principal
if __name__ == "__main__":
  generar_reporte_reabastecimiento(matriz_inventario)
  