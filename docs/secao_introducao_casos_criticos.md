# Introdução e Casos Críticos  (Integrante 3 - Daniela Gomes)

TODO: introdução (papel do analisador léxico num compilador) e casos críticos com o caminho
de estados: senao2, se1, sena, 12abc, a!b, _temp. Base: Documento 2 (seção 6).
Também revisar docs/diagrama.png contra a tabela δ.


## Introdução

A análise léxica é a primeira etapa de um compilador, responsável por
identificar e classificar as sequências de caracteres do código-fonte
em unidades chamadas tokens. Esses tokens são utilizados pelas etapas
posteriores da compilação, como a análise sintática.

Este trabalho tem como objetivo desenvolver um analisador léxico para
uma minilinguagem utilizando um Autômato Finito Determinístico (AFD),
implementado em Python. O autômato reconhece cinco categorias de
tokens: palavras reservadas (RESERVADA), identificadores (ID),
números (NUM), operadores (OP) e delimitadores (DELIM).

O reconhecimento é realizado por meio da função de transição do
autômato, sem utilizar expressões regulares ou comparações posteriores
com listas de palavras reservadas. O analisador também deve identificar
erros léxicos, informar suas posições e apresentar o caminho de estados
percorrido para cada token reconhecido.

## Regra do Maior Prefixo (Maximal Munch)

A regra do maior prefixo determina que o analisador deve reconhecer
o maior lexema válido possível a partir da posição atual da entrada.

O motor inicia no estado q0 e percorre o autômato conforme os
caracteres da entrada, armazenando o último estado final alcançado,
a posição correspondente e o caminho de estados até ele.

Quando a próxima transição leva ao estado poço q_erro ou quando
a entrada termina, o motor retorna o token correspondente ao último
estado final registrado. Caso nenhum estado final tenha sido
alcançado, retorna None, indicando que não existe um prefixo válido.

O módulo analisador.py é responsável por continuar o reconhecimento
dos demais tokens, ignorar espaços e reportar erros léxicos.

Essa estratégia permite distinguir palavras reservadas de
identificadores e reconhecer corretamente operadores compostos.

## Casos Críticos

### Caso 1 - senao2

Caminho de estados:

`q0 → q_s → q_se → q_sen → q_sena → q_senao → q_id`

Ao reconhecer a sequência senao, o autômato alcança o estado
q_senao, correspondente a uma palavra reservada. Entretanto,
a leitura do dígito 2 provoca uma transição para q_id.

Pela regra do maior prefixo, toda a sequência é reconhecida
como um único identificador.

**Resultado:** ID(senao2)

### Caso 2 - se1

Caminho de estados:

`q0 → q_s → q_se → q_id`

Embora o estado q_se reconheça a palavra reservada se,
a leitura do dígito 1 conduz o autômato ao estado q_id.

**Resultado:** ID(se1)

### Caso 3 - sena

Caminho de estados:

`q0 → q_s → q_se → q_sen → q_sena`

A entrada termina no estado q_sena, que é um estado final
da categoria ID. Apesar de ser um prefixo da palavra reservada
senao, a sequência constitui um identificador válido.

**Resultado:** ID(sena)

### Caso 4 - 12abc

Caminho do primeiro token:

`q0 → q_num → q_num`

Ao encontrar a letra a, o autômato não possui uma transição
válida a partir de q_num, fazendo com que o motor retorne
o último prefixo válido, correspondente ao número 12.

O reconhecimento é reiniciado a partir da letra a.

Caminho do segundo token:

`q0 → q_id → q_id → q_id`

**Resultado:** NUM(12) ID(abc)

### Caso 5 - a!b

Caminho do primeiro token:

`q0 → q_id`

O caractere a é reconhecido como um identificador.

Ao reiniciar o reconhecimento no caractere !, ocorre
a seguinte sequência de transições:

`q0 → q_excl → q_erro`

O estado q_excl não é final, pois o caractere ! somente
constitui um operador válido quando seguido de =.

Como nenhum estado final é alcançado nessa segunda tentativa,
o motor retorna None. O analisador deve reportar o erro
na posição inicial do lexema inválido.

**Resultado esperado:** ID(a), seguido de erro léxico
no caractere !, na posição 2.

### Caso 6 - _temp

Transição:

`q0 → q_erro`

Embora o caractere _ pertença ao alfabeto da linguagem,
ele não pode iniciar um identificador. Dessa forma, nenhum
estado final é alcançado e o motor retorna None.

**Resultado esperado:** erro léxico no caractere _,
na posição 1.

## Validação dos Módulos

Foram realizadas 34 execuções de testes isolados, divididas
em 12 testes iniciais e 22 testes complementares, incluindo
casos repetidos.

Todas as execuções foram aprovadas, abrangendo operadores
simples e compostos, delimitadores, reconhecimento do maior
prefixo e identificação de lexemas em diferentes posições
da entrada.

Os resultados validam o comportamento dos módulos op_delim.py
e motor.py nos casos testados. A validação completa do analisador,
incluindo a emissão das mensagens de erro e a formatação da saída,
depende da integração com os demais módulos do projeto.
