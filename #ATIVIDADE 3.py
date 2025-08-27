#ATIVIDADE 3

#Objetio: criar um sistema que gerencie liveos cadastrados
#O programa deve permitir cadastrar livros, listat, buscar, exibir categoria únicas e contar livros por categoria

#ALUNOS: THIAGO REGO NEVES E CAROLINE AMARAL

biblioteca = []
while True:
    print("----MENU----")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Buscar livro")
    print("4 - Mostrar categorias únicas")
    print("5 - Contar livros por categoria")
    print("6 ----SAIR----")
    opcao = input("Escolha: ")
    if opcao == "1":
        titulo = input("Título: ")
        autor = input("Autor: ")
        ano = int(input("Ano: "))
        categoria = input("Categoria: ")
        biblioteca.append({"titulo": titulo, "autor": autor, "ano": ano, "categoria": categoria})
        # break
    elif opcao == "2":
        if not biblioteca:
            print("Nenhum livro cadastrado")
        for i in biblioteca:
            print(f"{i['titulo']} - {i['autor']} - {i['ano']} - {i['categoria']}")
    elif opcao == "3":
        busca = input("Titulo do livro: ").lower()
        encontrados = [i for i in biblioteca if busca in i["titulo"].lower()]
        if encontrados:
            for livro in encontrados:
                print(f"Encontrado: {livro["titulo"]} - {livro["autor"]}")
        else:
            print("Nenhum livro encontrado")
    elif opcao == "4":
        categorias = {i["categoria"] for i in biblioteca}
        print("Categorias:", categorias if categorias else "Nenhuma categoria cadastrada")
    elif opcao == "5":
        contagem = {}
        for i in biblioteca:
            contagem[i["categoria"]] = contagem.get(i["categoria"], 0) + 1
        print("Quantidade por categoria: ", contagem
              if contagem else "Nenhum livro cadastrado")
    elif opcao == "6":
        break
    else:
        print("OPÇÃO INVÁLIDA")
