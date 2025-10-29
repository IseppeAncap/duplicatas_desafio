# Exercício - EncontRe o primeiRo duplicado 
# considerando a segunda ocoRência duplicação
# Retorne a duplicação considerada!.

# Requisitos:
#     Exemplo:
#     [1, 2, 3, -3-, 2, 1] -> 1, 2, 3 são duplicadas RetoRne 3
#     [1, 2, 3, 4, 5, 6] Retorne -1 não têm duplicadas.
#     [1, 4, 9, 8, -9-, 4, 8] ( Retorne 9)
# Se não têm duplicada retorne -1
 
# passos 
# criar clouser que executara a flitragem de duplicadas
# iterar sobre as matriz numeros of numeros 2D 
# iterar sobre cada matriz 


matriz = [
    [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    [9, 1, 8, 9, 9, 7, 2, 1, 6, 8],
    [1, 3, 2, 2, 8, 6, 5, 9, 6, 7],
    [3, 8, 2, 8, 6, 7, 7, 3, 1, 9],
    [4, 8, 8, 8, 5, 1, 10, 3, 1, 7],
    [1, 3, 7, 2, 2, 1, 5, 1, 9, 9],
    [10, 2, 2, 1, 3, 5, 10, 5, 10, 1],
    [1, 6, 1, 5, 1, 1, 1, 4, 7, 3],
    [1, 3, 7, 1, 10, 5, 9, 2, 5, 7],
    [4, 7, 6, 5, 2, 9, 2, 1, 2, 1],
    [5, 3, 1, 8, 5, 7, 1, 8, 8, 7],
    [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
]

def filtragem_duplicado(numeros):
    # totaliza quantos números diferentes , foram econtrados domo duplicadas
    tot_duplicadas = 0
    # registrar a duplicadas encontradas
    duplicadas_econtradas = []

    # Percorre todos os valores até o penúltimo
    for numero_atual in range(len(numeros)-1):
        # Ignora se a duplicada já foi econtrada anteriormente
        if numeros[numero_atual] in duplicadas_econtradas:
            continue
    
       
        # Compara o numero_atual com proximos a direita dele
        for proximo_numero in numeros[numero_atual+1::]:
            if numeros[numero_atual] == proximo_numero:
                # registra o numero duplicato, e incrementa ao total
                duplicadas_econtradas.append( proximo_numero )
                tot_duplicadas += 1
            # retornar registro com 3 duplicadas
            if tot_duplicadas == 3:
                return duplicadas_econtradas
    
    # se não houver registros suficientes
    return -1
    

for arr in matriz:
    print(
        filtragem_duplicado(arr)
        )