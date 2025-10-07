tarefas = []  


def adicionar_tarefa(nome, descricao, prioridade, categoria):
    """Adiciona uma nova tarefa à lista."""
    tarefa = {
        "nome": nome,
        "descricao": descricao,
        "prioridade": prioridade,
        "categoria": categoria,
        "concluida": False
    }
    tarefas.append(tarefa)
    print(f"\n Tarefa '{nome}' adicionada com sucesso!\n")


def listar_tarefas(mostrar_concluidas=True):
    """Lista todas as tarefas."""
    if not tarefas:
        print("\n Nenhuma tarefa cadastrada.\n")
        return

    for i, t in enumerate(tarefas, start=1):
        if not mostrar_concluidas and t["concluida"]:
            continue
        status = "✔️" if t["concluida"] else "❌"
        print(f"{i}. [{status}] {t['nome']} - {t['prioridade']} ({t['categoria']})")
        print(f"   Descrição: {t['descricao']}\n")


def marcar_como_concluida(indice):
    """Marca uma tarefa como concluída."""
    try:
        tarefas[indice - 1]["concluida"] = True
        print(f"\n✅ Tarefa '{tarefas[indice - 1]['nome']}' marcada como concluída!\n")
    except IndexError:
        print("\n⚠️ Índice inválido.\n")


def exibir_por_prioridade(prioridade):
    """Exibe tarefas filtradas por prioridade."""
    filtradas = [t for t in tarefas if t["prioridade"].lower() == prioridade.lower()]
    if not filtradas:
        print(f"\n⚠️ Nenhuma tarefa com prioridade '{prioridade}'.\n")
        return

    print(f"\n🔺 Tarefas com prioridade '{prioridade}':\n")
    for t in filtradas:
        status = "✔️" if t["concluida"] else "❌"
        print(f"- [{status}] {t['nome']} ({t['categoria']})")


def exibir_por_categoria(categoria):
    """Exibe tarefas filtradas por categoria."""
    filtradas = [t for t in tarefas if t["categoria"].lower() == categoria.lower()]
    if not filtradas:
        print(f"\n⚠️ Nenhuma tarefa na categoria '{categoria}'.\n")
        return

    print(f"\n📂 Tarefas na categoria '{categoria}':\n")
    for t in filtradas:
        status = "✔️" if t["concluida"] else "❌"
        print(f"- [{status}] {t['nome']} ({t['prioridade']})")


def mostrar_categorias_existentes():
    """Mostra todas as categorias únicas (usa conjunto)."""
    categorias = {t["categoria"] for t in tarefas}
    if categorias:
        print("\n📂 Categorias existentes:", ", ".join(categorias))
    else:
        print("\n⚠️ Nenhuma categoria registrada.\n")


def menu():
    """Exibe o menu de comandos."""
    while True:
        print("""
========= GERENCIADOR DE TAREFAS =========
1. Adicionar nova tarefa
2. Listar todas as tarefas
3. Marcar tarefa como concluída
4. Exibir tarefas por prioridade
5. Exibir tarefas por categoria
6. Mostrar categorias existentes
7. Sair
=========================================
""")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome da tarefa: ")
            descricao = input("Descrição: ")
            prioridade = input("Prioridade (alta/média/baixa): ")
            categoria = input("Categoria: ")
            adicionar_tarefa(nome, descricao, prioridade, categoria)

        elif opcao == "2":
            listar_tarefas()

        elif opcao == "3":
            listar_tarefas()
            try:
                indice = int(input("Digite o número da tarefa para concluir: "))
                marcar_como_concluida(indice)
            except ValueError:
                print("\n Entrada inválida.\n")

        elif opcao == "4":
            prioridade = input("Digite a prioridade desejada: ")
            exibir_por_prioridade(prioridade)

        elif opcao == "5":
            categoria = input("Digite a categoria desejada: ")
            exibir_por_categoria(categoria)

        elif opcao == "6":
            mostrar_categorias_existentes()

        elif opcao == "7":
            print("\n👋 Saindo do sistema. Até logo!\n")
            break

        else:
            print("\n⚠️ Opção inválida, tente novamente.\n")


if __name__ == "__main__":
    menu()
