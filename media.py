nota1 = float(input("Digite sua N1: "))
nota2 = float(input("Digite sua N2: "))
media = (nota1 + nota2)/2
print(media)
if media >= 6:
    print ("Voce esta aprovado")
elif media >=5 and media <= 5.9:
    print("Voce está de recuperação")
else:
    print("Voce esta reprovado")
    