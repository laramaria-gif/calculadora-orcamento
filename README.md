# Calculadora de Orçamento

Programa em Python, executado no terminal, para registrar receitas e
despesas e acompanhar o saldo e os gastos por categoria.

## Tecnologias
- Python 3
- Git e GitHub

## Como rodar
```bash
git clone https://github.com/laramaria-gif/calculadora-orcamento.git
cd calculadora-orcamento
python3 orcamento.py
```

## Funcionalidades
- Cadastro de receitas e despesas
- Cálculo de saldo
- Resumo de despesas por categoria
- Validação de entradas (campo vazio, texto no lugar de número, valores negativos)

## Demonstração
![Menu da calculadora](prints/menu.png)

## O que aprendi
- Separar o programa em funções pequenas, cada uma com uma tarefa
  (menu, leitura de dados, cálculo do saldo, resumo).
- Validar o que o usuário digita com `while True` e `try/except`, para o
  programa não quebrar quando alguém digita texto no lugar de um número.
- Usar dicionários para agrupar as despesas por categoria.
- Dificuldade: deixei linhas de teste soltas no código e o menu aparecia
  duas vezes ao rodar. Aprendi a remover o código de teste antes do commit
  e a ler a saída do programa de cima para baixo para achar o problema.
