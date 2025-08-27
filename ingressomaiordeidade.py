idade = int(input("Digite sua idade: "))
ingresso = input("Voce possui ingresso? s/n ")
if idade >= 18 and ingresso =="s":
    print("Acesso permitido")
else:
    print("Acesso negado")
