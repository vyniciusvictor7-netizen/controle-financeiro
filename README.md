# Controle Financeiro

Programa de terminal para controlar suas finanças: anotar as movimentações do mês, como recebimento de salário, compras e afins, e deixar tudo salvo.
Serve para quem não tem controle sobre as suas finanças e quer um lugar simples para guardar suas movimentações.

## Funcionalidades

### No menu

1. Cadastrar movimentação (entrada ou saída)
2. Listar movimentações, com data e hora em que foram feitas
3. Ver saldo atual
4. Ver resumo (total de entradas, total de saídas e saldo)
5. Buscar movimentação pela descrição ou pelo tipo
6. Excluir movimentação pela posição
7. Filtrar movimentações por tipo
8. Editar movimentação (descrição, valor e tipo, e cada campo pode ser mantido com ENTER)
9. Encerrar programa

### Por trás do programa

- Os dados ficam guardados em um arquivo JSON, para você não perder nada ao fechar.
- Cada movimentação recebe descrição, valor, tipo, data, hora e um ID único, gerado sozinho.
- Quando o arquivo está vazio ou estragado, o programa abre sem erro, começando com uma lista vazia.
- Na edição, ENTER em um campo mantém o valor atual. Se der ENTER nos três campos, o programa avisa que nada mudou e não grava.
- O programa valida o que o usuário digita: valor maior que zero, tipo entre entrada e saída, descrição não vazia e posição existente.

### Como o código está organizado

O código usa programação orientada a objetos e é dividido em quatro arquivos:

- `movimentacao.py`: a classe `Movimentacao`, o molde de cada movimentação. Gera a data e o ID sozinha, converte para dicionário (para salvar no JSON), recria o objeto a partir do JSON mantendo o ID e a data originais e monta o texto mostrado na tela.
- `controle.py`: a classe `ControleFinanceiro`, que guarda a lista de movimentações e faz adicionar, excluir, editar, buscar, filtrar por tipo, calcular totais e saldo, salvar e carregar. Não tem `input` nem `print`.
- `arquivo_json.py`: lê e grava o arquivo JSON e trata o texto do tipo (entrada ou saída).
- `CONTROLE_FINANCEIRO.PY`: o menu, com todos os `input` e `print`. A interface pergunta e valida, e as classes só recebem os dados prontos.

## Como rodar

1. Tenha o Python instalado (testado na versão 3.12).
2. Deixe na mesma pasta os arquivos `CONTROLE_FINANCEIRO.PY`, `controle.py`, `movimentacao.py` e `arquivo_json.py`.
3. No terminal, dentro dessa pasta, rode `python CONTROLE_FINANCEIRO.PY`. Se não funcionar, tente `py CONTROLE_FINANCEIRO.PY`.
4. Os dados ficam no arquivo `movimentacoes.json`, criado na pasta de onde o programa é executado.

## Testes

O projeto usa o `pytest`. Os testes ficam em `test_controlefinanceiro.py` e cobrem saldo, totais, exclusão, filtro, busca, edição e a conversão de ida e volta da movimentação.

Para rodar:

1. Crie e ative o ambiente virtual: `python -m venv .venv` e depois `.venv\Scripts\Activate.ps1` (no Windows, com PowerShell).
2. Instale as dependências: `pip install -r requirements.txt`.
3. Rode `pytest`.

Nos testes, cada um recebe um controle novo (com *fixtures*), então um teste nunca interfere no outro.

## Limitações

- Quando o arquivo está estragado, o programa começa sem avisar, e o próximo cadastro grava por cima.
- Não existe cadastro de pessoas: todas as movimentações ficam no mesmo arquivo.
- A data e a hora são as do momento do cadastro, e o usuário não pode escolher outra.
- A edição não registra quando a movimentação foi alterada.
- Para editar e excluir, o usuário escolhe pela posição na lista, e não pelo ID.
- O programa ainda não filtra por data, hora ou categoria.

## O que aprendi

- Usar POO para organizar o código: a classe `Movimentacao` é o molde, e o `__init__` preenche cada movimentação na hora em que ela é criada.
- Usar o `self` para cada movimentação guardar os próprios dados.
- Usar o `@classmethod` (`de_dicionario`) para recriar uma movimentação a partir do JSON mantendo o ID e a data que já estavam gravados.
- Usar o `raise IndexError` para disparar um erro de propósito quando a posição não existe, e o `try/except` da interface para o programa não quebrar.
- Usar parâmetros com valor padrão: o `pedir_valor()` funciona igual no cadastro e ganha uma frase própria na edição.
- Separar os papéis: a interface pergunta e valida, e a classe só recebe os dados prontos, guarda e calcula.
- Escrever testes com `pytest` e provar que eles protegem, quebrando o código de propósito e vendo o teste falhar.
- Usar `venv` para isolar as bibliotecas do projeto e `requirements.txt` para registrar quais são.