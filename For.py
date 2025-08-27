for i in range(2):
    print("Ola aluno")

lista = ["flamengo", "Vasco", "Goiás"] #atribui a variavel lista para os valores dentro do colchete "vetor"
for nome in lista: #atribui a variavel nome paraca cada valor dentro do vetor "lista"
    print("Corinthians é maior que ", nome)

for letra in "AULA":
    print(letra)

#utilizando o enumerate
moedas = ["Dolar ($)", "Real (R$)", "Euro (£)"]
for a, dinheiro in enumerate(moedas): #atribui a variavel "a" para enumerar os itens do vetor "moedas" e joga esses itens dentro da var dinheiro
    print(a+1, "-", dinheiro) #o a+1 é para começar a conta do 1, ao invés do 0.

for t in range(10):
    if t % 2!=0:
        continue
    print(t)