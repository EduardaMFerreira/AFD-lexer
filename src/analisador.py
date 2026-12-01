"""
ANALISADOR DA LINHA  -  RESPONSÁVEL: INTEGRANTE 4

Percorre a linha inteira: ignora espaços, chama o motor (motor.ler_lexema)
para cada lexema e para no primeiro erro léxico.
"""

from afd import ESPACO
from motor import ler_lexema


def analisar_linha(linha):
    tokens = []
    erro = None
    i = 0
    tamanho = len(linha)

    while i < tamanho:
        caractere = linha[i]

        if caractere in ESPACO:      # RF06: espaço é laço em q0, sem token
            i += 1
            continue

        resultado = ler_lexema(linha, i)

        if resultado is None:        # RF07/RF08: erro, posição a partir de 1, para aqui
            erro = (caractere, i + 1)
            break

        tokens.append(resultado)
        i += max(len(resultado[1]), 1)

    return tokens, erro