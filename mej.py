lista = [
    
    {
        'nombre':'Andres',
        'notas': [3,4,5]
    },
    {
        'nombre': 'kevin',
        'notas': [3.4,4.1,3.8]
    },
    {
        'nombre': 'francisco',
        'notas': [4.3,3.1,3.0]
    }

]

lista_1 = []

for i in lista[1].get('notas'):
    lista_1.append(i)

print((lista_1[0]+lista_1[1]+lista_1[2])/len(lista_1))