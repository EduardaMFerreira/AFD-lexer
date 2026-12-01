"""Gera testes/entradas/<ID>.txt e testes/esperadas/<ID>.txt a partir do Documento 1.
Rodar uma vez (ou de novo, se algum caso mudar): python testes/gerar_casos.py"""
import os

CASOS = [
    ("T01", "se (x1 >= 10) { retorne x1 ; }",
     "RESERVADA(se) DELIM(() ID(x1) OP(>=) NUM(10) DELIM()) DELIM({) RESERVADA(retorne) ID(x1) DELIM(;) DELIM(})"),
    ("T02", "senao2=x!=3", "ID(senao2) OP(=) ID(x) OP(!=) NUM(3)"),
    ("T03", "enquanto(a<b)a=a+1;",
     "RESERVADA(enquanto) DELIM(() ID(a) OP(<) ID(b) DELIM()) ID(a) OP(=) ID(a) OP(+) NUM(1) DELIM(;)"),
    ("T04", "12abc", "NUM(12) ID(abc)"),
    ("T05", "x = 3 # 2", "ID(x) OP(=) NUM(3) → erro léxico: caractere '#' na posição 7"),
    ("V01", "minha_variavel", "ID(minha_variavel)"),
    ("V02", "se1 sena enquant ret", "ID(se1) ID(sena) ID(enquant) ID(ret)"),
    ("V03", "x_ = 12345", "ID(x_) OP(=) NUM(12345)"),
    ("V04", "a+b-c*d/e", "ID(a) OP(+) ID(b) OP(-) ID(c) OP(*) ID(d) OP(/) ID(e)"),
    ("V05", "a==b!=c<=d>=e<f>g",
     "ID(a) OP(==) ID(b) OP(!=) ID(c) OP(<=) ID(d) OP(>=) ID(e) OP(<) ID(f) OP(>) ID(g)"),
    ("V06", "a===b", "ID(a) OP(==) OP(=) ID(b)"),
    ("V07", "> =", "OP(>) OP(=)"),
    ("V08", "", "(nenhum token)"),
    ("V09", "senao senaoo senao_", "RESERVADA(senao) ID(senaoo) ID(senao_)"),
    ("V10", "se(a){}", "RESERVADA(se) DELIM(() ID(a) DELIM()) DELIM({) DELIM(})"),
    ("E01", "@", "erro léxico: caractere '@' na posição 1"),
    ("E02", "a $ b", "ID(a) → erro léxico: caractere '$' na posição 3"),
    ("E03", "x=1#", "ID(x) OP(=) NUM(1) → erro léxico: caractere '#' na posição 4"),
    ("E04", "Var", "erro léxico: caractere 'V' na posição 1"),
    ("E05", "soma + Total", "ID(soma) OP(+) → erro léxico: caractere 'T' na posição 8"),
    ("E06", "!x", "erro léxico: caractere '!' na posição 1"),
    ("E07", "a!b", "ID(a) → erro léxico: caractere '!' na posição 2"),
    ("E08", "_temp", "erro léxico: caractere '_' na posição 1"),
    ("E09", "x = 5 !", "ID(x) OP(=) NUM(5) → erro léxico: caractere '!' na posição 7"),
    ("E10", "retorne x ?", "RESERVADA(retorne) ID(x) → erro léxico: caractere '?' na posição 11"),
]

if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    for ident, entrada, esperado in CASOS:
        with open(os.path.join(base, "entradas", ident + ".txt"), "w", encoding="utf-8") as f:
            f.write(entrada + "\n")
        with open(os.path.join(base, "esperadas", ident + ".txt"), "w", encoding="utf-8") as f:
            f.write(esperado + "\n")
    print(len(CASOS), "casos gerados em entradas/ e esperadas/")
