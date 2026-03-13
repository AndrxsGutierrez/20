'''
9. Spa: servicio disponible
En un spa hay estos servicios:
 masaje
 facial
 manicure
Pide al usuario qué servicio desea y muestra un mensaje confirmando
si existe o no.
Practica: condicionales con texto.
'''
print('\n----MENU----')
print('1. Masaje')
print('2. Facial')
print('3. Manicure')
print('------------')
   
option = input("Ingrese el servicio a escoger: ").lower()

if option == 'masaje' or option == '1':
    print('El servicio si existe')
elif option == 'facial' or option == '2':
    print('El servicio si existe')
elif option == 'manicure' or option == '3':
    print('El servicio si existe')
else:
    print('El servicio no existe o es incorrecto')