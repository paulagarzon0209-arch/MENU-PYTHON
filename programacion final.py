# Matriz del menú: [Nombre, Categoría, Precio Base]
print("Los productos de comida rápida con precio superior a los 20.000 obtienen un 15% de descuento.\n")
menu = [
    ["Hamburguesa", "Comida rápida", 18000],
    ["Pizza", "Comida rápida", 25000],
    ["perro caliente", "Comida rápida", 22000],
    ["Ensalada César", "Saludable", 15000],
    ["Jugo Natural", "Bebida", 8000],
    ["Pasta Alfredo", "Italiana", 30000],
    ["Helado", "Postre", 12000]
]

# Función para calcular el precio final
def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    
    # Aplicar descuento si cumple condiciones
    if categoria == categoria_objetivo and precio_base > umbral:
        descuento = precio_base * 0.15
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base

    return precio_final


# Datos de la promoción
categoria_objetivo = "Comida rápida"
umbral = 20000

# Mostrar resultados
print("MENÚ CON PROMOCIÓN\n")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(
        categoria,
        precio_base,
        categoria_objetivo,
        umbral
    )

    print("Producto:", nombre)
    print("Categoría:", categoria)
    print("Precio Base: $", precio_base)
    print("Precio Final: $", precio_final)
    print("-----------------------------")
