'''
1. Heladería: sabor más pedido
Una heladería quiere registrar 5 pedidos.
Por cada cliente, el programa debe pedir el sabor elegido:
 vainilla
 chocolate
 fresa
Al final debe mostrar cuántas veces se pidió cada sabor.
Practica: ciclos, condicionales, contadores.
'''

sabores = []
def opcion():
    try:
        sabor = int(input('Ingrese la opcion del sabor deseado: '))
        if sabor <= 0 or sabor > 4:
            print('Opcion incorrecta, intente nuevamente')
            return opcion()
        else:
            return sabor
    except ValueError:
        print ('Opcion incorrecta, intente nuevamente')
        return opcion()

for i in range (5):
    print ('\n----Heladeria RIWI----')
    print ('\nSabores de helado')
    print ('1. Vainilla')
    print ('2. Chocolate')
    print ('3. Fresa')
    print ('4. Salir')

    opcion_elegida = opcion()

    if opcion_elegida == 1:
        sabores.append('Vainilla')
    elif opcion_elegida == 2:
        sabores.append('Chocolate')
    elif opcion_elegida == 3:
        sabores.append('Fresa')
    else:
        break

print ("\nSe ha registrado",sabores.count("Vainilla"),"veces Helado sabor vainilla")
print ("Se ha registrado",sabores.count("Chocolate"),"veces Helado sabor chocolate ")
print ("Se ha registrado",sabores.count("Fresa"),"veces Helado sabo fresa")


print('\nPedido registrado, con exito')
