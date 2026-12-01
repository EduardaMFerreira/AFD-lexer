# Testes  (responsável: Integrante 5)

Casos de teste do analisador léxico e scripts de verificação.

## Estrutura
- `entradas/<ID>.txt`: entrada de cada caso (T01–T05 do professor, V01–V10 sem erro, E01–E10 com erro).
- `esperadas/<ID>.txt`: saída esperada de cada caso, conforme o Documento 1.
- `executar_testes.py`: roda os 25 casos e mostra entrada, esperado, obtido e se bateu.
- `varredura_restricoes.py`: confere que `src/` não usa `re`, `split`, `isalpha`, `isdigit` nem lista de reservadas.
- `gerar_casos.py`: recria `entradas/` e `esperadas/`.

## Como rodar (a partir da raiz do projeto)
```bash
python3 testes/executar_testes.py             # tabela completa dos 25 casos
python3 testes/executar_testes.py --resumo    # uma linha por caso
python3 testes/executar_testes.py --caminhos  # inclui o caminho de estados de cada token
python3 testes/varredura_restricoes.py        # varredura de restrições
```
Os dois scripts terminam com código 0 quando está tudo certo e 1 quando algo falha.
