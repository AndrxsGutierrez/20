'''
5. Tienda de mascotas: alimento por tipo de animal 
Pide el tipo de mascota: 
 perro 
 gato 
 conejo 
Luego muestra una recomendación de alimento según el animal. 
Practica: comparaciones con texto. 
'''

print('\n----Tipo de mascota----')
print('1. Perro')
print('2. Gato')
print('3. Conejo')
print('--------------------')

def mascota():
    try:
        quantity = int(input("Ingrese su tipo de mascota para la recomendacion de su comida: "))
        if quantity <= 0 or quantity > 3:
            print("Opcion incorrecta, intente nuevamente.")  
            return mascota()
        else:
            return quantity
    except ValueError:
        print("Opcion incorrecta, intente nuevamente.")
        return mascota()

opcion = mascota()

if opcion == 1:
    print('Lo mas recomendable para su perro es darle concetrado para perros dependiendo de su edad, ademas de acompañar con carne para su fortalecimiento neuronal')
elif opcion == 2:
    print('Lo mas recomendable para su gato es darle concetrado para gatos dependiendo de su edad, tambien darle carnes o pollo.')
else:
    print('Lo mas recomendable para su conejo es darles lechuga, zanahoria y verduras en general')