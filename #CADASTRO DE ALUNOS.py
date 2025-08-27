#CADASTRO DE ALUNOS
aluno1 = {
    "Nome":"Ana", "Idade":"19", "Curso":"engenharia"
}

aluno2 = {
    "Nome":"Bruno", "Idade":"22", "Curso":"medicina"
}

aluno3 = {
    "Nome":"Carla", "Idade":"20", "Curso":"direito"
}

alunos = [aluno1,aluno2,aluno3]

ordenar = sorted(alunos, key=lambda a:a ["Idade"])

for cadastro in ordenar:
    for chave, value in cadastro.items():
        print(f"{chave} : {value}")
    print("-"*20)