from movimentacao import Movimentacao
from controle import ControleFinanceiro
import pytest

def test_calcular_total():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('salario', 100.0, 'entrada'))
    controle.adicionar(Movimentacao('mercado', 30.0, 'saída'))

    entradas, saidas = controle.calcular_total()

    assert entradas == 100.0
    assert saidas == 30.0

def test_saldo():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('salario',100.0, 'entrada'))
    controle.adicionar(Movimentacao('mercado',30.0, 'saída'))
    
    total = controle.saldo()

    assert total == 70.0

def test_saldo_vazio():
    c = ControleFinanceiro()
    resultado = c.saldo()
    assert resultado == 0

def test_excluir_posicao_zero_recusada():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('Dinheiro',100.0,'entrada'))
    with pytest.raises(IndexError):
        controle.excluir(0)
    assert len(controle.movimentacoes) == 1

