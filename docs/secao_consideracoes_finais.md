## 7. Considerações Finais

O projeto atendeu aos requisitos do Documento 1. O AFD está explícito em `src/afd.py`, com Q (29 estados), Σ, δ como dicionário, q0 e F (26 finais com categoria). As palavras reservadas são reconhecidas pela própria cadeia de estados, sem lista de palavras e sem filtragem posterior. O estado poço `q_erro` absorve símbolos fora de Σ e transições inexistentes. O motor guarda o último estado final visitado e recomeça logo após o lexema, o que produz `ID(senao2)`, `OP(>=)` e `NUM(12) ID(abc)` como pedido. Cada token é impresso com o caminho de estados de `q0` até o último estado final, e os erros léxicos informam o caractere e a posição a partir de 1.

Os 25 casos de teste passaram, e a varredura de restrições não encontrou bibliotecas de expressão regular, `split`, `isalpha`, `isdigit` nem lista de reservadas consultada. A divisão do código em módulos com contratos fixos (`ler_lexema`, `analisar_linha`, `formatar_saida`) permitiu que cada integrante trabalhasse no seu arquivo e que o executor de testes fosse escrito antes de o lexer estar pronto.

**Limitações e decisões assumidas.** A análise para no primeiro erro léxico, conforme a decisão do grupo. Maiúsculas e qualquer caractere fora de Σ geram erro, e `_` no início de um token também. Zeros à esquerda são aceitos (`007` é `NUM(007)`), pois NUM é definido como um ou mais dígitos. Comentários e múltiplas linhas por token ficaram fora do escopo, por serem opcionais.

**Possíveis extensões.** Continuar a análise após o erro (modo de recuperação), contar linhas e colunas em entradas com várias linhas, aceitar comentários `//` e acrescentar números decimais ou sinal embutido, o que exigiria novos estados e uma nova versão do diagrama.
