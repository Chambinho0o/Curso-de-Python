nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
escola = input("Digite onde voce estuda: ")
materia = input("Digite a materia que vc estuda: ")
nota1 = float(input("Digite sua Nota 1: "))
nota2 = float(input("Digite sua Nota 2: "))
media = (nota1 + nota2)/2
if media >= 6:
    print("Parabéns!! Voce está aprovado")
elif media >=4.5 and media <=5.9:
    print("Voce está de recuperação")
else:
    print("Voce está reprovado HAHAHAHA")