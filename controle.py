class ControleFinanceiro():
    def __init__(self):
        self.movimentacoes = list()

    def calcular_totais(self):
        entradas = 0
        saidas = 0
        for n in self.movimentacoes:
            if n.tipo == 'entrada':
                entradas += n.valor
            elif n.tipo == 'saída':
                saidas += n.valor
        return entradas, saidas
    
    def adicionar(self, movimentacao):
        self.movimentacoes.append(movimentacao)

