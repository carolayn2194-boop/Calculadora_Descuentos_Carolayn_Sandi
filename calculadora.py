def aplicar_descuento(precio, porcentaje_descuento):
    descuento = precio * (porcentaje_descuento / 100)
    precio_final = precio - descuento
    return precio_final

def calcular_descuento():
    precio_original = float(input("Ingrese el precio original del producto: ₡ "))
    porcentaje_descuento = float(input("Ingrese el porcentaje de descuento: "))
    precio_final = aplicar_descuento(precio_original, porcentaje_descuento)
    mostrar_resultado(precio_final)

def mostrar_resultado(precio):
    print(f"El monto a pagar después del descuento es: ₡ {precio}")

calcular_descuento()