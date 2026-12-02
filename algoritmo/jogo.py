
from desafios import desafios
from verificacao import verificar_resposta
import random


def jogar_desafio(desafio):
    print()
    print("===== MATCHDEV PUZZLE =====")
    print("Desafio:", desafio["titulo"])
    print("Enunciado:", desafio["enunciado"])

    pecas = desafio["pecas"]

    # Embaralha as posições das peças
    ordem_embaralhada = list(range(len(pecas)))
    random.shuffle(ordem_embaralhada)

    # Evita começar com as peças já na ordem correta
    while ordem_embaralhada in desafio["respostas_validas"]:
        random.shuffle(ordem_embaralhada)

    tentativas = 0
    acertou = False
    max_tentativas = desafio["max_tentativas"]

    while tentativas < max_tentativas and not acertou:
        print()
        print("Organize as linhas abaixo:")
        print()

        for numero, indice in enumerate(ordem_embaralhada, 1):
            print(numero, "-", pecas[indice])

        print()
        print("Tentativa:", tentativas + 1, "de", max_tentativas)

        entrada = input(
            "Digite os números das linhas na ordem correta "
            "(exemplo: 2 1 3): "
        )

        try:
            posicoes = []

            for valor in entrada.split():
                posicoes.append(int(valor))

            numeros_esperados = list(range(1, len(pecas) + 1))

            if sorted(posicoes) != numeros_esperados:
                print()
                print("Entrada inválida!")
                print("Use todos os números exibidos, sem repetir.")
                continue

            # Converte as posições digitadas em índices originais
            ordem_aluno = []

            for posicao in posicoes:
                indice_original = ordem_embaralhada[posicao - 1]
                ordem_aluno.append(indice_original)

            # Verifica se a sequência é uma das respostas válidas
            acertou = verificar_resposta(
                ordem_aluno,
                desafio["respostas_validas"]
            )

            tentativas += 1

            if acertou:
                print("Parabéns! Você acertou!")
                print("Desafio concluído com sucesso!")
            acertou = verificar_resposta(
            ordem_aluno,
            desafio["respostas_validas"]
            )
            print("Resultado:", acertou)

            tentativas += 1

            if acertou:
                print()
                print("Parabéns! Você acertou!")
                print("Desafio concluído com sucesso!")
                tentativas += 1

            if acertou:
                print()
                print("Parabéns! Você acertou!")
                print("Desafio concluído com sucesso!")

            elif tentativas < max_tentativas:
                restantes = max_tentativas - tentativas

                print()
                print("Resposta incorreta.")
                print("Tentativas restantes:", restantes)

            else:
                print()
                print("Suas tentativas acabaram!")
                print()
                print("===== JUSTIFICATIVA =====")
                print(desafio["explicacao"])

                print()
                print("Uma sequência correta seria:")

                resposta = desafio["respostas_validas"][0]

                for indice in resposta:
                    print(pecas[indice])

        except ValueError:
            print()
            print("Entrada inválida! Digite apenas números.")


def iniciar_jogo():
    print()
    print("===== BEM-VINDO AO MATCHDEV PUZZLE =====")
    print("Aprenda Python, peça por peça!")
    print()

    print("Escolha um conteúdo:")
    print("1 - Variáveis e operações")
    print("2 - Condicionais")
    print("3 - Repetições")

    opcao = input("Digite sua opção: ")

    conteudos = {
        "1": "Variáveis e operações",
        "2": "Condicionais",
        "3": "Repetições"
    }

    if opcao not in conteudos:
        print("Conteúdo inválido.")
        return

    conteudo_escolhido = conteudos[opcao]

    print()
    print("Escolha a dificuldade:")
    print("1 - Fácil")
    print("2 - Difícil")

    opcao_dificuldade = input("Digite sua opção: ")

    dificuldades = {
        "1": "Fácil",
        "2": "Difícil"
    }

    if opcao_dificuldade not in dificuldades:
        print("Dificuldade inválida.")
        return

    dificuldade_escolhida = dificuldades[opcao_dificuldade]

    encontrados = 0

    for desafio in desafios:
        if (desafio["conteudo"] == conteudo_escolhido
                and desafio["dificuldade"] == dificuldade_escolhida):

            encontrados += 1
            jogar_desafio(desafio)

    if encontrados == 0:
        print()
        print("Ainda não temos desafios nessa categoria.")


iniciar_jogo()
