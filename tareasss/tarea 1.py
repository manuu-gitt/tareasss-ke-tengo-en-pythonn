# Sistema de Descuentos para Tienda

def calcular_descuento(monto_compra):
    """
    Calcula el descuento según el monto de compra
    """
    if monto_compra < 100:
        descuento_porcentaje = 0
    elif monto_compra < 200:
        descuento_porcentaje = 10
    elif monto_compra < 300:
        descuento_porcentaje = 20
    else:  # monto_compra >= 300
        descuento_porcentaje = 40
    
    return descuento_porcentaje


def procesar_compra(monto_compra):
    """
    Procesa la compra y muestra el desglose del descuento
    """
    # Obtener el porcentaje de descuento
    descuento_porcentaje = calcular_descuento(monto_compra)
    
    # Calcular el monto del descuento
    monto_descuento = monto_compra * (descuento_porcentaje / 100)
    
    # Calcular el precio final
    precio_final = monto_compra - monto_descuento
    
    # Mostrar resultados
    print("=" * 50)
    print("DESGLOSE DE COMPRA")
    print("=" * 50)
    print(f"Monto de compra original: ${monto_compra:.2f}")
    print(f"Descuento aplicado: {descuento_porcentaje}%")
    print(f"Monto de descuento: ${monto_descuento:.2f}")
    print(f"Precio final: ${precio_final:.2f}")
    print("=" * 50)
    
    return precio_final


# Programa principal
if __name__ == "__main__":
    print("*** SISTEMA DE DESCUENTOS DE LA TIENDA ***\n")
    
    try:
        # Solicitar el monto de compra
        monto = float(input("Ingrese el monto de la compra: $"))
        
        if monto < 0:
            print("Error: El monto no puede ser negativo")
        else:
            # Procesar la compra
            procesar_compra(monto)
    
    except ValueError:
        print("Error: Debe ingresar un número válido")
