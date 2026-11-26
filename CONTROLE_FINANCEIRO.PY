from datetime import datetime
import uuid
import dados_e_calculos
from controle import ControleFinanceiro
from movimentacao import Movimentacao

def adicionar_movimentacao(): 
    descricao = input('Descrição: ').strip().lower()
    while not descricao:
        descricao = input('Descrição não pode ficar em branco, Digite alguma descrição: ').strip().lower()
    valor = pedir_valor()
    tipo = validar()
    objeto = Movimentacao(descricao,valor,tipo)
    controle.adicionar(objeto)
    controle.salvar()

def pedir_valor():
    while True:
        try:
            valor = float(input('Digite o valor: ').replace(',','.'))
            if valor <= 0:
                print('\nDigite um valor maior que 0.')
            else:
                return valor
        except ValueError:
            print('\nValor invalido! Digite apenas numeros.\n')
            
def filtrar_por_tipo():
    if not controle.movimentacoes:
        print('\nNenhuma movimentação cadastrada.')
        return
    filtro = dados_e_calculos.normaliza_tipo(input('\nFiltrar lista por - [ENTRADA] / [SAÍDA]: '))
    while filtro is None:
        filtro = dados_e_calculos.normaliza_tipo(input('\nOpção inválida. Digite [ENTRADA] / [SAÍDA]: '))
    tipos = controle.filtrar_por_tipo(filtro)
    print()
    for i, mov in tipos:
        print(mov.texto_exibicao(i))
    if not tipos:
        print('\nNenhuma movimentação encontrada.')

def buscar_movimentacao():
    if not controle.movimentacoes:
        print('\nNenhuma movimentação cadastrada.')
        return
    pesquisa = input('\nDigite a descrição exata ou o tipo: ').strip().lower()
    while not pesquisa:
        pesquisa = input('\nOpção inválida. Digite a descrição exata ou o tipo: ').strip().lower()
    tipo_pesquisado = dados_e_calculos.normaliza_tipo(pesquisa)
    descricao_tipo = controle.buscar(pesquisa,tipo_pesquisado)
    print()
    
    for i, mov in descricao_tipo:
        print(mov.texto_exibicao(i))
    if not descricao_tipo:
        print('Nenhuma movimentação encontrada.')
        
def excluir_movimentacao():
    if not controle.movimentacoes:
        print('\nNenhuma movimentação cadastrada.')
        return
    listar_movimentacoes()
    while True:
        try:
            remover = pedir_posicao('\nQual movimentação voce quer remover: ')
            controle.excluir(remover)
            controle.salvar()
            print('\nMovimentação removida com sucesso')  
            break
        except IndexError as erro:
            print(erro)
        
def pedir_posicao(mensagem):
    while True:
        try:
            numero = int(input(mensagem))
            return numero    
        except ValueError:
            print('\nOpção não existe digite novamente.')

def editar_movimentacao():
    if not controle.movimentacoes:
        print('\nNenhuma movimentação cadastrada.')
        return
    listar_movimentacoes()
    while True:
        try:
            posicao = pedir_posicao('\nQual movimentação voce deseja editar: ')
            controle.conferir(posicao)
            nova_descricao = input('\nDigite a nova descrição: ').strip().lower()
            break
        except IndexError as erro:
            print(erro) 
    if not nova_descricao:
        nova_descricao = None
        print('\nA descrição não foi alterada.') 
    controle.editar(posicao, nova_descricao, None, None)
    controle.salvar()
    
    while True:
        try:
            novo_valor = input('\nDigite o novo valor: ').strip().replace(',','.')
            if not novo_valor:
                print('\nO valor não foi alterado.')
                break
            else:
                float_valor = float(novo_valor)
                if float_valor <= 0:
                    print('\nDigite um valor maior que 0')
                else:
                    lista_movimentacao[posicao -1]['Valor'] = float_valor
                    print('\nValor alterado.')
                    dados_e_calculos.salvar_dados(lista_movimentacao)
                    break
        except ValueError:
            print('\nDigite um número válido.')
    while True:
        novo_tipo = input('\nDigite o novo tipo: ').strip()
        if not novo_tipo:
            print('\nO tipo não foi alterado.')
            print('\nEdição concluída.')
            break
        else:
            novo_tipo = dados_e_calculos.normaliza_tipo(novo_tipo)
            while novo_tipo is None:
                print('\nTipo inválido.')
                novo_tipo = dados_e_calculos.normaliza_tipo(input('\nDigite Entrada ou Saída: '))
            lista_movimentacao[posicao - 1]['Tipo'] = novo_tipo
            dados_e_calculos.salvar_dados(lista_movimentacao)
            print('\nO tipo foi alterado.')
            print('\nEdição concluída.')
            break
            
def validar():    
    tipo = dados_e_calculos.normaliza_tipo(input('Tipo: '))
    while tipo is None:
        print('Tipo inválido')
        tipo = dados_e_calculos.normaliza_tipo(input('Digite Entrada ou Saída: '))
    return tipo

def mostrar_movimentacao(numero, mov):
    data = datetime.strptime(mov["DataHora"], "%Y-%m-%d %H:%M:%S")
    data_br = data.strftime("%d/%m/%Y %H:%M")
    print(f'{numero}. {mov["Descricao"]} - R$ {mov["Valor"]:.2f} - {mov["Tipo"].capitalize()} - {data_br}')

def listar_movimentacoes():
    if not controle.movimentacoes:
        print('\nNenhuma movimentação cadastrada.')
    else:
        print('\n===== MOVIMENTAÇÕES =====\n')
        for i,objeto in enumerate(controle.movimentacoes, start= 1):
            print(objeto.texto_exibicao(i))
          
def resumo():
    print('\n===== RESUMO =====\n')
    entradas, saidas = controle.calcular_totais()
    print(f'Total de entradas: R$ {entradas:.2f}')
    print(f'Total de saídas: R$ {saidas:.2f}')
    print(f'Saldo: R$ {controle.saldo():.2f}')

def encerrar():
    print('\nPrograma encerrado.\n')        


menu = '''
\n===== CONTROLE FINANCEIRO =====\n
1 - Adicionar movimentação
2 - Listar movimentações
3 - Ver saldo
4 - Ver resumo
5 - Buscar movimentação
6 - Excluir movimentação
7 - Filtrar movimentação por tipo
8 - Editar movimentação
9 - Encerrar programa

Escolha uma opção: '''
if __name__ == "__main__":
    controle = ControleFinanceiro()
    controle.carregar()
    lista_movimentacao = dados_e_calculos.carregar_dados()
    while True:
        try:
            opcao = int(input(menu))
        except ValueError:
            print('\nDigite um número válido!')
            continue
        
        if opcao == 1:
            adicionar_movimentacao()      
        elif opcao == 2:
            listar_movimentacoes()
        elif opcao == 3:
            print(f'Saldo: R$ {controle.saldo():.2f}')
        elif opcao == 4:
            resumo()
        elif opcao == 5:
            buscar_movimentacao()
        elif opcao == 6:
            excluir_movimentacao()
        elif opcao == 7:
            filtrar_por_tipo()
        elif opcao == 8:
            editar_movimentacao()
        elif opcao == 9:
            encerrar()
            break
        else:
            print('\nOpção inválida')
        