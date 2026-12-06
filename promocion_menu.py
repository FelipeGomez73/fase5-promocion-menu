# ============================================================
# Fase 5 - Evaluación Final POA
# Problema 2: Promoción del 15 % en el menú de un restaurante
# Curso: Fundamentos de Programación (213022) - UNAD
# Programa: Ingeniería de Sistemas
# Estudiante: Juan Felipe Gómez López
# ============================================================

# ---------- DATOS INICIALES ----------
# Matriz del menú: [Nombre del producto, Categoría, Precio base]
MENU = [
    ["Hamburguesa Doble",       "Platos Fuertes",  28000],  # Cumple categoría y umbral -> descuento
    ["Perro Caliente Especial", "Platos Fuertes",  16000],  # Categoría objetivo, pero precio bajo -> sin descuento
    ["Limonada de Coco",        "Bebidas",         12000],
    ["Jugo Natural Grande",     "Bebidas",         22000],  # Precio alto, pero otra categoría -> sin descuento
    ["Torta de Chocolate",      "Postres",         24000],  # Precio alto, pero otra categoría -> sin descuento
    ["Helado Sencillo",         "Postres",          9000],
    ["Papas Criollas",          "Acompañamientos", 19000],
]

# ---------- PARÁMETROS DE LA PROMOCIÓN ----------
CATEGORIA_OBJETIVO = "Platos Fuertes"   # Categoría que recibe la promoción
UMBRAL_PRECIO = 20000                   # El precio base debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 0.15             # 15 %


# ---------- MÓDULO 1: cálculo del precio final ----------
def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral_precio, descuento):
    """
    Calcula el precio final de un producto.
    Aplica el descuento solo si el producto pertenece a la categoría objetivo
    Y su precio base es mayor al umbral. En otro caso, mantiene el precio base.
    Retorna: (precio_final, aplica_promocion)
    """
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = round(precio_base * (1 - descuento))
        aplica_promocion = True
    else:
        precio_final = precio_base
        aplica_promocion = False

    return precio_final, aplica_promocion


# ---------- MÓDULO 2: informe por pantalla ----------
def mostrar_informe(menu, categoria_objetivo, umbral_precio, descuento):
    """Recorre la matriz del menú y muestra nombre, precio base y precio final."""
    porcentaje = int(descuento * 100)
    productos_con_promo = 0
    ahorro_total = 0

    print("=" * 75)
    print("                 MENÚ DEL RESTAURANTE - INFORME DE PROMOCIÓN")
    print("=" * 75)
    print(f"Promoción: {porcentaje}% de descuento en '{categoria_objetivo}' "
          f"con precio base mayor a ${umbral_precio:,.0f}")
    print("-" * 75)
    print(f"{'Producto':<26}{'Precio base':>14}{'Precio final':>16}   Promoción")
    print("-" * 75)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final, aplica_promocion = calcular_precio_final(
            precio_base, categoria, categoria_objetivo, umbral_precio, descuento
        )

        if aplica_promocion:
            estado = f"Sí (-{porcentaje}%)"
            productos_con_promo += 1
            ahorro_total += precio_base - precio_final
        else:
            estado = "No"

        print(f"{nombre:<26}{'$' + format(precio_base, ',.0f'):>14}"
              f"{'$' + format(precio_final, ',.0f'):>16}   {estado}")

    print("-" * 75)
    print(f"Productos con promoción: {productos_con_promo} de {len(menu)}")
    print(f"Ahorro total para el cliente: ${ahorro_total:,.0f}")
    print("=" * 75)


# ---------- PROGRAMA PRINCIPAL ----------
if __name__ == "__main__":
    mostrar_informe(MENU, CATEGORIA_OBJETIVO, UMBRAL_PRECIO, PORCENTAJE_DESCUENTO)