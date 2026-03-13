'''
11. Heladería: factura de varios clientes
Una heladería quiere registrar varios clientes hasta que el usuario
decida salir.
Productos:
 cono = 3000
 vaso = 4000
 banana split = 9000
Por cada cliente:
 pedir producto
 pedir cantidad
 calcular total
Al final mostrar:
 total vendido
 cuántos clientes se atendieron
 cuál producto se pidió más veces
Practica: ciclos, acumuladores, contadores.
'''
def Opcion():
    try:
        opcion = int(input('Quieres seguir registrando clientes? SI(1) NO(2): '))
        if opcion <= 0 or opcion > 2:
            print('Opcion incorrecta, intente nuevamente')
            return Opcion()
        else:
            return opcion
    except ValueError:
        print ('Opcion incorrecta, intente nuevamente')
        return Opcion()

def Sabor():
    try:
        sabor = int(input('Que sabor deseas: '))
        if sabor <= 0 or sabor > 3:
            print('Opcion incorrecta, intente nuevamente')
            return Opcion()
        else:
            return sabor
    except ValueError:
        print ('Opcion incorrecta, intente nuevamente')
        return Opcion()

def Quantity():
    try:
        opcion = int(input('Ingrese la cantidad: '))
        if opcion <= 0:
            print('Opcion incorrecta, intente nuevamente')
            return Opcion()
        else:
            return opcion
    except ValueError:
        print ('Opcion incorrecta, intente nuevamente')
        return Opcion()
    
vendido = {}

cono = 3000
vaso = 4000
banana_split = 9000

while True:
    opcion = Opcion()

    if opcion == 1:
        while True:
            print('Heladeria SANTANDER')
            name = input('Ingrese el nombre del cliente: ')
            print('\n---Menu de sabores---')
            print('1. Cono $3000')
            print('2. Vaso $4000')
            print('3. Banana split $9000')
            print('-----------------------')

            opcion_sabor = Sabor()

            if opcion_sabor == 1:
                cantidad = Quantity()
                total = cantidad * cono
                




    else:
        break
    
