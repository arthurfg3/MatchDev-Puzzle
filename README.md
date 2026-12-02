
# 🧩 MatchDev Puzzle

## Sobre o projeto

O MatchDev Puzzle é uma ferramenta educacional interativa
desenvolvida para auxiliar estudantes na aprendizagem de
algoritmos e programação utilizando a linguagem Python.

O projeto utiliza a metodologia de Parsons Problems,
na qual o estudante precisa reorganizar blocos de código
para construir uma solução correta.

## Objetivo

Desenvolver o raciocínio lógico e facilitar a compreensão
da estrutura dos algoritmos de maneira interativa.

## Funcionalidades

- Menu interativo.
- Banco com 18 desafios.
- Três categorias de conteúdo.
- Dois níveis de dificuldade.
- Três desafios por conteúdo e dificuldade.
- Embaralhamento automático das questões e das peças.
- Movimentação das peças por arrastar e soltar.
- Três tentativas por questão.
- Correção automática das respostas.
- Justificativa educativa após o esgotamento das tentativas.
- Sistema de pontuação.
- Barra de progresso.
- Tela de resultado final.
- Possibilidade de jogar novamente.

## Banco de questões

| Conteúdo | Fácil | Difícil | Total |
| --- | --- | --- | --- |
| Variáveis e operações | 3 | 3 | 6 |
| Condicionais | 3 | 3 | 6 |
| Repetições | 3 | 3 | 6 |
| Total | 9 | 9 | 18 |

## Sistema de pontuação

| Desempenho | Pontos |
| --- | --- |
| Acerto na primeira tentativa | 3 |
| Acerto na segunda tentativa | 2 |
| Acerto na terceira tentativa | 1 |
| Tentativas esgotadas | 0 |

A pontuação máxima por categoria é de 9 pontos.

## Tecnologias utilizadas

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- JSON
- Git
- GitHub

## Conceitos de APC utilizados

- Variáveis e operadores
- Strings
- Estruturas condicionais
- Laços de repetição
- Funções
- Listas
- Dicionários
- Validação de dados

## Recursos complementares

- Biblioteca random
- Framework Flask
- Comunicação por API
- Formato JSON
- Gerenciamento de sessões
- Manipulação do DOM
- Drag and Drop

## Estrutura do projeto

    MatchDev-Puzzle/
    ├── algoritmo/
    │   ├── desafios.py
    │   ├── jogo.py
    │   └── verificacao.py
    ├── interface/
    │   ├── index.html
    │   ├── style.css
    │   └── puzzle.js
    ├── documentos/
    ├── app.py
    ├── requirements.txt
    ├── .gitignore
    └── README.md

## Como executar o projeto

É necessário possuir o Python instalado.

Clone o repositório:

    git clone https://github.com/arthurfg3/MatchDev-Puzzle.git

Entre na pasta do projeto:

    cd MatchDev-Puzzle

Crie um ambiente virtual:

    python -m venv .venv

Instale as dependências no Windows:

    .venv\Scripts\python.exe -m pip install -r requirements.txt

Execute o servidor:

    .venv\Scripts\python.exe app.py

Acesse no navegador:

    http://127.0.0.1:5000

## Limitações atuais

A movimentação das peças foi desenvolvida para utilização
com mouse em computadores.

Os resultados são mantidos durante a sessão do navegador,
sem armazenamento permanente em banco de dados.

## Contexto acadêmico

Universidade de Brasília - UnB

Curso: Licenciatura em Computação

Disciplina: Algoritmos e Programação de Computadores (APC)

Semestre: 2026.2
