"""
Executor dos testes - Tema 16.

Lê testes/entradas/<ID>.txt e testes/esperadas/<ID>.txt, roda o lexer
(processar de src/lexer.py) e mostra, para cada caso: entrada, saída esperada,
saída obtida e se bateu. Termina com código 0 se todos passaram, 1 se não.

Uso:  python testes/executar_testes.py            (tabela completa)
      python testes/executar_testes.py --resumo   (só uma linha por caso)
      python testes/executar_testes.py --caminhos (inclui caminho de estados)
"""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE, "..", "src"))

from lexer import construir_afd, processar  # noqa: E402


def ler_arquivo(caminho):
    """Lê o arquivo e remove UM '\\n' final (sem strip, para preservar espaços)."""
    with open(caminho, encoding="utf-8") as f:
        texto = f.read()
    if len(texto) > 0 and texto[-1] == "\n":
        texto = texto[:-1]
    return texto


def listar_ids():
    nomes = sorted(os.listdir(os.path.join(BASE, "entradas")))
    ids = [n[:-4] for n in nomes if n[-4:] == ".txt"]
    ordem = {"T": 0, "V": 1, "E": 2}   # obrigatórios, válidos do grupo, erros
    return sorted(ids, key=lambda i: (ordem.get(i[0], 3), i))


def main():
    resumo = "--resumo" in sys.argv
    caminhos = "--caminhos" in sys.argv
    construir_afd()

    ids = listar_ids()
    aprovados = 0
    reprovados = []

    if not resumo:
        print("=" * 72)
        print("TESTES DO ANALISADOR LÉXICO (AFD)  -  Tema 16")
        print("=" * 72)

    for ident in ids:
        entrada = ler_arquivo(os.path.join(BASE, "entradas", ident + ".txt"))
        esperado = ler_arquivo(os.path.join(BASE, "esperadas", ident + ".txt"))
        saida_completa = processar(entrada)
        quebra = saida_completa.find("\n")
        obtido = saida_completa if quebra < 0 else saida_completa[:quebra]
        bateu = obtido == esperado
        if bateu:
            aprovados += 1
        else:
            reprovados.append(ident)

        status = "OK   " if bateu else "FALHA"
        if resumo:
            print(status, ident, repr(entrada))
            continue
        print()
        print(f"[{status}] {ident}")
        print("  Entrada : " + repr(entrada))
        print("  Esperado: " + esperado)
        print("  Obtido  : " + obtido)
        if caminhos and "\n" in saida_completa:
            print(saida_completa[saida_completa.find("\n") + 1:])

    total = len(ids)
    print()
    print("=" * 72)
    print(f"RESULTADO: {aprovados}/{total} casos passaram", end="")
    if reprovados:
        print("  |  falharam: " + ", ".join(reprovados))
    else:
        print("  |  todos bateram")
    print("=" * 72)
    sys.exit(0 if not reprovados else 1)


if __name__ == "__main__":
    main()
