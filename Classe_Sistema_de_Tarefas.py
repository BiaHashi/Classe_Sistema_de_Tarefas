class Tarefa:
    def __init__(self,descricao):
        self.descricao = descricao
        self.concluida = False

    def concluir(self):
        self.concluida = True

class Listar_Tarefas:
    def __init__(self):
        self.tarefas = []

    def atribuir_tarefas(self, tarefa):
        self.tarefas.append(tarefa)

    def listar_tarefas(self):
        for tarefa in self.tarefas:
            status = '✔' if tarefa.concluida else '❌'
            print(f"{status} - {tarefa.descricao}")

tarefa1 = Tarefa('Arrumar arquivos')
tarefa1.concluir()
tarefa2 = Tarefa('Instalar browser')
tarefa3 = Tarefa('Arrumar o software')
tarefa3.concluir()
tarefa4 = Tarefa('Consertar hardware')
lista = Listar_Tarefas()
lista.atribuir_tarefas(tarefa1)
lista.atribuir_tarefas(tarefa2)
lista.atribuir_tarefas(tarefa3)
lista.atribuir_tarefas(tarefa4)
print(lista.listar_tarefas())