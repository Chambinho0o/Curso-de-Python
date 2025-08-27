#EXERCICIO 2
#CRIAR UMA AGENDA COM CONTATOS E NUMEROS
agenda = {
    "joao":"(62)6666-666",
    "maria":"(62)5555-555",
    "pedro":"(62)4444-444"
}

print("Agenda de contatos")
print("_-"*20)
for nome, telefone in agenda.items():
    print(f"Nome: {nome}")
    print(f"Telefone: {telefone}")