"""
Problema 2 - Menú de restaurante con promoción
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Estudiante: Jaider Alexander Fajardo Vasquez
Documento: 1000728786
Grupo: 213022B_2204

Enunciado
---------
Un restaurante gestiona su menú mediante una matriz con el formato
[Nombre del producto, Categoría, Precio base]. Se debe implementar una
funcionalidad que aplique un 15 % de descuento a los productos que
pertenezcan a una categoría objetivo previamente definida y que tengan
un precio base mayor a un umbral establecido. Si no se cumplen las dos
condiciones, se mantiene el precio base.

Enfoque de la solución
----------------------
La matriz se declara como una lista de listas (arreglo bidimensional).
El cálculo y la impresión están separados: calcular_precio_final()
retorna el valor y mostrar_informe() se encarga de la salida, de modo
que la lógica se pueda probar sin ejecutar todo el programa.
"""

# ---------------------------------------------------------------------
# Constantes del negocio (parámetros de la promoción)
# ---------------------------------------------------------------------
CATEGORIA_OBJETIVO = "Postres"
UMBRAL_PRECIO = 20000.0
PORCENTAJE_DESCUENTO = 0.15
COLUMNAS_PRODUCTO = 3

ANCHO_TOTAL = 72

# ---------------------------------------------------------------------
# Datos iniciales: matriz de productos [nombre, categoría, precio base]
# ---------------------------------------------------------------------
MENU = [
    ["Ceviche de camarón", "Entradas", 28000],
    ["Lomo al trapo", "Platos fuertes", 52000],
    ["Pasta carbonara", "Platos fuertes", 38000],
    ["Ensalada césar", "Entradas", 22000],
    ["Torta de tres leches", "Postres", 32000],
    ["Cheesecake de maracuyá", "Postres", 24000],
    ["Volcán de chocolate", "Postres", 18000],
    ["Limonada de coco", "Bebidas", 12000],
]


def validar_menu(menu):
    """Verifica la estructura y los datos de la matriz del menú.

    Args:
        menu (list): matriz con filas [nombre, categoría, precio base].

    Raises:
        ValueError: si la matriz está vacía, si una fila no tiene las tres
            columnas, si el nombre o la categoría están vacíos, o si el
            precio no es un número mayor o igual a cero.

    Returns:
        None
    """
    if not isinstance(menu, (list, tuple)) or len(menu) == 0:
        raise ValueError("El menú debe ser una matriz con al menos un producto.")

    for numero, producto in enumerate(menu, start=1):
        if not isinstance(producto, (list, tuple)):
            raise ValueError(f"El producto {numero} debe ser una fila de la matriz.")
        if len(producto) != COLUMNAS_PRODUCTO:
            raise ValueError(
                f"El producto {numero} debe tener {COLUMNAS_PRODUCTO} columnas: "
                "nombre, categoría y precio base."
            )

        nombre, categoria, precio = producto

        if not isinstance(nombre, str) or nombre.strip() == "":
            raise ValueError(f"El producto {numero} no tiene un nombre válido.")
        if not isinstance(categoria, str) or categoria.strip() == "":
            raise ValueError(f"El producto '{nombre}' no tiene una categoría válida.")
        if isinstance(precio, bool) or not isinstance(precio, (int, float)):
            raise ValueError(f"El precio de '{nombre}' debe ser un número.")
        if precio < 0:
            raise ValueError(f"El precio de '{nombre}' no puede ser negativo.")


def aplica_promocion(categoria, precio_base,
                     categoria_objetivo=CATEGORIA_OBJETIVO,
                     umbral_precio=UMBRAL_PRECIO):
    """Indica si un producto cumple las dos condiciones de la promoción.

    Args:
        categoria (str): categoría del producto.
        precio_base (float): precio sin descuento.
        categoria_objetivo (str): categoría que recibe la promoción.
        umbral_precio (float): precio mínimo, exclusivo, para la promoción.

    Returns:
        bool: True si pertenece a la categoría objetivo y su precio base
            es estrictamente mayor al umbral; False en caso contrario.
    """
    misma_categoria = categoria.strip().lower() == categoria_objetivo.strip().lower()
    supera_umbral = precio_base > umbral_precio
    return misma_categoria and supera_umbral


def calcular_descuento(producto, categoria_objetivo=CATEGORIA_OBJETIVO,
                       umbral_precio=UMBRAL_PRECIO,
                       porcentaje=PORCENTAJE_DESCUENTO):
    """Calcula el monto del descuento de un producto.

    Args:
        producto (list): fila [nombre, categoría, precio base].
        categoria_objetivo (str): categoría que recibe la promoción.
        umbral_precio (float): precio mínimo, exclusivo, para la promoción.
        porcentaje (float): porcentaje de descuento expresado como fracción.

    Returns:
        float: descuento en pesos; 0 si el producto no aplica.
    """
    nombre, categoria, precio_base = producto
    if not aplica_promocion(categoria, precio_base, categoria_objetivo, umbral_precio):
        return 0.0
    return round(precio_base * porcentaje, 2)


def calcular_precio_final(producto, categoria_objetivo=CATEGORIA_OBJETIVO,
                          umbral_precio=UMBRAL_PRECIO,
                          porcentaje=PORCENTAJE_DESCUENTO):
    """Calcula el precio final de un producto después de la promoción.

    Args:
        producto (list): fila [nombre, categoría, precio base].
        categoria_objetivo (str): categoría que recibe la promoción.
        umbral_precio (float): precio mínimo, exclusivo, para la promoción.
        porcentaje (float): porcentaje de descuento expresado como fracción.

    Returns:
        float: precio final en pesos. Si no aplica la promoción, retorna
            el precio base sin cambios.
    """
    precio_base = producto[2]
    descuento = calcular_descuento(
        producto, categoria_objetivo, umbral_precio, porcentaje)
    return round(precio_base - descuento, 2)


def construir_informe(menu, categoria_objetivo=CATEGORIA_OBJETIVO,
                      umbral_precio=UMBRAL_PRECIO,
                      porcentaje=PORCENTAJE_DESCUENTO):
    """Construye el informe del menú con el precio final de cada producto.

    Args:
        menu (list): matriz de productos.
        categoria_objetivo (str): categoría que recibe la promoción.
        umbral_precio (float): precio mínimo, exclusivo, para la promoción.
        porcentaje (float): porcentaje de descuento expresado como fracción.

    Returns:
        list: una lista de diccionarios con nombre, categoría, precio base,
            descuento, precio final y si aplicó la promoción.
    """
    validar_menu(menu)
    informe = []
    for nombre, categoria, precio_base in menu:
        producto = [nombre, categoria, precio_base]
        descuento = calcular_descuento(
            producto, categoria_objetivo, umbral_precio, porcentaje)
        informe.append({
            "nombre": nombre,
            "categoria": categoria,
            "precio_base": float(precio_base),
            "descuento": descuento,
            "precio_final": calcular_precio_final(
                producto, categoria_objetivo, umbral_precio, porcentaje),
            "aplica": aplica_promocion(
                categoria, precio_base, categoria_objetivo, umbral_precio),
        })
    return informe


def mostrar_informe(informe, categoria_objetivo=CATEGORIA_OBJETIVO,
                    umbral_precio=UMBRAL_PRECIO):
    """Imprime el informe del menú en formato de tabla.

    Args:
        informe (list): resultado de construir_informe().
        categoria_objetivo (str): categoría que recibe la promoción.
        umbral_precio (float): precio mínimo, exclusivo, para la promoción.

    Returns:
        None
    """
    print("=" * ANCHO_TOTAL)
    print(" MENÚ DEL RESTAURANTE - PROMOCIÓN DEL 15 %")
    print(f" Categoría objetivo: {categoria_objetivo} | "
          f"Umbral: ${umbral_precio:,.2f}")
    print("=" * ANCHO_TOTAL)
    print(f"{'Producto':<23}{'Categoría':<16}{'Precio base':>13}{'Precio final':>15}")
    print("-" * ANCHO_TOTAL)

    for fila in informe:
        marca = " *" if fila["aplica"] else ""
        print(f"{fila['nombre']:<23}{fila['categoria']:<16}"
              f"${fila['precio_base']:>12,.2f}  ${fila['precio_final']:>13,.2f}{marca}")

    print("-" * ANCHO_TOTAL)
    con_descuento = sum(1 for fila in informe if fila["aplica"])
    ahorro = sum(fila["descuento"] for fila in informe)
    print(f"Productos con descuento: {con_descuento} de {len(informe)}")
    print(f"Ahorro total para el cliente: ${ahorro:,.2f}")
    print("Los productos marcados con * reciben la promoción.")
    print("=" * ANCHO_TOTAL)


def main():
    """Punto de entrada del programa: valida el menú y muestra el informe."""
    try:
        informe = construir_informe(MENU)
    except ValueError as error:
        print(f"Error en los datos del menú: {error}")
        return 1

    mostrar_informe(informe)
    return 0


if __name__ == "__main__":
    main()
