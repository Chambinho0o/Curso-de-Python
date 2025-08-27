#NUMERO SECRETO
import random
print("O computador irá escolher um número de 1 a 100, e você tem que adivinhar em 5 tentativas")
print(50*"-")
secreto = random.randint(1,100)
while True:
    for tentativa in range(1,6):
       palpite = int(input("Digite seu palpite: "))
       if palpite == secreto:
           print(f"Parabéns você acertou o número {secreto}")
           break
       elif palpite > secreto:
           print(f"{palpite} é maior que o número secreto...")
       elif palpite < secreto:
           print(f"{palpite} é menor que o número secreto...")
    else:
           print(f"Que pena, você gastou todas as suas tentativas, o número era {secreto}")
    break
