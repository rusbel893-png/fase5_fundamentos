# 1. Solicitar al usuario el consumo mensual en kWh
consumo = float(input("Ingrese el consumo mensual (kWh): "))

# Tarifa base fija por kWh en COP
COSTO_POR_KWH = 320.5

# 2. Calcular el valor base antes de los ajustes
valor_base = consumo * COSTO_POR_KWH

# 3. Clasificar el consumo y calcular el descuento o recargo (Estructura de control)
if consumo < 150:
    categoria = "Bajo consumo"
    ajuste_texto = "Descuento del 5%"
    descuento = valor_base * 0.05
    total_pagar = valor_base - descuento
    
elif consumo <= 350:
    categoria = "Medio consumo"
    ajuste_texto = "Sin ajuste (0%)"
    total_pagar = valor_base
    
else:
    categoria = "Alto consumo"
    ajuste_texto = "Recargo del 12%"
    recargo = valor_base * 0.12
    total_pagar = valor_base + recargo

# 4. Mostrar la salida esperada exactamente como lo pide la guía
print("\n--- SALIDA ESPERADA ---")
print(f"Categoría del consumo: {categoria}")
print(f"Valor base: ${valor_base:,.2f}")
print(f"Porcentaje de descuento o recargo aplicado: {ajuste_texto}")
print(f"Valor final a pagar: ${total_pagar:,.2f}")
