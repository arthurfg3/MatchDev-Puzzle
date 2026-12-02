
desafios = [

    # VARIÁVEIS E OPERAÇÕES - FÁCIL

    {
        "id": 1,
        "conteudo": "Variáveis e operações",
        "dificuldade": "Fácil",
        "titulo": "Dobro de um número",
        "enunciado": "Organize o código para calcular o dobro de um número.",
        "pecas": [
            "numero = int(input())",
            "dobro = numero * 2",
            "print(dobro)"
        ],
        "respostas_validas": [
            [0, 1, 2]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "Primeiro recebemos o número. Depois calculamos "
            "seu dobro e, por último, mostramos o resultado. "
            "Não podemos utilizar uma variável antes de criá-la."
        )
    },

    {
        "id": 7,
        "conteudo": "Variáveis e operações",
        "dificuldade": "Fácil",
        "titulo": "Soma de dois números",
        "enunciado": "Receba dois números inteiros e mostre a soma entre eles.",
        "pecas": [
            "a = int(input())",
            "b = int(input())",
            "soma = a + b",
            "print(soma)"
        ],
        "respostas_validas": [
            [0, 1, 2, 3],
            [1, 0, 2, 3]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "Os dois números devem ser recebidos antes da soma. "
            "A ordem de leitura pode variar, pois a soma é "
            "uma operação comutativa. Por último, usamos print."
        )
    },

    {
        "id": 8,
        "conteudo": "Variáveis e operações",
        "dificuldade": "Fácil",
        "titulo": "Conversão de medidas",
        "enunciado": "Receba uma medida em metros e converta para centímetros.",
        "pecas": [
            "metros = float(input())",
            "centimetros = metros * 100",
            "print(centimetros)"
        ],
        "respostas_validas": [
            [0, 1, 2]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "Um metro possui 100 centímetros. Primeiro "
            "recebemos a medida, multiplicamos por 100 "
            "e mostramos o resultado."
        )
    },


    # VARIÁVEIS E OPERAÇÕES - DIFÍCIL

    {
        "id": 2,
        "conteudo": "Variáveis e operações",
        "dificuldade": "Difícil",
        "titulo": "Média de três notas",
        "enunciado": "Organize o código para calcular a média de três notas.",
        "pecas": [
            "nota1 = float(input())",
            "nota2 = float(input())",
            "nota3 = float(input())",
            "media = (nota1 + nota2 + nota3) / 3",
            "print(media)"
        ],
        "respostas_validas": [
            [0, 1, 2, 3, 4],
            [0, 2, 1, 3, 4],
            [1, 0, 2, 3, 4],
            [1, 2, 0, 3, 4],
            [2, 0, 1, 3, 4],
            [2, 1, 0, 3, 4]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "As três notas precisam ser recebidas antes "
            "do cálculo da média. A ordem de leitura pode "
            "variar, desde que todas sejam definidas antes "
            "de calcular e imprimir a média."
        )
    },

    {
        "id": 9,
        "conteudo": "Variáveis e operações",
        "dificuldade": "Difícil",
        "titulo": "Desconto em uma compra",
        "enunciado": "Receba o preço de um produto e calcule seu valor final com desconto de 15%.",
        "pecas": [
            "preco = float(input())",
            "desconto = preco * 0.15",
            "valor_final = preco - desconto",
            "print(valor_final)"
        ],
        "respostas_validas": [
            [0, 1, 2, 3]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "Primeiro recebemos o preço original. "
            "Depois calculamos 15% desse valor e "
            "subtraímos o desconto do preço. "
            "Por último, mostramos o valor final."
        )
    },

    {
        "id": 10,
        "conteudo": "Variáveis e operações",
        "dificuldade": "Difícil",
        "titulo": "Conversão de tempo",
        "enunciado": "Converta uma quantidade inteira de segundos não negativos em horas, minutos e segundos.",
        "pecas": [
            "total = int(input())",
            "horas = total // 3600",
            "resto = total % 3600",
            "minutos = resto // 60",
            "segundos = resto % 60",
            "print(horas, minutos, segundos)"
        ],
        "respostas_validas": [
            [0, 1, 2, 3, 4, 5],
            [0, 1, 2, 4, 3, 5],
            [0, 2, 1, 3, 4, 5],
            [0, 2, 1, 4, 3, 5],
            [0, 2, 3, 1, 4, 5],
            [0, 2, 3, 4, 1, 5],
            [0, 2, 4, 1, 3, 5],
            [0, 2, 4, 3, 1, 5]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "O operador // realiza a divisão inteira. "
            "O operador % calcula o resto da divisão. "
            "Uma hora possui 3600 segundos e um minuto "
            "possui 60 segundos. As operações podem variar "
            "de ordem quando não dependem umas das outras."
        )
    },


    # CONDICIONAIS - FÁCIL

    {
        "id": 3,
        "conteudo": "Condicionais",
        "dificuldade": "Fácil",
        "titulo": "Verificar maioridade",
        "enunciado": "Organize o código para verificar se uma pessoa é maior de idade.",
        "pecas": [
            "idade = int(input())",
            "if idade >= 18:",
            "    print('Maior de idade')",
            "else:",
            "    print('Menor de idade')"
        ],
        "respostas_validas": [
            [0, 1, 2, 3, 4]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "Primeiro recebemos a idade. Depois, o if "
            "verifica se ela é maior ou igual a 18. "
            "O else trata os demais casos. "
            "A indentação define quais instruções "
            "pertencem a cada bloco."
        )
    },

    {
        "id": 11,
        "conteudo": "Condicionais",
        "dificuldade": "Fácil",
        "titulo": "Par ou ímpar",
        "enunciado": "Receba um número inteiro e descubra se ele é par ou ímpar.",
        "pecas": [
            "numero = int(input())",
            "if numero % 2 == 0:",
            "    print('Par')",
            "else:",
            "    print('Impar')"
        ],
        "respostas_validas": [
            [0, 1, 2, 3, 4]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "O operador % calcula o resto da divisão. "
            "Se o resto da divisão por 2 for igual a zero, "
            "o número é par. Caso contrário, é ímpar."
        )
    },

    {
        "id": 12,
        "conteudo": "Condicionais",
        "dificuldade": "Fácil",
        "titulo": "Aprovado ou reprovado",
        "enunciado": "Verifique se um aluno foi aprovado considerando a nota mínima 5.",
        "pecas": [
            "nota = float(input())",
            "if nota >= 5:",
            "    print('Aprovado')",
            "else:",
            "    print('Reprovado')"
        ],
        "respostas_validas": [
            [0, 1, 2, 3, 4]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "Primeiro recebemos a nota do aluno. "
            "Se ela for maior ou igual a 5, o aluno "
            "está aprovado. Caso contrário, está reprovado."
        )
    },


    # CONDICIONAIS - DIFÍCIL

    {
        "id": 4,
        "conteudo": "Condicionais",
        "dificuldade": "Difícil",
        "titulo": "Maior de dois números",
        "enunciado": "Organize o código para mostrar o maior de dois números.",
        "pecas": [
            "a = int(input())",
            "b = int(input())",
            "if a > b:",
            "    print(a)",
            "else:",
            "    print(b)"
        ],
        "respostas_validas": [
            [0, 1, 2, 3, 4, 5],
            [1, 0, 2, 3, 4, 5]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "Os dois números precisam ser definidos antes "
            "da comparação. O if verifica se a é maior "
            "que b. Caso contrário, o else mostra b. "
            "Se forem iguais, mostrar b também é válido."
        )
    },

    {
        "id": 13,
        "conteudo": "Condicionais",
        "dificuldade": "Difícil",
        "titulo": "Classificação de notas",
        "enunciado": "Classifique uma nota: excelente a partir de 9, aprovado a partir de 5 e reprovado abaixo de 5.",
        "pecas": [
            "nota = float(input())",
            "if nota >= 9:",
            "    print('Excelente')",
            "elif nota >= 5:",
            "    print('Aprovado')",
            "else:",
            "    print('Reprovado')"
        ],
        "respostas_validas": [
            [0, 1, 2, 3, 4, 5, 6]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "Devemos verificar primeiro se a nota é maior "
            "ou igual a 9. Caso contrário, o elif verifica "
            "se ela é maior ou igual a 5. O else trata "
            "as notas restantes. A ordem das condições "
            "é importante para evitar classificações erradas."
        )
    },

    {
        "id": 14,
        "conteudo": "Condicionais",
        "dificuldade": "Difícil",
        "titulo": "Positivo, negativo ou zero",
        "enunciado": "Classifique um número inteiro como positivo, negativo ou zero.",
        "pecas": [
            "numero = int(input())",
            "if numero > 0:",
            "    print('Positivo')",
            "elif numero < 0:",
            "    print('Negativo')",
            "else:",
            "    print('Zero')"
        ],
        "respostas_validas": [
            [0, 1, 2, 3, 4, 5, 6]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "O if verifica se o número é maior que zero. "
            "O elif verifica se ele é menor que zero. "
            "Se nenhuma dessas condições for verdadeira, "
            "o número é igual a zero."
        )
    },


    # REPETIÇÕES - FÁCIL

    {
        "id": 5,
        "conteudo": "Repetições",
        "dificuldade": "Fácil",
        "titulo": "Contagem de 1 até 5",
        "enunciado": "Organize o código para imprimir os números de 1 até 5.",
        "pecas": [
            "for numero in range(1, 6):",
            "    print(numero)"
        ],
        "respostas_validas": [
            [0, 1]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "O for percorre os números gerados pelo range. "
            "O range(1, 6) gera os valores de 1 até 5, "
            "pois o limite final não é incluído. "
            "O print deve ficar indentado dentro do laço."
        )
    },

    {
        "id": 15,
        "conteudo": "Repetições",
        "dificuldade": "Fácil",
        "titulo": "Tabuada de um número",
        "enunciado": "Receba um número e mostre os resultados de sua multiplicação por 1 até 10.",
        "pecas": [
            "numero = int(input())",
            "for i in range(1, 11):",
            "    resultado = numero * i",
            "    print(resultado)"
        ],
        "respostas_validas": [
            [0, 1, 2, 3]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "Primeiro recebemos o número. O for percorre "
            "os valores de 1 até 10. Em cada repetição, "
            "multiplicamos o número pelo valor de i "
            "e mostramos o resultado."
        )
    },

    {
        "id": 16,
        "conteudo": "Repetições",
        "dificuldade": "Fácil",
        "titulo": "Contagem regressiva",
        "enunciado": "Organize o código para contar de 5 até 1 e depois mostrar a palavra Fim.",
        "pecas": [
            "for numero in range(5, 0, -1):",
            "    print(numero)",
            "print('Fim')"
        ],
        "respostas_validas": [
            [0, 1, 2]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "O terceiro argumento do range define o passo. "
            "Utilizamos -1 para realizar uma contagem "
            "decrescente. A mensagem Fim deve ficar "
            "fora do laço para aparecer apenas uma vez."
        )
    },


    # REPETIÇÕES - DIFÍCIL

    {
        "id": 6,
        "conteudo": "Repetições",
        "dificuldade": "Difícil",
        "titulo": "Soma dos números de 1 até 10",
        "enunciado": "Organize o código para calcular a soma dos números de 1 até 10.",
        "pecas": [
            "soma = 0",
            "for numero in range(1, 11):",
            "    soma = soma + numero",
            "print(soma)"
        ],
        "respostas_validas": [
            [0, 1, 2, 3]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "Primeiro inicializamos a variável soma com zero. "
            "Depois, o for percorre os números de 1 até 10. "
            "A cada repetição, adicionamos o número à soma. "
            "Por último, mostramos o resultado, que será 55."
        )
    },

    {
        "id": 17,
        "conteudo": "Repetições",
        "dificuldade": "Difícil",
        "titulo": "Contagem de números pares",
        "enunciado": "Conte quantos números pares existem entre 1 e 20.",
        "pecas": [
            "contador = 0",
            "for numero in range(1, 21):",
            "    if numero % 2 == 0:",
            "        contador = contador + 1",
            "print(contador)"
        ],
        "respostas_validas": [
            [0, 1, 2, 3, 4]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "Inicializamos o contador com zero. "
            "O for percorre os números de 1 até 20. "
            "O if verifica se cada número é par. "
            "Quando a condição é verdadeira, aumentamos "
            "o contador. O resultado final será 10."
        )
    },

    {
        "id": 18,
        "conteudo": "Repetições",
        "dificuldade": "Difícil",
        "titulo": "Fatorial de um número",
        "enunciado": "Receba um número inteiro não negativo e calcule seu fatorial.",
        "pecas": [
            "numero = int(input())",
            "fatorial = 1",
            "for i in range(1, numero + 1):",
            "    fatorial = fatorial * i",
            "print(fatorial)"
        ],
        "respostas_validas": [
            [0, 1, 2, 3, 4],
            [1, 0, 2, 3, 4]
        ],
        "max_tentativas": 3,
        "explicacao": (
            "O fatorial é o produto dos números inteiros "
            "positivos até o número informado. Inicializamos "
            "o acumulador com 1, pois ele é o elemento neutro "
            "da multiplicação. O for realiza as multiplicações "
            "e o print mostra o resultado final."
        )
    }
]
