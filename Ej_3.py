'''
3. Cafetería: total de una compra sencilla 
En una cafetería venden: 
 café = 4000 
 té = 3500 
 jugo = 5000 
Pide al usuario qué bebida quiere y cuántas unidades desea comprar. 
Luego muestra el total a pagar. 
Practica: condicionales, variables, multiplicación. 
'''
Cafe = 4000
Te = 3500
Jugo = 5000

print('\n----MENU----')
print('1. Cafe  $4000')
print('2. Te  $3500')
print('3. Jugo  $5000')
print('------------')

def bebida():
    try:
        quantity = int(input("Ingrese la bebida a escoger: "))
        if quantity <= 0 or quantity > 3:
            print("Opcion incorrecta, intente nuevamente.")  
            return bebida()
        else:
            return quantity
    except ValueError:
        print("Opcion incorrecta, intente nuevamente.")
        return bebida()
    
def Quantity():
    try:
        quantity = int(input("Cuantas quieres?: "))
        if quantity <=0:
            print("Opcion incorrecta, intente nuevamente.")  
            return Quantity()
        else:
            return quantity
    except ValueError:
        print("Opcion incorrecta, intente nuevamente.")
        return Quantity()
    
Bebida = bebida()
quantity = Quantity()
 
if Bebida == 1:
    print('Total:',quantity*Cafe)
elif Bebida == 2:
    print('Total:',quantity*Te)
else:
    print('Total:',quantity*Jugo)