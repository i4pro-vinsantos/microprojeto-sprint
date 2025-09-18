from tarefas import carregar_tarefas, listar_tarefas, adicionar_tarefa, remover_tarefa

def menu():
    tarefas = carregar_tarefas()
    while True:
        cor1 = '\033[91m'
        cor2 = '\033[92m'
        cor3 = '\033[93m'
        cor4 = '\033[94m'
        reset = '\033[0m'
        print(f"\n{cor1}1. Listar tarefas{reset}")
        print(f"{cor2}2. Adicionar tarefa{reset}")
        print(f"{cor3}3. Remover tarefa{reset}")
        print(f"{cor4}4. Sair{reset}")
        opcao = input("Escolha uma opção: ")
        if opcao == "1":
            listar_tarefas(tarefas)
        elif opcao == "2":
            adicionar_tarefa(tarefas)
        elif opcao == "3":
            remover_tarefa(tarefas)
        elif opcao == "4":
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()
