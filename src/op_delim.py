
"""
OP e DELIM  -  RESPONSÁVEL: INTEGRANTE 3 - Daniela

Preencher a tabela δ com as transições de operadores (1 e 2 caracteres)
e delimitadores. Use SEMPRE adicionar(estado, simbolos, destino) de afd.py.
"""

from afd import adicionar


def montar_op_delim():
    """
    Saídas de q0:   + - * /   -> q_op
                    = < >     -> q_op1
                    !         -> q_excl
                    ( ) { } ; -> q_delim

    Demais:         q_op1  --=--> q_op2      (==, <=, >=)
                    q_excl --=--> q_op2      (!=)
                    q_op, q_op2, q_delim: nenhuma transição

    Lembrete: q_excl NÃO é final. '!' sozinho gera erro léxico (a!b, !x).
    """

    # Operadores simples
    adicionar("q0", "+-*/", "q_op")

    # Operadores que podem formar operadores compostos
    adicionar("q0", "=<>", "q_op1")
    adicionar("q0", "!", "q_excl")

    # Delimitadores
    adicionar("q0", "(){};", "q_delim")

    # Operadores compostos
    adicionar("q_op1", "=", "q_op2")
    adicionar("q_excl", "=", "q_op2")

