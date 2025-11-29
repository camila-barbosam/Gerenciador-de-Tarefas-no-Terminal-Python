def menu():
    print("""
    ***Menu do gerenciador de tarefas***
          1 - Adicionar Tarefa
          2 - Concluir Tarefa
          3 - Visualizar todas as tarefas pendentes
          0 - Finalizar o programa
""")
def addTarefa(listaTarefa, tarefa):
    listaTarefa.append(tarefa)
    
def concTarefa(listaTarefa,tarefa):
    listaTarefa.remove(tarefa)

def exibirTarefas(listaTarefa):
    print(listaTarefa)

listaTarefa = []
while True:
    menu()
    escolha = int(input('Escolha uma das opções acima: '))
    if escolha == 1: 
        tarefa = input('Adicione uma tarefa: ')
        addTarefa(listaTarefa,tarefa)
    elif escolha == 2:
        tarefa = input('Deseja concluir qual tarefa: ')
        concTarefa(listaTarefa,tarefa)
    elif escolha == 3:
        exibirTarefas(listaTarefa)
    else:
        print('Finalizado!') 
        break
