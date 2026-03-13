'''
6. Parqueadero: cobro por horas 
Pide cuántas horas estuvo un carro en un parqueadero. 
Reglas: 
 primera hora = 5000 
 cada hora adicional = 3000 
Muestra el total a pagar. 
Practica: condicionales y operaciones. 
'''
def Edad():
    try:
        quantity = int(input("Cuantas horas estuvo el carro parqueado?: "))
        if quantity <= 0:
            print("Opcion incorrecta, intente nuevamente.")  
            return Edad()
        else:
            return quantity
    except ValueError:
        print("Opcion incorrecta, intente nuevamente.")
        return Edad()

quantity = Edad()

hora = 5000 
adicional = 3000 

if quantity == 1:
    print ('Su auto estuvo parqueado',quantity,'hora, el valor a pagar es de',hora)
else:
    total =((quantity - 1) * adicional) + hora
    print ('Su auto estuvo parqueado',quantity,'hora, el valor a pagar es de',total)