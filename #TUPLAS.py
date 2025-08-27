#TUPLAS
cores = ("azul", "amarelo", "verde", "preto", "branco")
if "azul" in cores:
    print("Azul está na tupla!")
else:
    print("Azul nao está na lista")
#acessar lista por indices
print(f"O primeiro valor da lista é: {cores[0]}")

cores[0] = "preto"