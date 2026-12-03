def sortuj_zgloszenia(lista:list):
    if len(lista) <= 1: #poprawienie warunku brzegowego
        return lista
#sortowanie babelkowe

    for y in range(len(lista)):
        for x in range(len(lista)-1):
            if lista[x].priorytet < lista[x+1].priorytet:
                temp = lista[x]
                lista[x] = lista[x+1]
                lista[x+1] = temp
    for y in range(len(lista)):
        for x in range(len(lista)-1):
            if int(lista[x].priorytet) == int(lista[x+1].priorytet): #poprawnienie literowki
                if lista[x].data_zgloszenia > lista[x+1].data_zgloszenia: #poprawienie warunku boolean
                    temp = lista[x]
                    lista[x] = lista[x+1]
                    lista[x+1] = temp