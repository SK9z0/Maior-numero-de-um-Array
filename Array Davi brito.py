numero = [10, 55, 40, 77, 88]   
maior = numero[0]

for n in numero:
    if n > maior:
        maior = n

print(f'O maior número da lista é: {maior}')