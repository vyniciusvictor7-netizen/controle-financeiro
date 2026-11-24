import dados_e_calculos
from movimentacao import Movimentacao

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

    def saldo(self):
        entradas, saidas = self.calcular_totais()
        saldo_total = entradas - saidas
        return saldo_total
    
    def adicionar(self, movimentacao):
        self.movimentacoes.append(movimentacao)

    def excluir(self, posicao):
        if posicao < 1 or posicao >len(self.movimentacoes):
            raise IndexError ('Essa movimentação não existe.')
        self.movimentacoes.pop(posicao-1)
            
    def filtrar_por_tipo(self, tipo):
        tipos_filtrados = list()
        for i, movimentacao in enumerate(self.movimentacoes, start= 1):
            if movimentacao.tipo == tipo:
                tipos_filtrados.append((i, movimentacao))
        return tipos_filtrados

    def buscar(self, descricao, tipo):
        resultado = list()
        for i, movimentacao in enumerate(self.movimentacoes, start=1):
            if movimentacao.descricao == descricao or movimentacao.tipo == tipo:
                resultado.append((i, movimentacao))
        return resultado 

    def editar(self, posicao, descricao, valor, tipo):
        if posicao < 1 or posicao >len(self.movimentacoes):
            raise IndexError ('Essa movimentação não existe.')
        movimentacao = self.movimentacoes[posicao - 1]
        if descricao is not None:
            movimentacao.descricao = descricao
        if valor is not None:
            movimentacao.valor = valor
        if tipo is not None:
            movimentacao.tipo = tipo

    def salvar(self):
        lista_completa = list()
        for item in self.movimentacoes:
            lista_completa.append(item.para_dicionario())
        dados_e_calculos.salvar_dados(lista_completa)

    def carregar(self):
        self.movimentacoes = list()
        for dados in dados_e_calculos.carregar_dados():
            objeto = Movimentacao.de_dicionario(dados)
            self.adicionar(objeto)
            
        
        