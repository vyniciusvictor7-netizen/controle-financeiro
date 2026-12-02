# Controle Financeiro

Ele serve para ter controle sobre suas finanças, anotar suas movimentações no mês seja elas: recebimento de salário, compras e afins.
Programa útil para pessoas que não têm controle sobre as suas finanças e gostariam de deixar salvo suas movimentações.

## Funcionalidades

- Abre um menu do Controle Financeiro com 9 funcionalidades.

### No menu

1. Cadastrar movimentação (Cadastrar movimentações de entrada e saída)
2. Listar movimentações (listar todas as suas movimentações com data e a hora em que foi feita)
3. Ver saldo (Mostra o seu saldo atual)
4. Ver resumo (Mostra todas as suas entradas, saídas e saldo)
5. Buscar movimentação (Busca uma movimentação pela descrição ou pelo tipo entrada ou saída)
6. Excluir movimentação (Exclui uma movimentação pela sua posição)
7. Filtrar movimentação por tipo (Filtra uma lista pelo tipo de movimentação entrada ou saída)
8. Editar movimentação (Edita uma movimentação podendo alterar sua descrição, valor e seu tipo)
9. Encerrar programa (Encerra o programa)

### Por trás do programa

- Os dados ficam armazenados em um JSON, para que você não perca nada ao fechar.
- Na hora do cadastro cada movimentação recebe a descrição, valor, tipo, data, hora e um ID único.
- Quando o arquivo está vazio ou estragado o programa abre sem erros, começando com uma lista vazia.
- Na opção 8 (Editar movimentação), se o usuário apertar ENTER sem escrever nada em um campo, o programa mantém o valor atual desse campo.
- Se o usuário apertar ENTER nos três campos, o programa avisa que nenhuma alteração foi feita e não grava nada no arquivo.
- O código é dividido em quatro arquivos:
  - `movimentacao.py`: tem a classe `Movimentacao`, o molde de cada movimentação (descrição, valor, tipo, data e hora e ID). Ela gera a data e o ID sozinha, converte a movimentação em dicionário para salvar no JSON, recria o objeto a partir do JSON mantendo a data e o ID que já estavam gravados e monta o texto que aparece na tela.
  - `controle.py`: tem a classe `ControleFinanceiro`, que guarda a lista de movimentações e faz adicionar, excluir, editar, buscar, filtrar por tipo, calcular os totais e o saldo, salvar e carregar. Não tem `input` nem `print`.
  - `dados_e_calculos.py`: lê e grava o arquivo JSON e trata o texto do tipo (entrada ou saída).
  - `CONTROLE_FINANCEIRO.PY`: tem o menu e todos os `input` e `print` do programa. 

## Limitações do programa

- Quando o arquivo está estragado o programa começa sem avisar e o próximo cadastro grava por cima.
- O programa ainda não permite que cada pessoa tenha suas movimentações separadas.
- A data e a hora são definidas no momento em que o usuário cadastra a movimentação, e ele não pode escolher outra.
- A edição não registra quando a movimentação foi alterada, a data e a hora guardadas são sempre as do cadastro.
- Para editar e excluir o usuário escolhe pela posição na lista e não pelo ID.
- O programa ainda não permite filtrar por data e hora ou categoria.

## Como rodar

- Atualmente testado na versão do python 3.12
- Precisam estar na mesma pasta os arquivos `CONTROLE_FINANCEIRO.PY`, `dados_e_calculos.py`, `controle.py`, `movimentacao.py`
- Para abrir o programa digite no terminal da pasta onde estão os arquivos `python CONTROLE_FINANCEIRO.PY` se não funcionar tente `py CONTROLE_FINANCEIRO.PY`
- Os dados ficam guardados em um arquivo JSON com o nome: `movimentacoes.json` (ele é criado dentro da pasta onde o programa está rodando)

## O que aprendi

- Usar POO para organizar o código: a classe `Movimentacao` é o molde, e o `__init__` preenche cada movimentação na hora em que ela é criada.
- Usar o `self` para cada movimentação guardar seus próprios dados (descrição, valor e tipo), por isso duas movimentações do mesmo molde têm dados diferentes.
- Usar o `@classmethod` (`de_dicionario`) para recriar uma movimentação a partir do JSON mantendo o ID e a data que já estavam gravados, em vez de gerar novos toda vez que o programa abre.
- Usar o `raise IndexError` para disparar um erro de propósito, com a mensagem que eu escolhi, quando a posição não existe. A interface captura com `try/except`, e o programa não quebra.
- Usar parâmetros com valor padrão: o `pedir_valor()` funciona igual no cadastro e ganha uma frase própria na edição, sem eu escrever duas funções.
- Separar os papéis: a interface pergunta e valida o que o usuário digita, e a classe só recebe os dados prontos, guarda e calcula.