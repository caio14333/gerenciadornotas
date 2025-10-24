from funcoes import calcular_media, verificar_situacao

alunos = []

while True:
    print("\n1 - Cadastrar aluno e notas")
    print("2 - Exibir relatório")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome do aluno: ")
        notas = []
        for i in range(3):
            nota = float(input(f"Digite a nota {i+1}: "))
            notas.append(nota)
        alunos.append({"nome": nome, "notas": notas})

    elif opcao == "2":
        if not alunos:
            print("Nenhum aluno cadastrado.")
        else:
            for aluno in alunos:
                media = calcular_media(aluno["notas"])
                situacao = verificar_situacao(media)
                print("\nAluno:", aluno["nome"])
                print("Notas:", aluno["notas"])
                print("Média:", media)
                print("Situação:", situacao)

    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opção inválida.")
