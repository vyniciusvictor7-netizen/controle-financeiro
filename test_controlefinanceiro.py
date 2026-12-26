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

def test_excluir_remove_a_do_meio():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('a', 100.0, 'entrada'))
    controle.adicionar(Movimentacao('b', 50.0, 'saída'))
    controle.adicionar(Movimentacao('c', 30.0, 'entrada'))
    controle.excluir(2)
    assert [m.descricao for m in controle.movimentacoes] == ['a','c']

def test_filtrar_por_tipo_entrada():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('a', 100.0, 'entrada'))
    controle.adicionar(Movimentacao('b', 50.0, 'saída'))
    controle.adicionar(Movimentacao('c', 30.0, 'saída'))
    resultado = controle.filtrar_por_tipo('entrada')
    assert [posicao for posicao, mov in resultado] == [1]

def test_filtrar_por_tipo_saida():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('a', 100.0, 'entrada'))
    controle.adicionar(Movimentacao('b', 50.0, 'saída'))
    controle.adicionar(Movimentacao('c', 30.0, 'saída'))
    resultado = controle.filtrar_por_tipo('saída')
    assert [posicao for posicao, mov in resultado] == [2, 3]

def test_filtrar_por_tipo_sem_resultado():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('a', 100.0, 'entrada'))
    controle.adicionar(Movimentacao('b', 50.0, 'entrada'))       
    controle.adicionar(Movimentacao('c', 30.0, 'entrada'))
    resultado_saidas = controle.filtrar_por_tipo('saída')
    assert resultado_saidas == []

def test_movimentacao_ida_e_volta():
    d = {'Descricao': 'mercado', 'Valor': 50.0, 'Tipo': 'saída', 'DataHora': '2026-11-01 09:11:43', 'ID': 'abc-123'}
    m_objeto = Movimentacao.de_dicionario(d)
    m_dicionario = m_objeto.para_dicionario()
    assert m_dicionario == d

def test_buscar_por_descricao():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('mercado',50.0,'saída'))
    controle.adicionar(Movimentacao('salario',100.0,'entrada'))
    controle.adicionar(Movimentacao('padaria',20.0,'saída'))
    resultado_busca = controle.buscar('mercado', None)
    assert [posicao for posicao, mov in resultado_busca] == [1]

def test_buscar_por_tipo():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('mercado',50.0,'saída'))
    controle.adicionar(Movimentacao('salario',100.0,'entrada'))
    controle.adicionar(Movimentacao('padaria',20.0,'saída'))
    resultado_busca_tipo = controle.buscar('saída', 'saída')
    assert [posicao for posicao, mov in resultado_busca_tipo] == [1,3]    

def test_busca_sem_resultado():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('mercado',50.0,'saída'))
    controle.adicionar(Movimentacao('salario',100.0,'entrada'))
    controle.adicionar(Movimentacao('padaria',20.0,'saída'))
    resultado_busca_sem_resultado = controle.buscar('xyz', None)
    assert resultado_busca_sem_resultado == []    

def test_editar_so_a_descricao():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('mercado',50.0,'saída'))
    controle.editar(1,'padaria',None,None)
    assert [(m.descricao,m.valor,m.tipo) for m in controle.movimentacoes] == [('padaria',50.0,'saída')]
    

def test_editar_tudo_none_nao_muda_nada():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('mercado',50.0,'saída'))
    controle.editar(1,None,None,None)
    assert [(m.descricao,m.valor,m.tipo) for m in controle.movimentacoes] == [('mercado',50.0,'saída')]

def test_editar_valor_e_tipo():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('mercado',50.0,'saída'))
    controle.editar(1,None,20.0,'entrada')
    assert [(m.descricao,m.valor,m.tipo) for m in controle.movimentacoes] == [('mercado',20.0,'entrada')]

def test_editar_posicao_zero_recusada():
    controle = ControleFinanceiro()
    controle.adicionar(Movimentacao('mercado',50.0,'saída'))
    with pytest.raises(IndexError):
        controle.editar(0,'x',None,None)  
    assert [(m.descricao,m.valor,m.tipo) for m in controle.movimentacoes] == [('mercado',50.0,'saída')]