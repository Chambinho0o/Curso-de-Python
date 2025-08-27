#ANÁLISE DE NOTAS
notas = [9.1, 5.5, 7.0, 4, 5.5, 8.2]
indice = len(notas) #qtde de valores na lista (6)
soma = sum(notas)
media = (soma/indice) #calcular media das notas
maior = max(notas) #retorna a maior nota
menor = min(notas) #retorna a menor nota

print(f"Média das notas: {media:.2f}")
print(f"Maior das notas: {maior:.2f}")
print(f"Menor das notas: {menor:.2f}")