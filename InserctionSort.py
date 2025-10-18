def insertion_sort(lista):
  for i in range(1, len(lista)):
    chave = lista[i]
    j = i - 1
    while j >= 0 and chave < lista[j]:
      lista[j + 1] = lista[j]
      j = j - 1
    lista[j + 1] = chave  # Inserção da chave na posição correta
  return lista

valores = [15, 9, 4, 5, 10]
print("Lista ordenada", insertion_sort(valores))
