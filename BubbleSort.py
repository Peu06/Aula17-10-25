def bubble_sort(lista):
    n = len(lista)
    for i in range(n-1):
        for j in range(n-1-i):
            if lista[j]>lista[j+1]:
                lista[j], lista[j+1]=lista[j+1], lista[j] #Troca
    
    return lista

valores = [5, 3, 8, 4, 2]

print("Lista ordenada: ", bubble_sort(valores))