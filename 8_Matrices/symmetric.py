matriz = [
    [1, 2, 3, 4],
    [2, 1, 0, 5],
    [3, 0, 1, 6],
    [4, 5, 6, 7]
]

is_symmetric = True

# Metodo While
'''
i = 0
while i < len(matriz):
    j = 0

    while j < len(matriz[i]):
        if matriz[i][j] != matriz[j][i]:
            is_symmetric = False
            break
        j += 1

    i += 1
'''

# Metodo For
for i in range(len(matriz)):
    for j in range(i):
        if matriz[i][j] != matriz[j][i]:
            is_symmetric = False
            break

    if not is_symmetric:
        break

    
if is_symmetric:
    print('La matriz es simetrica')
else:
    print('La matriz no es simetrica')