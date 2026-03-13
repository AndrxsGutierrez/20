'''
7. Peluquería: turno del día 
Pide la hora de llegada de un cliente en formato entero de 0 a 23. 
Mostrar: 
 mañana si está entre 6 y 11 
 tarde si está entre 12 y 17 
 noche si está entre 18 y 22 
 fuera de horario en cualquier otro caso 
Practica: rangos con condicionales. 
'''
from datetime import datetime

hora_usuario = input("Ingresa la hora (HH:MM): ")
hora = datetime.strptime(hora_usuario, "%H:%M")

if hora.hour == 6 <= 11:
    print ('El cliente entro en la mañana')
elif hora.hour == 12 <= 17:
    print ('El cliente entro en la tarde')
elif hora.hour == 18 <= 22:
    print ('El cliente entro en la noche')
else:
    print ('Imposible, a esa hora el local estaba cerrado')