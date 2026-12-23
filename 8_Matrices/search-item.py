matrix = [
    [35, 90, 3, 1900],
    [14, 2020, 10, 5],
    [1990, 1245, 32767, 1999],
    [2025, 1237, 15, 2000]
]

search_item = 92
found = False

for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        if matrix[i][j] == search_item:
            found = True
            break

    if found:
        break

if found:
    print(f'Encontrado {search_item} en las coordenadas [{i}:{j}]')
else:
    print('No se encontro el item en la matriz')