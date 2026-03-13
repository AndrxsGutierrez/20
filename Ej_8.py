'''
8. Tienda deportiva: contar productos caros 
Pide el precio de 6 productos Al final indica cuántos cuestan más de 100000. 
Practica: ciclo, contador, condicional. 
deportivos.
'''


def namep():  
    nombre = input("\nIngrese el nombre del producto: ")
    if nombre == "" or nombre == " ":
        print("El nombre del producto no debe ser un espacio vacio")
        return namep()
    else:
        return nombre

def precio():
    try:
        quantity = int(input("precio del product o: "))
        if quantity <= 0:
            print("Opcion incorrecta, intente nuevamente.")  
            return precio()
        else:
            return quantity
    except ValueError:
        print("Opcion incorrecta, intente nuevamente.")
        return precio()
    
def continuar():
    try:
        quantity = int(input("Quieres continuar SI(1) NO(2): "))
        if quantity <= 0 > 2:
            print("Opcion incorrecta, intente nuevamente.")  
            return precio()
        else:
            return quantity
    except ValueError:
        print("Opcion incorrecta, intente nuevamente.")
        return precio()

productos = {}
precioc = []
preciosm = []
for i in range(6):
    Name_product = namep()
    price = precio()
    productos [Name_product] = price
    continu = continuar()

    if continu == 1:
        continue
    else:
        break

for i in productos.values(): 
    precioc.append(i)

for i in precioc: 
    if i > 100000:
        preciosm.append(i)

print('hay',len(preciosm),'productos mayores a 100.000')

