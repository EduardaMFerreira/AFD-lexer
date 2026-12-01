# Implementação e Limitações/Decisões (Integrante 4)

## 1. Implementação

### 1.1. Organização da implementação

A implementação do analisador léxico está dividida em módulos, cada um responsável por uma etapa do reconhecimento dos tokens.

A Integrante 4 é responsável principalmente por dois arquivos:

- **`src/analisador.py`:** responsável por percorrer a linha de entrada, identificar e ignorar os espaços, solicitar o reconhecimento dos lexemas ao motor e controlar o tratamento de erros.
- **`src/saida.py`:** responsável por formatar os caminhos percorridos pelo autômato, apresentar os tokens reconhecidos e exibir as mensagens de erro léxico.

Esses módulos trabalham em conjunto com o `motor.py`, responsável pelo reconhecimento dos lexemas utilizando a estratégia de maior prefixo.

### 1.2. Funcionamento do analisador (`analisador.py`)

A função `analisar_linha(linha)` é responsável por percorrer todos os caracteres de uma linha de entrada, realizando a análise léxica.

O processamento começa na posição zero da string e segue até o final da linha. Durante esse percurso, são realizadas as seguintes operações:

1. **Identificação de espaços:** quando encontra um espaço, o analisador avança para o próximo caractere, sem gerar um token.
2. **Reconhecimento de lexemas:** quando encontra um caractere diferente de espaço, chama a função `ler_lexema(linha, i)`, localizada em `motor.py`.
3. **Armazenamento dos tokens:** quando o motor reconhece um lexema válido, o analisador armazena a tupla retornada, contendo a categoria, o lexema e o caminho dos estados percorridos.
4. **Avanço na linha:** após reconhecer um token, o índice avança de acordo com o tamanho do lexema identificado.
5. **Tratamento de erros:** caso o motor não encontre um prefixo válido, o analisador registra o caractere responsável pelo erro e sua posição na entrada, interrompendo a análise da linha.

A função retorna uma tupla contendo a lista de tokens reconhecidos e as informações do erro, caso exista.

O formato de retorno é:

`(tokens, erro)`

Quando não ocorre erro léxico, a variável `erro` recebe o valor `None`.

### 1.3. Formatação da saída (`saida.py`)

O arquivo `saida.py` é responsável por apresentar os resultados da análise de maneira organizada e compreensível.

Para isso, utiliza funções específicas:

- **`formatar_caminho(caminho)`:** recebe uma lista de estados percorridos pelo autômato e transforma essa lista em uma sequência textual, utilizando setas para representar as transições.

  Exemplo:

  `q0 → q_s → q_se → q_id`

- **`formatar_token(token)`:** transforma a tupla de um token em uma representação textual contendo sua categoria e seu lexema.

  Exemplo:

  `ID(x)`

- **`formatar_resumo(tokens)`:** organiza os tokens reconhecidos em uma única linha, separados por espaços.

  Exemplo:

  `ID(x) OP(=) NUM(10)`

- **`mensagem_erro(caractere, posicao)`:** gera a mensagem de erro léxico, informando o caractere inválido e sua posição na entrada.

  Exemplo:

  `erro léxico: caractere '#' na posição 7`

- **`reportar_erro(tokens_validos, caractere, posicao)`:** apresenta os tokens válidos reconhecidos antes do erro, seguidos da mensagem correspondente.

- **`formatar_linha_resumo(tokens, erro)`:** determina o conteúdo da primeira linha da saída, considerando a existência de tokens, erros ou uma entrada sem tokens.

- **`formatar_saida(tokens, erro)`:** reúne o resumo da análise e os caminhos de estados de cada token, produzindo a saída final.

Quando uma linha não possui tokens e não apresenta erros, a saída apresenta a indicação `(nenhum token)`.

### 1.4. Integração entre os módulos

O funcionamento dos módulos ocorre de maneira integrada:

| Módulo          | Responsabilidade                                                              |
| --------------- | ----------------------------------------------------------------------------- |
| `afd.py`        | Define os estados, o alfabeto, os estados finais e as transições do autômato. |
| `motor.py`      | Reconhece os lexemas utilizando o AFD e a estratégia de maior prefixo.        |
| `analisador.py` | Percorre a linha, ignora espaços, armazena tokens e controla os erros.        |
| `saida.py`      | Formata os tokens, os caminhos percorridos e as mensagens de erro.            |

Dessa maneira, cada módulo possui uma responsabilidade específica, facilitando a organização, a manutenção e a compreensão do código.

## 2. Tratamento de erros

O tratamento de erros é realizado durante a análise de cada linha. Quando o motor não consegue reconhecer um lexema válido a partir da posição atual, retorna `None`, permitindo que o analisador identifique a ocorrência de um erro léxico.

O analisador registra o caractere responsável pelo erro e sua posição na entrada. A posição é contada a partir de 1 e considera também os espaços existentes na linha.

Por exemplo, na entrada `a!b`, o caractere `!` está na posição 2. Como ele não forma um token válido isoladamente, a análise identifica o erro nessa posição.

A função `reportar_erro`, localizada em `saida.py`, apresenta a mensagem correspondente, seguindo o formato:

`erro léxico: caractere 'X' na posição N`

Os tokens reconhecidos antes do erro são preservados e apresentados na saída. Após a identificação do primeiro erro, a análise da linha é interrompida.

## 3. Limitações e Decisões

Durante o desenvolvimento do analisador, foram estabelecidas algumas decisões para definir o comportamento da implementação.

- **Parada no primeiro erro (RF08):** quando um erro léxico é encontrado, a análise da linha é interrompida. Os tokens válidos identificados anteriormente são mantidos, mas os caracteres posteriores não são analisados. Essa decisão evita a geração de erros em sequência e segue o comportamento definido para o projeto.

- **Posição do erro:** a posição é calculada a partir de 1, considerando todos os caracteres da linha, inclusive os espaços. Dessa forma, a mensagem indica exatamente onde o caractere inválido foi encontrado.

- **Sublinhado no início de identificadores:** embora `_` pertença ao alfabeto da linguagem, ele não pode iniciar um identificador. Por isso, uma entrada como `_temp` deve gerar um erro léxico na primeira posição.

- **Letras maiúsculas:** não fazem parte do alfabeto definido para a linguagem. Assim, sua ocorrência provoca erro léxico.

- **Zeros à esquerda:** números como `007` são reconhecidos como um único token da categoria NUM, pois a definição da linguagem permite um ou mais dígitos, sem exigir a remoção dos zeros iniciais.

- **Linha vazia:** quando a entrada está vazia ou contém somente espaços, nenhum token é produzido e nenhum erro é registrado. A saída apresenta `(nenhum token)`.

- **Limitações de escopo:** a implementação considera a análise de uma linha por vez. Recursos opcionais, como comentários iniciados por `//`, contagem de linhas e colunas e reconhecimento de tokens distribuídos em múltiplas linhas, não fazem parte da implementação apresentada.

## 4. Considerações finais

A implementação do analisador e da formatação da saída complementa o funcionamento do AFD, permitindo que os lexemas reconhecidos sejam organizados em tokens e apresentados de maneira compreensível.

A separação das responsabilidades entre os módulos facilita a integração das funcionalidades e permite que o analisador controle o processamento da entrada, enquanto a saída apresenta os resultados e as informações de eventuais erros léxicos.

Os testes de integração realizados demonstraram o funcionamento esperado dos módulos `analisador.py` e `saida.py`, incluindo o reconhecimento de tokens, a preservação dos tokens válidos anteriores a um erro, a identificação da posição do caractere inválido e o tratamento de entradas vazias.
