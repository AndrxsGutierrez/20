'''
2. Gimnasio: acceso por edad
Un gimnasio ofrece clases según la edad:
 menor de 13 → no puede ingresar
 de 13 a 17 → clase juvenil
 de 18 a 59 → clase general
 60 o más → clase senior
Pide la edad de una persona y muestra a qué grupo pertenece.
Practica: if, elif, else.
'''
def opcion():
    try:
        age = int(input('Ingrese su edad: '))
        if age <= 0:
            print('Opcion incorrecta, intente nuevamente')
            return opcion()
        else:
            return age
    except ValueError:
        print ('Opcion incorrecta, intente nuevamente')
        return opcion()

age = opcion()

if age < 13:
    print ('No tienes la edad suficiente para ingresar al GYM')
elif age == 13 or age <= 17:
    print ('Eres clase juvenil')
elif age == 18 or age <= 59:
    print ('Eres clase general')
elif age >= 60:
    print ('Eres clase senior')