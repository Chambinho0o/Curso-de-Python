print("Olá aluno")
nome = input("Informe o seu nome: ")
idade = int(input("Informe sua idade: "))
if idade >= 18 and idade <= 40:
    print("Voce é maior de idade \n")
elif idade >41 and idade<=60:
    print("Ja ta ficando velho hein \n")
elif idade >60:
    print("Você está bem velho, ja tem plano funerário? ")    
else:
    print("Voce é badeco ainda hahahaha")
if nome.upper().startswith("A"):
    print("Seu nome começa com a letra A")
else:
    print("Seu nome não começa com a letra A")