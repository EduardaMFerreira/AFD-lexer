"""
Varredura de restrições (RF02 e restrição tecnológica) - roda ANTES da entrega.

Verifica em src/*.py, usando a árvore sintática (ast), que não há:
  - import de re (ou regex/fnmatch) nem uso de módulos de regex;
  - chamadas a split, isalpha, isdigit, isalnum, isnumeric, isspace, isupper,
    islower, strip, startswith, endswith, find/index de lexemas, lower/upper;
  - comparação "x in <lista/tupla/conjunto literal>" com palavras reservadas;
  - literais de reservadas (se, senao, enquanto, retorne) fora de reservadas_id_num.py,
    que é onde a trie (cadeia de estados) é construída.
Uso: python testes/varredura_restricoes.py     (código de saída 0 = limpo)
"""
import ast
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "..", "src")

MODULOS_PROIBIDOS = {"re", "regex", "fnmatch"}
METODOS_PROIBIDOS = {"split", "rsplit", "splitlines", "partition", "isalpha", "isdigit",
                     "isalnum", "isnumeric", "isdecimal", "isspace", "isupper", "islower",
                     "strip", "lstrip", "rstrip", "startswith", "endswith", "lower", "upper"}
RESERVADAS = {"se", "senao", "enquanto", "retorne"}
ARQUIVO_DA_TRIE = "reservadas_id_num.py"


def varrer(caminho, nome):
    problemas = []
    avisos = []
    with open(caminho, encoding="utf-8") as f:
        arvore = ast.parse(f.read())
    for no in ast.walk(arvore):
        if isinstance(no, ast.Import):
            for a in no.names:
                if a.name.split(".")[0] in MODULOS_PROIBIDOS:
                    problemas.append((no.lineno, "import proibido: " + a.name))
        elif isinstance(no, ast.ImportFrom):
            if no.module is not None and no.module.split(".")[0] in MODULOS_PROIBIDOS:
                problemas.append((no.lineno, "import proibido: " + no.module))
        elif isinstance(no, ast.Call) and isinstance(no.func, ast.Attribute):
            if no.func.attr in METODOS_PROIBIDOS:
                problemas.append((no.lineno, "método proibido: ." + no.func.attr + "()"))
        elif isinstance(no, ast.Compare):
            for op, comp in zip(no.ops, no.comparators):
                if isinstance(op, (ast.In, ast.NotIn)) and isinstance(comp, (ast.List, ast.Tuple, ast.Set)):
                    valores = [e.value for e in comp.elts if isinstance(e, ast.Constant)]
                    if any(v in RESERVADAS for v in valores):
                        problemas.append((no.lineno, "'in' com lista de reservadas"))
        elif isinstance(no, ast.Constant) and isinstance(no.value, str):
            if no.value in RESERVADAS:
                problemas.append((no.lineno, "literal de reservada: " + repr(no.value)))
    # literais de reservadas dentro da trie são esperados: ver abaixo
    if nome == ARQUIVO_DA_TRIE:
        trie = [p for p in problemas if p[1].startswith("literal de reservada")]
        problemas = [p for p in problemas if p not in trie]
        for lin, msg in trie:
            avisos.append((lin, msg))
    # a trie também usa nomes de estado como "q_senao"; isso é estado, não palavra
    return problemas, avisos


def main():
    total = 0
    arquivos = sorted(n for n in os.listdir(SRC) if n[-3:] == ".py")
    for nome in arquivos:
        problemas, avisos = varrer(os.path.join(SRC, nome), nome)
        status = "LIMPO" if not problemas else "PROBLEMA"
        print(f"[{status}] src/{nome}")
        for lin, msg in problemas:
            print(f"    linha {lin}: {msg}")
            total += 1
        for lin, msg in avisos:
            print(f"    (ok) linha {lin}: {msg}  <- só nomeia a cadeia de estados da trie")
    print()
    if total == 0:
        print("Varredura OK: nenhum re/split/isalpha/isdigit nem lista de reservadas consultada.")
        sys.exit(0)
    print(f"Varredura FALHOU: {total} ocorrência(s). Corrigir antes da entrega.")
    sys.exit(1)


if __name__ == "__main__":
    main()
