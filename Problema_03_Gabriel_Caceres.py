
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# FUNDAMENTOS DE PROGRAMACION
# FASE 5 - EVALUACION FINAL POA
# PROBLEMA 3 - CONTROL DE INVENTARIO
# Estudiante: Luis Gabriel Caceres Caceres
# Grupo: 213022_406


# Matriz con los datos iniciales de los cinco articulos.
# Formato: [Codigo, Nombre, Stock actual, Stock minimo]

INVENTARIO = [
    [1001, "Router MikroTik", 4, 10],
    [1002, "Antena LiteBeam", 12, 8],
    [1003, "Cable UTP", 6, 15],
    [1004, "Conector RJ45", 20, 20],
    [1005, "Switch de red", 3, 7]
]


def calcular_pedido(stock_actual, stock_minimo):
    """Calcula la cantidad necesaria para reabastecer un articulo."""

    # Si las existencias son inferiores al minimo, calcular diferencia.
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        # Si existen suficientes unidades, no realizar pedido.
        cantidad = 0

    return cantidad


def generar_informe(inventario):
    """Recorre la matriz y muestra las cantidades a solicitar."""

    print("\n" + "=" * 83)
    print("SISTEMA DE CONTROL DE INVENTARIO".center(83))
    print("FASE 5 - EVALUACION FINAL POA".center(83))
    print("=" * 83)

    # Encabezados de la tabla.
    print(
        f"{'CODIGO':<9} {'ARTICULO':<22} "
        f"{'STOCK ACTUAL':>13} {'STOCK MINIMO':>13} {'PEDIR':>10}"
    )
    print("-" * 83)

    total_articulos = 0
    articulos_reponer = 0
    total_unidades = 0

    # Recorrer los articulos registrados en la matriz.
    for articulo in inventario:

        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Llamar a la funcion para calcular el pedido.
        cantidad_pedir = calcular_pedido(
            stock_actual, stock_minimo
        )

        # Mostrar los resultados de cada articulo.
        print(
            f"{codigo:<9} {nombre:<22} "
            f"{stock_actual:>13} {stock_minimo:>13} "
            f"{cantidad_pedir:>10}"
        )

        total_articulos += 1
        total_unidades += cantidad_pedir

        if cantidad_pedir > 0:
            articulos_reponer += 1

    # Mostrar el resumen final del inventario.
    print("-" * 83)
    print("RESUMEN GENERAL")
    print(f"Total de articulos revisados: {total_articulos}")
    print(f"Articulos que requieren reposicion: {articulos_reponer}")
    print(f"Total de unidades por solicitar: {total_unidades}")
    print("=" * 83)


# Iniciar la ejecucion del programa.
if __name__ == "__main__":
    generar_informe(INVENTARIO)
