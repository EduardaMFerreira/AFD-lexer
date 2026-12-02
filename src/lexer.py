"""
Analisador Léxico (AFD) - Tema 16
Linguagens Formais e Autômatos 2026.2 - Prof. Dr. Leonardo Angelo

PONTO DE ENTRADA E MONTAGEM:
"""

import sys

from afd import TRANSICOES, adicionar, ESPACO, verificar_afd
from reservadas_id_num import montar_reservadas_id_num
from op_delim import montar_op_delim
from analisador import analisar_linha
from saida import formatar_saida


def construir_afd():
    # Monta a tabela δ chamando o preenchimento de cada integrante.
    TRANSICOES.clear()
    montar_reservadas_id_num()
    montar_op_delim()
    adicionar("q0", ESPACO, "q0")


def processar(linha):
    # Analisa uma linha e devolve o texto de saída. Usado também pelos testes.
    tokens, erro = analisar_linha(linha)
    return formatar_saida(tokens, erro)


def main():
    construir_afd()
    if len(sys.argv) > 1 and sys.argv[1] == "--verificar":
        verificar_afd()
        return
    if len(sys.argv) > 1:
        linha = sys.argv[1]
    else:
        linha = input("Digite a linha: ")
    print(processar(linha))


if __name__ == "__main__":
    main()
