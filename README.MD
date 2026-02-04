# Estudo de Padrões Emergentes em Autômatos Celulares Binários Bidimensionais

Este repositório apresenta a implementação de um autômato celular binário bidimensional
inspirado no modelo clássico conhecido como Jogo da Vida de Conway. O objetivo do projeto
é investigar como regras locais simples podem dar origem a padrões globais complexos e
comportamentos emergentes ao longo do tempo.

O trabalho foi desenvolvido no contexto da disciplina de Autômatos Celulares da
Universidade Federal Rural de Pernambuco (UFRPE).

---

## Introdução

Autômatos celulares são modelos computacionais discretos amplamente utilizados para o
estudo de sistemas complexos. Eles consistem em uma grade de células que evoluem ao longo
do tempo de acordo com regras locais determinísticas, baseadas no estado das células
vizinhas.

Mesmo com regras extremamente simples, esses sistemas podem apresentar fenômenos
complexos, como auto-organização, estabilidade, oscilação e emergência de estruturas
espaciais. O Jogo da Vida, proposto por John Conway em 1970, é um dos exemplos mais
conhecidos e estudados desse tipo de sistema.

---

## Descrição do Modelo

O modelo implementado neste projeto consiste em:

- Uma grade bidimensional de células.
- Cada célula pode assumir dois estados:
  - 1 (ativa)
  - 0 (inativa)
- A evolução do sistema ocorre em passos de tempo discretos (gerações).
- A atualização do estado das células é realizada de forma síncrona.
- A vizinhança considerada é a vizinhança de Moore, composta por oito células adjacentes.

---

## Regras de Transição

As regras de atualização do autômato celular são definidas da seguinte forma:

- Uma célula ativa com menos de dois vizinhos ativos torna-se inativa (isolamento).
- Uma célula ativa com dois ou três vizinhos ativos permanece ativa.
- Uma célula ativa com mais de três vizinhos ativos torna-se inativa (superpopulação).
- Uma célula inativa torna-se ativa se possuir exatamente três vizinhos ativos.

Essas regras são aplicadas simultaneamente a todas as células da grade a cada geração.

---

## Implementação Computacional

O modelo foi implementado utilizando a linguagem Python, com o auxílio das bibliotecas
NumPy para manipulação de matrizes e Matplotlib para visualização gráfica e animação
da evolução do sistema.

A simulação permite observar visualmente a dinâmica do autômato celular e analisar
a evolução da densidade de células ativas ao longo do tempo.

---

## Como Executar o Projeto

### Requisitos

- Python 3.9 ou superior
- Bibliotecas Python:
  - numpy
  - matplotlib

### Instalação das Dependências

No terminal, execute:

```bash
pip install -r requirements.txt
```
