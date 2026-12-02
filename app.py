
from flask import Flask, jsonify, request, send_from_directory, session
from algoritmo.desafios import desafios
from algoritmo.verificacao import verificar_resposta
import random
import os
import secrets


# CONFIGURAÇÃO DO FLASK

app = Flask(__name__, static_folder="interface")

app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)


# CARREGAR A INTERFACE

@app.route("/")
def inicio():
    return send_from_directory("interface", "index.html")


@app.route("/<path:arquivo>")
def arquivos_interface(arquivo):
    return send_from_directory("interface", arquivo)


# BUSCAR DESAFIO PELO ID

def buscar_desafio(id_desafio):

    for desafio in desafios:

        if desafio["id"] == id_desafio:
            return desafio

    return None


# EMBARALHAR AS PEÇAS

def embaralhar_pecas(desafio):

    ordem = list(range(len(desafio["pecas"])))

    random.shuffle(ordem)

    while ordem in desafio["respostas_validas"]:
        random.shuffle(ordem)

    pecas = []

    for indice in ordem:

        pecas.append({
            "indice": indice,
            "codigo": desafio["pecas"][indice]
        })

    return pecas


# PREPARAR DESAFIO PARA A INTERFACE

def preparar_desafio(desafio):

    return {
        "id": desafio["id"],
        "titulo": desafio["titulo"],
        "enunciado": desafio["enunciado"],
        "conteudo": desafio["conteudo"],
        "dificuldade": desafio["dificuldade"],
        "pecas": embaralhar_pecas(desafio),
        "max_tentativas": desafio["max_tentativas"],
        "questao_atual": session["posicao"] + 1,
        "total_questoes": len(session["questoes"]),
        "pontuacao": session["pontuacao"]
    }


# INICIAR UMA CATEGORIA

@app.route("/api/desafio")
def iniciar_desafio():

    conteudo = request.args.get("conteudo")
    dificuldade = request.args.get("dificuldade")

    encontrados = []

    for desafio in desafios:

        if (
            desafio["conteudo"] == conteudo
            and desafio["dificuldade"] == dificuldade
        ):

            encontrados.append(desafio["id"])

    if len(encontrados) == 0:

        return jsonify({
            "erro": "Nenhum desafio encontrado."
        }), 404

    random.shuffle(encontrados)

    session["questoes"] = encontrados
    session["posicao"] = 0
    session["tentativas"] = 0
    session["total_tentativas"] = 0
    session["pontuacao"] = 0
    session["acertos"] = 0
    session["finalizado"] = False

    desafio = buscar_desafio(encontrados[0])

    return jsonify(preparar_desafio(desafio))


# VERIFICAR A RESPOSTA DO ALUNO

@app.route("/api/verificar", methods=["POST"])
def verificar():

    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):

        return jsonify({
            "erro": "Dados inválidos."
        }), 400

    if "questoes" not in session:

        return jsonify({
            "erro": "Inicie um desafio primeiro."
        }), 400

    if session["finalizado"]:

        return jsonify({
            "erro": "Este desafio já foi finalizado."
        }), 400

    id_desafio = dados.get("id")
    ordem_aluno = dados.get("ordem")

    id_atual = session["questoes"][session["posicao"]]

    if type(id_desafio) != int or id_desafio != id_atual:

        return jsonify({
            "erro": "Desafio inválido."
        }), 400

    desafio = buscar_desafio(id_atual)

    if not isinstance(ordem_aluno, list):

        return jsonify({
            "erro": "A resposta precisa ser uma lista."
        }), 400

    for indice in ordem_aluno:

        if type(indice) != int:

            return jsonify({
                "erro": "As peças precisam ter índices inteiros."
            }), 400

    ordem_esperada = list(range(len(desafio["pecas"])))

    if sorted(ordem_aluno) != ordem_esperada:

        return jsonify({
            "erro": "Organize todas as peças sem repetições."
        }), 400

    # REGISTRAR TENTATIVA

    session["tentativas"] += 1
    session["total_tentativas"] += 1

    acertou = verificar_resposta(
        ordem_aluno,
        desafio["respostas_validas"]
    )

    restantes = (
        desafio["max_tentativas"]
        - session["tentativas"]
    )

    pontos = 0

    # RESPOSTA CORRETA

    if acertou:

        pontos = restantes + 1

        session["pontuacao"] += pontos
        session["acertos"] += 1
        session["finalizado"] = True

    # TENTATIVAS ESGOTADAS

    elif restantes == 0:

        session["finalizado"] = True

    resultado = {
        "acertou": acertou,
        "restantes": restantes,
        "finalizado": session["finalizado"],
        "pontos": pontos,
        "pontuacao": session["pontuacao"],
        "questao_atual": session["posicao"] + 1,
        "total_questoes": len(session["questoes"]),
        "ultima_questao": (
            session["posicao"] + 1 == len(session["questoes"])
        )
    }

    if acertou:

        resultado["mensagem"] = (
            "Parabéns! Você acertou e ganhou "
            + str(pontos)
            + " ponto(s)!"
        )

    elif restantes > 0:

        resultado["mensagem"] = (
            "Resposta incorreta. Tente novamente!"
        )

    else:

        resultado["mensagem"] = (
            "Suas tentativas acabaram!"
        )

        resultado["explicacao"] = desafio["explicacao"]

        resposta = []

        for indice in desafio["respostas_validas"][0]:

            resposta.append(desafio["pecas"][indice])

        resultado["resposta"] = resposta

    return jsonify(resultado)


# AVANÇAR PARA O PRÓXIMO DESAFIO

@app.route("/api/proximo", methods=["POST"])
def proximo_desafio():

    if "questoes" not in session:

        return jsonify({
            "erro": "Nenhuma categoria iniciada."
        }), 400

    if not session["finalizado"]:

        return jsonify({
            "erro": "Finalize o desafio atual primeiro."
        }), 400

    if session["posicao"] + 1 >= len(session["questoes"]):

        return jsonify({
            "categoria_finalizada": True
        })

    session["posicao"] += 1
    session["tentativas"] = 0
    session["finalizado"] = False

    id_desafio = session["questoes"][session["posicao"]]

    desafio = buscar_desafio(id_desafio)

    return jsonify(preparar_desafio(desafio))


# RESULTADO FINAL DA CATEGORIA

@app.route("/api/resultado")
def resultado_final():

    if "questoes" not in session:

        return jsonify({
            "erro": "Nenhuma categoria iniciada."
        }), 400

    total_questoes = len(session["questoes"])

    if (
        session["posicao"] + 1 != total_questoes
        or not session["finalizado"]
    ):

        return jsonify({
            "erro": "Finalize todas as questões primeiro."
        }), 400

    pontuacao_maxima = total_questoes * 3

    percentual = (
        session["pontuacao"] / pontuacao_maxima
    ) * 100

    return jsonify({
        "total_questoes": total_questoes,
        "acertos": session["acertos"],
        "erros": total_questoes - session["acertos"],
        "total_tentativas": session["total_tentativas"],
        "pontuacao": session["pontuacao"],
        "pontuacao_maxima": pontuacao_maxima,
        "percentual": round(percentual, 1)
    })


# INICIAR O SERVIDOR

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )