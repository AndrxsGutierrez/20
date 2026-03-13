'''
10. Academia de baile: asistencia
Pide la cantidad de clases asistidas por un estudiante en un mes.
Reglas:
 menos de 5 → asistencia baja
 entre 5 y 8 → asistencia media
 9 o más → asistencia alta
Practica: clasificación por rangos.
'''
def Asisten():
    try:
        age = int(input('Ingrese las horas asistidas: '))
        if age <= 0:
            print('Opcion incorrecta, intente nuevamente')
            return Asisten()
        else:
            return age
    except ValueError:
        print ('Opcion incorrecta, intente nuevamente')
        return Asisten()
    
hours_asis = Asisten()

if hours_asis < 5:
    print('Asistencia baja')
elif hours_asis == 5 <= 8:
    print('Asistencia media')
else:
    print('Asistencia alta')
    
