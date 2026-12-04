def mostrarMenu ():
    print('''\n========== MENÙ PRINCIPAL ==========")
    1. Registrar socio
    2. Buscar socio
    3. Eliminar socio
    4. Actualizar socios VIP
    5. Mostrar socios
    6. Salir
    =====================================''')

def leerOpcion():
    opcion = 0
    valida = False
    while not valida:
        try:
            opcion = int(input("Ingrese una opcion: "))
            if opcion < 1 or opcion > 6:
                print("¡Opcion invalida! Ingrese un numero entre 1 y 6.")
            else:
                valida = True
        except:
            print("Opcion invalida, debe ingresar un numero entre 1 y 6.")
    return opcion

def validarcodigo(codigo):
    if len(codigo) < 6:
        return False
    tieneNumero = False
    for caracter in codigo:
        if caracter == " ":
            return False
        if caracter.isdigit():
            tieneNumero = True
    return tieneNumero


def validarnombre(nombre):
    return nombre.strip() != ""

def validarplan(plan):
    return plan.upper() == "A" or plan.upper() == "B" or plan.upper() == "C"

def validarmeses(meses):
    return meses >= 1 and meses <= 12

def calculartotal(plan, meses):
    match plan:
        case "A":
            valorMensual = 40000
        case "B":
            valorMensual = 32000
        case _:
            valorMensual = 25000

    subtotal = valorMensual * meses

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

    descuento = subtotal * porcentaje // 100

    if plan == "A":
        matricula = 0
    else:
        matricula = 10000

    return subtotal - descuento + matricula

def buscarsocio(lista, codigo):
    for posicion in range(len(lista)):
        if lista[posicion]["codigo"].lower() == codigo.lower():
            return posicion
    return -1

def registrarsocio(lista):
    codigovalido = False
    while not codigovalido:
        codigo = input("Ingrese el codigo del socio: ")
        if validarcodigo(codigo):
            codigovalido = True
        else:
            print("¡Código inválido! Debe tener al menos 6 caracteres, sin espacios y al menos un número.")
    if buscarsocio(lista, codigo) != -1 :
        print("El codigo" + codigo + "ya se encuentra registrado.")
        return

    nombreValido = False
    while not nombreValido:
        nombre = input("Ingrese nombre del socio: ")
        if validarnombre(nombre):
            nombreValido = True
        else:
            print("¡Nombre inválido! No puede estar vacío.")

    planValido = False
    while not planValido:
        plan = input("Ingrese plan (A, B o C): ")
        if validarplan(plan):
            planValido = True
        else:
            print("¡Plan inválido! Ingrese A, B o C.")
    plan = plan.upper()

    mesesvalido = False
    while not mesesvalido:
        try:
            meses = int(input("Ingrese meses a contratar (1 a 12): "))
            if validarmeses(meses):
                mesesvalido = True
            else:
                print("¡Error! Ingrese un número entero entre 1 y 12.") 
        except ValueError:
           print("¡Error! Ingrese un número entero entre 1 y 12.")

    total = calculartotal(plan, meses)
    socio = {
        "codigo": codigo,
        "nombre": nombre,
        "plan": plan,
        "meses": meses,
        "total": total,
        "vip": False
    }
    lista.append(socio)
    print("Socio registrado con éxito. Total a pagar: $" + str(total))

def actualizarVIP(lista):
    for socio in lista:
        if socio["total"] >= 150000:
            socio["vip"] = True
        else:
            socio["vip"] = False

def mostrarsocios(lista):
    actualizarVIP(lista)
    if len(lista) == 0:
        print("No hay socios registrados.")
        return
    print("\n=== LISTA DE SOCIOS ===")
    for socio in lista:
        print("Código:", socio["codigo"])
        print("Nombre:", socio["nombre"])
        print("Plan:", socio["plan"])
        print("Meses:", socio["meses"])
        print("Total pagado: $" + str(socio["total"]))
        if socio["vip"]:
            print("Estado: VIP")
        else:
            print("Estado: REGULAR")
        print("*" * 40)


listaSocios = []
opcion = 0

print("¡Bienvenido al sistema de gestión de socios del Centro Deportivo Activa!")

while opcion != 6:
    mostrarMenu()
    opcion = leerOpcion()

    match opcion:
        case 1:
            registrarsocio(listaSocios)
        case 2:
            codigoBuscado = input("Ingrese código a buscar: ")
            posicion = buscarsocio(listaSocios, codigoBuscado)
            if posicion != -1:
                socio = listaSocios[posicion]
                print("Socio encontrado en la posición " + str(posicion) + ":")
                print("Código: " + socio["codigo"] + " | Nombre: " + socio["nombre"] +
                      " | Plan: " + socio["plan"] + " | Meses: " + str(socio["meses"]) +
                      " | Total: $" + str(socio["total"]))
            else:
                print("El socio con código '" + codigoBuscado + "' no se encuentra registrado.")
        case 3:
            codigoEliminar = input("Ingrese código del socio a eliminar: ")
            posicion = buscarsocio(listaSocios, codigoEliminar)
            if posicion != -1:
                listaSocios.pop(posicion)
                print("Socio eliminado correctamente.")
            else:
                print("El socio con código '" + codigoEliminar + "' no se encuentra registrado.")
        case 4:
            actualizarVIP(listaSocios)
            print("Estado VIP actualizado.")
        case 5:
            mostrarsocios(listaSocios)
        case 6:
            print("¡Gracias por preferir el Centro Deportivo Activa. Vuelva pronto!")
