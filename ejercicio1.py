def validarcodigo(codigo):
    if len(codigo) < 6:
        return False
    tieneNumero= False
    for caracter in codigo:
        if caracter in codigo:
            if caracter == " ":
                return False
            if caracter.isdigit():
                tieneNumero = True
    return tieneNumero

def calculartotal(plan, meses):
    match plan:
        case "A":
            valormensual = 40000
        case "B":
            valormensual = 32000
        case _:
            valormensual = 25000

    subtotal = valormensual * meses

    if meses >= 6:
        if plan == "C":
            porcentaje = 12 
        else:
            porcentaje = 20
    elif meses >= 3:
        if plan == "C":
            porcentaje = 5
        else:
            porcentaje = 10
    else:
        porcentaje = 0

    descuento= subtotal * porcentaje // 100

    if plan == "A":
        matricula = 0
    else:
        matricula = 10000
    return subtotal - descuento + matricula

cantidadcotizaciones = 0
valida = False
while not valida:
    try:
        cantidadcotizaciones = int(input("Ingrese su cantidad de cotizaciones: "))
        if cantidadcotizaciones >0:
            valida = True
        else:
            print("¡Error! Ingrese un número entero positivo.")
    except ValueError:
        print("¡Error! Ingrese un número entero positivo.")

contadorVIP = 0
contadorREGULAR = 0
montoTotal = 0

for numeroCotizacion in range(1, cantidadcotizaciones + 1):
    print("--- Cotizacion" + str(numeroCotizacion)+ "---")

    codigovalido= False
    while not codigovalido:
        codigo = input("Ingrese el codigo del socio: ")
        if validarcodigo(codigo):
            codigovalido = True
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")


    planvalido = False
    while not planvalido:
        plan = input("Ingrese plan (A, B O C): ").upper()
        if plan == "A" or plan == "B" or plan =="C":
            planvalido= True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")

    mesesValido = False
    while not mesesValido:
        try:
            meses = int(input("Ingrese meses a contratar (1 a 12): "))
            if meses >= 1 and meses <= 12:
                mesesValido = True
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.")
        except ValueError:
            print("¡Error! Ingrese un número entero entre 1 y 12.")

    totalPagar = calculartotal(plan, meses)
    montoTotal += totalPagar

    if totalPagar >= 150000:
        contadorVip += 1
        print("Total a pagar: $" + str(totalPagar) + " - Socio VIP")
    else:
        contadorRegular += 1
        print("Total a pagar: $" + str(totalPagar) + " - Socio Regular")

print("=== RESUMEN DE COTIZACIONES ===")
print("Socios VIP:", contadorVip)
print("Socios regulares:", contadorRegular)
print("Monto total cotizado: $" + str(montoTotal))
