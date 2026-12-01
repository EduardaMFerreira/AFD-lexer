## 6. Testes e Resultados

Os 25 casos ficam em `testes/entradas/` (um arquivo por caso) com a saída esperada correspondente em `testes/esperadas/`. O script `testes/executar_testes.py` roda cada entrada pelo analisador, compara a primeira linha da saída com a esperada e imprime esperado, obtido e o veredito. Os casos T01–T05 são os do enunciado, V01–V10 são do grupo sem erro léxico e E01–E10 são do grupo com erro léxico. As saídas esperadas vêm do Documento 1.

| Caso | Entrada | Saída obtida | Resultado |
|---|---|---|---|
| T01 | `se (x1 >= 10) { retorne x1 ; }` | RESERVADA(se) DELIM(() ID(x1) OP(>=) NUM(10) DELIM()) DELIM({) RESERVADA(retorne) ID(x1) DELIM(;) DELIM(}) | passou |
| T02 | `senao2=x!=3` | ID(senao2) OP(=) ID(x) OP(!=) NUM(3) | passou |
| T03 | `enquanto(a<b)a=a+1;` | RESERVADA(enquanto) DELIM(() ID(a) OP(<) ID(b) DELIM()) ID(a) OP(=) ID(a) OP(+) NUM(1) DELIM(;) | passou |
| T04 | `12abc` | NUM(12) ID(abc) | passou |
| T05 | `x = 3 # 2` | ID(x) OP(=) NUM(3) → erro léxico: caractere '#' na posição 7 | passou |
| V01 | `minha_variavel` | ID(minha_variavel) | passou |
| V02 | `se1 sena enquant ret` | ID(se1) ID(sena) ID(enquant) ID(ret) | passou |
| V03 | `x_ = 12345` | ID(x_) OP(=) NUM(12345) | passou |
| V04 | `a+b-c*d/e` | ID(a) OP(+) ID(b) OP(-) ID(c) OP(*) ID(d) OP(/) ID(e) | passou |
| V05 | `a==b!=c<=d>=e<f>g` | ID(a) OP(==) ID(b) OP(!=) ID(c) OP(<=) ID(d) OP(>=) ID(e) OP(<) ID(f) OP(>) ID(g) | passou |
| V06 | `a===b` | ID(a) OP(==) OP(=) ID(b) | passou |
| V07 | `> =` | OP(>) OP(=) | passou |
| V08 | (linha vazia) | (nenhum token) | passou |
| V09 | `senao senaoo senao_` | RESERVADA(senao) ID(senaoo) ID(senao_) | passou |
| V10 | `se(a){}` | RESERVADA(se) DELIM(() ID(a) DELIM()) DELIM({) DELIM(}) | passou |
| E01 | `@` | erro léxico: caractere '@' na posição 1 | passou |
| E02 | `a $ b` | ID(a) → erro léxico: caractere '$' na posição 3 | passou |
| E03 | `x=1#` | ID(x) OP(=) NUM(1) → erro léxico: caractere '#' na posição 4 | passou |
| E04 | `Var` | erro léxico: caractere 'V' na posição 1 | passou |
| E05 | `soma + Total` | ID(soma) OP(+) → erro léxico: caractere 'T' na posição 8 | passou |
| E06 | `!x` | erro léxico: caractere '!' na posição 1 | passou |
| E07 | `a!b` | ID(a) → erro léxico: caractere '!' na posição 2 | passou |
| E08 | `_temp` | erro léxico: caractere '_' na posição 1 | passou |
| E09 | `x = 5 !` | ID(x) OP(=) NUM(5) → erro léxico: caractere '!' na posição 7 | passou |
| E10 | `retorne x ?` | RESERVADA(retorne) ID(x) → erro léxico: caractere '?' na posição 11 | passou |

**Resultado: 25/25 casos passaram.**

Além da tabela, foram feitas três verificações:

1. `python src/lexer.py --verificar` confere a estrutura do AFD: 29 estados, 26 finais (4 RESERVADA, 17 ID, 1 NUM, 3 OP, 1 DELIM), `q0`, `q_excl` e `q_erro` não finais, e todo símbolo de δ dentro de Σ.
2. `python testes/varredura_restricoes.py` analisa a árvore sintática de `src/` e confirma que não há `re`, `split`, `isalpha`, `isdigit` nem comparação com lista de reservadas. Os únicos literais `senao`, `enquanto` e `retorne` estão em `reservadas_id_num.py`, apenas para nomear os estados da cadeia (trie) que o autômato percorre.
3. Um teste cruzado com 200 mil linhas aleatórias (letras, dígitos, `_`, operadores, delimitadores, símbolos proibidos e as próprias reservadas e seus prefixos) comparou o analisador com um tokenizador independente escrito à parte, só para validação. Não houve nenhuma divergência. Esse teste não faz parte da entrega.
