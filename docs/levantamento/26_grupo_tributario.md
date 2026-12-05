# Levantamento 26 — Grupo tributário por NCM e natureza de operação (2026-11-27)

Pedido do dono: como a tributação brasileira se baseia no NCM, criar no grupo tributário uma aba NCM (os NCMs que fazem parte do
grupo) e uma aba Natureza de operação (as naturezas que usam o grupo). Situação: **respondido** (529 em 2026-11-27; 530 e 531 em 2026-11-28).

## Como ficou (`07_fiscal.md`)
- **Aba NCM + CEST:** NCM completo (8 dígitos) e CEST opcional; cada NCM + CEST num grupo só. O CEST separa, dentro do mesmo NCM, os
  itens com substituição tributária.
- **Aba Natureza de operação:** a regra de cada natureza (CFOP, CSOSN, ST, PIS/COFINS, IPI, IBS/CBS) por destino e tipo de cliente,
  com linhas "Todos" e a tela do resultado final de cada combinação.
- **Tipo dentro da natureza:** o usuário só lida com a natureza de operação; o tipo é um campo dela, usado nas regras de
  funcionamento. Devoluções e transferência também são naturezas.
- **Grupo do produto:** exceção na empresa → exceção do produto (raras, com permissão e motivo) → NCM + CEST → NCM sem CEST.
- **Sugerir grupo** pela API de tributação (dec. 521) para NCM sem grupo: incluir num grupo existente ou criar um novo em rascunho.
- **No pedido:** só aparecem as naturezas com regra para todos os itens; item sem regra avisa na hora e sugere outra natureza ou
  separar o item.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 530 | Melhorias nas parametrizações fiscais | Todas: vigência, conferência pela nota de compra (com a marca no fornecedor para ignorar), simulador, mensagens, tributos aproximados, devolução com a tributação original, alíquota do Simples informada mês a mês, matriz fiscal e painel de rejeições | `07_fiscal.md`, `06_compras.md`, `01_cadastro_pessoas.md`, `04_vendas.md` |
| 531 | Perfis da natureza de operação | No cadastro da natureza, os perfis que podem usá-la | `07_fiscal.md`, `04_vendas.md` |
| 529 | Grupo tributário por NCM e natureza | Sim: abas NCM + CEST e Natureza de operação, tipo dentro da natureza, linhas "Todos" com o resultado final, exceção do produto, sugestão de grupo pela API e naturezas filtradas no pedido | `07_fiscal.md`, `02_produtos.md`, `04_vendas.md` |

## Respostas (2026-11-27)
- NCM completo de 8 dígitos; um NCM pertence a um grupo só; parametrizar o CEST dentro do grupo; o sistema consultar a internet para
  indicar o grupo do NCM sem grupo ou criar um novo; unificar tipo e natureza de operação; exemplos das linhas "Todos"; a natureza sem
  regra não ficar disponível no pedido ou sugerir outra situação. **529:** sim.
- **2026-11-28:** no cadastro de natureza, o nível de usuário que pode utilizar (531). **530:** 1, 3, 4, 5 e 6 perfeitos; 2 com uma
  marca no cadastro do fornecedor para desconsiderar a conferência, desmarcada por padrão, para fornecedores sem critério na geração
  do documento fiscal; 7 informar mês a mês; 8 e 9 OK; inserir todas.

## Perguntas feitas (530)

**530.** **Melhorias nas parametrizações fiscais** (etapa 5, regras sempre validadas pelo contador):
a) **Vigência nas regras:** cada regra com "vale de/até"; a nota usa a regra da data e as notas antigas mantêm a da época (a reforma
   tributária muda todo ano até 2033).
b) **Aprender com a nota de compra:** ao dar entrada pelo XML, comparar NCM, CEST e a substituição tributária do fornecedor com o
   produto e o grupo; diferença vira pendência.
c) **Simulador:** produto (ou NCM), natureza e cliente → a tributação que a nota teria, para o contador validar e achar erro antes.
d) **Mensagens obrigatórias automáticas:** os textos do Simples e o do crédito de ICMS (CSOSN 101, com valor e alíquota, art. 23 da
   LC 123/2006), por regra ou natureza.
e) **Tributos aproximados (Lei 12.741/2012):** tabela do IBPT por NCM, atualizada a cada semestre, e o valor aproximado dos tributos
   nas vendas a consumidor (NFC-e do balcão e marketplaces); hoje não está previsto.
f) **Devolução com a tributação da nota original**, mesmo que a regra tenha mudado depois.
g) **Alíquota efetiva do Simples calculada** pela receita de 12 meses e pela tabela do Simples, com o contador só conferindo.
h) **Matriz fiscal para o contador:** exportação de grupos, NCMs e regras para revisão periódica, com o "de acordo" registrado; a
   mesma planilha serve de carga inicial (tarefa 5.2).
i) **Painel de rejeições:** rejeições da SEFAZ por causa, com o link para corrigir o cadastro ou o grupo.
