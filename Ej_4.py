'''
4. Cine: entrada según edad 
El precio de la entrada cambia así: 
 niños menores de 12 → 8000 
 adultos de 12 a 59 → 12000 
 mayores de 60 → 9000 
Pide la edad del cliente y muestra cuánto debe pagar. 
Practica: condicionales.
'''

def Edad():
    try:
        quantity = int(input("Ingrese su edad: "))
        if quantity <= 0:
            print("No puedes tener una edad negativa, intente nuevamente.")  
            return Edad()
        else:
            return quantity
    except ValueError:
        print("Opcion incorrecta, intente nuevamente.")
        return Edad()
    
edad = Edad()

if edad < 12:
    print ('Eres un niño tu entrada vale $8000')
elif edad == 12 or  edad < 60:
    print ('Tu entrada vale $12000')
else:
    print ('Eres un adulo mayor tu entrada vale $9000')

    