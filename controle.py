class ControleFinanceiro():
    def __init__(self):
        self.movimentacoes = list()

    def adicionar(self, movimentacao):
        self.movimentacoes.append(movimentacao)
