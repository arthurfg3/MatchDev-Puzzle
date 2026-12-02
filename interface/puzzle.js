
const telaInicial = document.querySelector(".inicio");
const telaConteudos = document.getElementById("conteudos");
const telaDificuldades = document.getElementById("dificuldades");
const telaDesafio = document.getElementById("desafio");
const telaResultado = document.getElementById("resultado-final");

const areaPecas = document.getElementById("pecas-desafio");
const botaoVerificar = document.getElementById("verificar");
const botaoProximo = document.getElementById("proximo");
const resultado = document.getElementById("resultado");

let conteudoEscolhido = "";
let dificuldadeEscolhida = "";
let desafioAtual = null;
let pecaArrastada = null;
let finalizado = false;
let ultimaQuestao = false;
let ocupado = false;


// CONTROLAR AS TELAS

function mostrarTela(tela) {

    const telas = [
        telaInicial,
        telaConteudos,
        telaDificuldades,
        telaDesafio,
        telaResultado
    ];

    telas.forEach(function (item) {
        item.classList.add("escondido");
    });

    tela.classList.remove("escondido");

}


// MENU INICIAL

document.getElementById("comecar").addEventListener("click", function () {

    mostrarTela(telaConteudos);

});


// ESCOLHER CONTEÚDO

document.querySelectorAll("[data-conteudo]").forEach(function (cartao) {

    cartao.addEventListener("click", function () {

        conteudoEscolhido = cartao.dataset.conteudo;

        document.getElementById("conteudo-selecionado").textContent =
            "Conteúdo selecionado: " + conteudoEscolhido;

        mostrarTela(telaDificuldades);

    });

});


// ESCOLHER DIFICULDADE

document.querySelectorAll("[data-dificuldade]").forEach(function (cartao) {

    cartao.addEventListener("click", function () {

        dificuldadeEscolhida = cartao.dataset.dificuldade;

        iniciarCategoria();

    });

});


// BOTÕES DE VOLTAR

document.getElementById("voltar-inicio").addEventListener("click", function () {

    mostrarTela(telaInicial);

});

document.getElementById("voltar-conteudos").addEventListener("click", function () {

    mostrarTela(telaConteudos);

});

document.getElementById("voltar-dificuldades").addEventListener("click", function () {

    if (!ocupado) {
        mostrarTela(telaDificuldades);
    }

});

document.getElementById("menu-principal").addEventListener("click", function () {

    mostrarTela(telaInicial);

});


// INICIAR UMA CATEGORIA

async function iniciarCategoria() {

    if (ocupado) {
        return;
    }

    ocupado = true;

    mostrarTela(telaDesafio);

    areaPecas.innerHTML = "";

    resultado.textContent = "Carregando desafios...";
    resultado.style.color = "";

    botaoVerificar.disabled = true;
    botaoProximo.classList.add("escondido");

    desafioAtual = null;

    document.getElementById("titulo-desafio").textContent = "Carregando...";
    document.getElementById("enunciado-desafio").textContent = "";
    document.getElementById("tentativas").textContent = "";
    document.getElementById("contador-questoes").textContent = "";
    document.getElementById("pontuacao-atual").textContent = "⭐ Pontuação: 0";
    document.getElementById("progresso").style.width = "0%";

    try {

        const endereco = "/api/desafio?conteudo=" +
            encodeURIComponent(conteudoEscolhido) +
            "&dificuldade=" +
            encodeURIComponent(dificuldadeEscolhida);

        const resposta = await fetch(endereco, {
            cache: "no-store"
        });

        const dados = await resposta.json();

        if (!resposta.ok) {

            resultado.textContent = dados.erro;
            return;

        }

        carregarDesafio(dados);

    } catch (erro) {

        resultado.textContent =
            "Não foi possível conectar ao servidor Python.";

    } finally {

        ocupado = false;

    }

}


// CARREGAR UM DESAFIO

function carregarDesafio(dados) {

    desafioAtual = dados;

    finalizado = false;
    ultimaQuestao = false;
    pecaArrastada = null;

    areaPecas.innerHTML = "";

    resultado.textContent = "";
    resultado.style.color = "";

    botaoProximo.classList.add("escondido");
    botaoProximo.disabled = false;

    document.getElementById("titulo-desafio").textContent =
        dados.titulo;

    document.getElementById("enunciado-desafio").textContent =
        dados.enunciado;

    document.getElementById("tentativas").textContent =
        "Tentativa 1 de " + dados.max_tentativas;

    document.getElementById("contador-questoes").textContent =
        "Questão " + dados.questao_atual +
        " de " + dados.total_questoes;

    atualizarPontuacao(dados.pontuacao);

    atualizarProgresso(
        dados.questao_atual - 1,
        dados.total_questoes
    );

    dados.pecas.forEach(function (peca) {

        criarPeca(peca);

    });

    botaoVerificar.disabled = false;

}


// ATUALIZAR PONTUAÇÃO

function atualizarPontuacao(pontuacao) {

    document.getElementById("pontuacao-atual").textContent =
        "⭐ Pontuação: " + pontuacao;

}


// ATUALIZAR BARRA DE PROGRESSO

function atualizarProgresso(concluidas, total) {

    const percentual = (concluidas / total) * 100;

    document.getElementById("progresso").style.width =
        percentual + "%";

}


// CRIAR AS PEÇAS

function criarPeca(peca) {

    const elemento = document.createElement("div");

    elemento.className = "peca";
    elemento.textContent = peca.codigo;
    elemento.dataset.indice = peca.indice;
    elemento.draggable = true;


    // INICIAR ARRASTE

    elemento.addEventListener("dragstart", function (evento) {

        if (finalizado || ocupado) {

            evento.preventDefault();
            return;

        }

        pecaArrastada = elemento;

        elemento.classList.add("arrastando");

        evento.dataTransfer.setData(
            "text/plain",
            peca.indice
        );

    });


    // FINALIZAR ARRASTE

    elemento.addEventListener("dragend", function () {

        elemento.classList.remove("arrastando");

        pecaArrastada = null;

    });


    // PERMITIR MOVIMENTAÇÃO

    elemento.addEventListener("dragover", function (evento) {

        evento.preventDefault();

    });


    // REORGANIZAR AS PEÇAS

    elemento.addEventListener("drop", function (evento) {

        evento.preventDefault();

        if (finalizado || ocupado) {
            return;
        }

        if (pecaArrastada && pecaArrastada !== elemento) {

            const posicao = elemento.getBoundingClientRect();

            const metade = posicao.top + posicao.height / 2;

            if (evento.clientY < metade) {

                areaPecas.insertBefore(
                    pecaArrastada,
                    elemento
                );

            } else {

                areaPecas.insertBefore(
                    pecaArrastada,
                    elemento.nextSibling
                );

            }

        }

    });

    areaPecas.appendChild(elemento);

}


// VERIFICAR RESPOSTA

botaoVerificar.addEventListener("click", async function () {

    if (finalizado || !desafioAtual || ocupado) {
        return;
    }

    ocupado = true;

    botaoVerificar.disabled = true;

    const ordemAluno = [];

    const pecas = areaPecas.querySelectorAll(".peca");

    pecas.forEach(function (peca) {

        ordemAluno.push(Number(peca.dataset.indice));

    });

    try {

        const resposta = await fetch("/api/verificar", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({

                id: desafioAtual.id,
                ordem: ordemAluno

            })

        });

        const dados = await resposta.json();

        if (!resposta.ok) {

            resultado.textContent = dados.erro;
            return;

        }

        resultado.textContent = dados.mensagem;

        atualizarPontuacao(dados.pontuacao);


        // RESPOSTA CORRETA

        if (dados.acertou) {

            resultado.style.color = "#22c55e";

            document.getElementById("tentativas").textContent =
                "Desafio concluído!";

        } else {

            resultado.style.color = "#ef4444";


            // AINDA POSSUI TENTATIVAS

            if (dados.restantes > 0) {

                const tentativaAtual =
                    desafioAtual.max_tentativas -
                    dados.restantes + 1;

                document.getElementById("tentativas").textContent =
                    "Tentativa " + tentativaAtual +
                    " de " + desafioAtual.max_tentativas;

            } else {


                // TENTATIVAS ESGOTADAS

                document.getElementById("tentativas").textContent =
                    "Tentativas encerradas.";

                resultado.textContent +=
                    "\n\nJUSTIFICATIVA:\n" +
                    dados.explicacao +
                    "\n\nRESPOSTA CORRETA:\n" +
                    dados.resposta.join("\n");

            }

        }


        // FINALIZAR QUESTÃO

        finalizado = dados.finalizado;

        ultimaQuestao = dados.ultima_questao;

        if (finalizado) {

            pecas.forEach(function (peca) {

                peca.draggable = false;

            });

            atualizarProgresso(
                dados.questao_atual,
                dados.total_questoes
            );

            if (ultimaQuestao) {

                botaoProximo.textContent = "Ver resultado final";

            } else {

                botaoProximo.textContent = "Próxima questão";

            }

            botaoProximo.classList.remove("escondido");

        }

    } catch (erro) {

        resultado.textContent =
            "Erro ao enviar a resposta ao servidor.";

    } finally {

        ocupado = false;

        botaoVerificar.disabled = finalizado;

    }

});


// AVANÇAR PARA A PRÓXIMA QUESTÃO

botaoProximo.addEventListener("click", async function () {

    if (!finalizado || ocupado) {
        return;
    }

    ocupado = true;

    botaoProximo.disabled = true;

    try {

        if (ultimaQuestao) {

            await mostrarResultadoFinal();

        } else {

            const resposta = await fetch("/api/proximo", {

                method: "POST"

            });

            const dados = await resposta.json();

            if (!resposta.ok) {

                resultado.textContent = dados.erro;
                return;

            }

            carregarDesafio(dados);

        }

    } catch (erro) {

        resultado.textContent =
            "Não foi possível avançar. Tente novamente.";

    } finally {

        ocupado = false;

        botaoProximo.disabled = false;

    }

});


// MOSTRAR RESULTADO FINAL

async function mostrarResultadoFinal() {

    const resposta = await fetch("/api/resultado", {

        cache: "no-store"

    });

    const dados = await resposta.json();

    if (!resposta.ok) {

        resultado.textContent = dados.erro;
        return;

    }

    document.getElementById("categoria-final").textContent =
        conteudoEscolhido + " | " + dificuldadeEscolhida;

    document.getElementById("pontuacao-final").textContent =
        dados.pontuacao + " / " + dados.pontuacao_maxima;

    document.getElementById("total-acertos").textContent =
        dados.acertos + "/" + dados.total_questoes;

    document.getElementById("total-tentativas").textContent =
        dados.total_tentativas;

    document.getElementById("percentual-final").textContent =
        dados.percentual.toLocaleString("pt-BR") + "%";

    const mensagem = document.getElementById("mensagem-final");

    if (dados.percentual >= 80) {

        mensagem.textContent =
            "Excelente desempenho! Continue praticando.";

        mensagem.style.color = "#22c55e";

    } else if (dados.percentual >= 50) {

        mensagem.textContent =
            "Bom trabalho! Continue praticando para melhorar.";

        mensagem.style.color = "#F97316";

    } else {

        mensagem.textContent =
            "Continue tentando! Cada desafio é uma oportunidade de aprender.";

        mensagem.style.color = "#F97316";

    }

    mostrarTela(telaResultado);

}


// JOGAR NOVAMENTE

document.getElementById("reiniciar").addEventListener("click", function () {

    iniciarCategoria();

});
