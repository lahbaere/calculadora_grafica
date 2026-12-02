# Documentação do Projeto

## 1. Apresentação

A Calculadora Gráfica é uma aplicação desktop desenvolvida em Python, com interface gráfica criada por meio da biblioteca Tkinter.

O sistema foi desenvolvido para o cliente Dionísio, com o objetivo de disponibilizar uma ferramenta prática para a realização de cálculos matemáticos do cotidiano.

## 2. Objetivo

Desenvolver uma calculadora de fácil utilização, com operações matemáticas essenciais, organização visual e respostas apresentadas diretamente na interface.

## 3. Funcionalidades

O sistema disponibiliza:

- Adição, subtração, multiplicação e divisão.
- Operações com números decimais.
- Utilização de números negativos.
- Cálculo de porcentagens.
- Limpeza completa da expressão.
- Exclusão do último caractere.
- Exibição de mensagens em caso de erros.

## 4. Interface

A interface foi desenvolvida com Tkinter e possui:

- Visor para exibição das expressões e resultados.
- Botões numéricos.
- Botões de operações matemáticas.
- Botões de funções especiais.
- Organização em grade para facilitar a utilização.

O visual utiliza tons de cinza, fundo escuro e detalhes em laranja.

## 5. Tecnologias

**Python:** linguagem utilizada no desenvolvimento.

**Tkinter:** biblioteca responsável pela interface gráfica.

**AST:** recurso utilizado para interpretar expressões matemáticas de maneira controlada.

**Operator:** biblioteca utilizada para executar as operações matemáticas permitidas.

**Math e Regex:** utilizadas para validações e tratamento das expressões.

## 6. Funcionamento

O usuário seleciona os números e operadores por meio dos botões. A expressão é apresentada no visor e, ao pressionar o botão de igualdade, o sistema realiza o cálculo e exibe o resultado.

A porcentagem considera a operação selecionada. Por exemplo:

- 200 + 10% = 220
- 200 - 10% = 180
- 200 × 10% = 20
- 200 ÷ 10% = 2000

## 7. Tratamento de erros

O sistema possui verificações para evitar cálculos inválidos e operações não permitidas.

Quando ocorre uma divisão por zero, uma mensagem informa que a operação não pode ser realizada.

Expressões inválidas também são identificadas e apresentadas ao usuário por meio de uma mensagem de erro.

## 8. Limitações

A aplicação foi desenvolvida para operações matemáticas básicas e porcentagens. Não possui histórico de cálculos, funções científicas ou armazenamento de resultados.

## 9. Considerações finais

A Calculadora Gráfica reúne as principais operações matemáticas em uma interface simples e organizada. O desenvolvimento priorizou a facilidade de utilização, a clareza visual e o funcionamento das operações propostas.
