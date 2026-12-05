# Levantamento 19 — Revisão da conversa: organização e melhorias (2026-11-23)

Pedido do dono: analisar a conversa desde o levantamento 16 (plano de contas, categoria e canal da venda, Manto App), reorganizar e
listar melhorias.
Situação: reorganização feita sem mudar regra; **respondido em 2026-11-23** (512 a 515).

## O que a conversa decidiu (492 a 511), por etapa
| Etapa | O que entrou | Decisões |
| --- | --- | --- |
| Etapa 1 (piloto) | Plano de contas aprovado pelo contador; categoria (micro negócio) e canal em todo pedido, sem campo de origem (o status 2 virou o marcador, dec. 512); prontidão fiscal com a tabela NCM; sócios do cliente e aviso de sócio em comum; disponível nas outras empresas; documento gerencial em todo pedido faturado; forma de pagamento ativa e conta sugerida por empresa; vencimento em dia não útil; fluxo de caixa realizado por categoria; ações em lote com estoque mínimo e máximo; produtos parecidos; atalhos, rodapé fixo, tela vazia que orienta e perfil em grade | 492 a 499, 507, 508, 511 e itens sem objeção dos levantamentos 17 e 18 |
| Etapa 3 | Pix dinâmico no pedido (QR Code impresso) e na cobrança de um ou mais títulos, com baixa sozinha | 509 |
| Etapa 5 | Documento fiscal gerado junto com o faturamento ou depois, também em lote; Pix dinâmico no caixa do balcão; IE na consulta da SEFAZ; CSC da NFC-e | 499, 509, 511 |
| Etapa 6 | Painel de sugestão de compra com saldo futuro e média só dos dias com estoque, totais e exportação para Excel | 502, 506 |
| Etapa 7 | API para o app de força de vendas sem sinal | 501 |
| Etapa 8 | Inventário rotativo programado pela curva ABC e acurácia do estoque | 503 |
| Etapa 9 | DRE com cada categoria e os seus canais; criador de relatórios | 493, 497, 510 |
| Etapa 10 | Roteiro da empresa na tela; produtos parecidos na importação | levantamento 17 |
| Etapa 11 | App de força de vendas sem sinal, com a visita registrada por hora e localização | 501 |
| Fora do escopo | Importar os XMLs do emissor atual, saldo flex e cashback | 500, 504, 505 |

## Reorganização feita (sem mudar regra)
1. **Referências antigas corrigidas:** a conta prevista do pedido é a conta sugerida da forma na empresa (`04_vendas.md`); "central
   de pendências" passou a central de notificações (`06_compras.md`); saíram de `docs/parametros.md` os parâmetros genéricos
   `conta_padrao`, `categoria_padrao_receita` e `categoria_padrao_despesa`, que nenhuma especificação usava (os lançamentos
   automáticos usam os parâmetros específicos da dec. 317, e o recebimento, a conta sugerida da forma).
2. **Pix dinâmico com model e situações:** `CobrancaPix` (cliente, origem, títulos com o valor de cada um, validade, `txid` como chave
   de idempotência e situação Ativa, Paga, Cancelada ou Expirada) e um service único para o pedido, a cobrança e o caixa
   (`03_financeiro.md`, `estados.md`, `arquitetura.md` 2.9).
3. **Documento gerencial com os dados do faturamento:** guarda o cliente e o endereço de entrega como estavam ao faturar, como a nota
   fiscal; mudar o cadastro depois não muda o documento (`04_vendas.md`).
4. **Qualidade dos cadastros numa tela só:** Pendências fiscais, Produtos parecidos, Clientes com sócios em comum e Clientes com CNPJ
   não ativo, em abas com contador (`02_produtos.md`, tarefa 1.21).
5. **Testes de fluxo e marcos:** os testes das etapas 1, 3, 5 e 6 passam a cobrir o documento gerencial, o Pix dinâmico, o documento
   fiscal gerado depois e o painel de sugestão; criados os das etapas 7 (CRM), 8, 9 e 10, que faltavam (a definição de pronto da
   etapa exige), e os marcos M7 a M11.
6. **Cabeçalhos das especificações:** etapas completadas em `01_cadastro_pessoas.md` (5: IE e cliente avulso), `02_produtos.md`
   (5: conferência fiscal) e `05_estoque.md` (5: transferência entre empresas; 8: rotativo).
7. **Conferência da documentação no projeto:** os scripts que conferiam a documentação só nesta conversa agora ficam em
   `docs/ferramentas/` (`gerar_rastreabilidade.py` e `conferir_docs.py`, só com a biblioteca padrão do Python); o `CLAUDE.md` manda
   rodar os dois ao mudar a documentação.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 512 | Marcador e status 2 | Um campo só, o marcador (opcional, com cor), alterável mesmo com o pedido finalizado; o status 2 sai | `04_vendas.md`, `08_logistica.md`, `10_controladoria.md`, `glossario.md` |
| 513 | Ajuda de cada tela | Retirada até o fim do projeto (ícone de ajuda e link da tela vazia); ajuda e manual na tarefa 11.9 | `arquitetura.md`, `plano_construcao.md` |
| 514 | Fila de notas a emitir | Sim, na etapa 5, com aviso depois do prazo do parâmetro | `07_fiscal.md`, `04_vendas.md`, `parametros.md`, `rotinas.md` |
| 515 | Escopo da etapa 1 | Fechado: só muda por erro ou necessidade da piloto; próximo passo, a etapa 0 | `plano_construcao.md`, `CLAUDE.md` |

## Respostas (2026-11-23)
- **512:** unificar como marcador, com a condição de alteração depois do pedido finalizado.
- **513:** retirar a ajuda até finalizarmos o projeto.
- **514** OK. **515** OK.

## Perguntas feitas (512 a 515)

**512.** **Marcador e status 2:** o pedido tem dois campos só para filtrar — o **status 2** (do sistema atual: obrigatório, com
padrão, alterável mesmo faturado, dec. 495) e o **marcador** (dec. 190: Urgente, VIP, Separação especial, com cor; o Urgente sobe na
fila de separação, dec. 237). Proposta: um campo só, o status 2, com cor e a opção "sobe na fila de separação"; o marcador sai.
Recomendo, se as opções do status 2 forem desse tipo; se forem outra coisa, mantemos os dois.

**513.** **Ajuda de cada tela escrita na tarefa:** o ícone de ajuda (dec. 446) e a tela vazia apontam para a ajuda, mas nenhuma
tarefa escreve esse texto. Proposta: a definição de pronto da tarefa inclui a ajuda das telas dela (para que serve, campos, regras e
atalhos), em português simples. Vira o manual do usuário e serve ao treinamento das outras empresas e à comercialização. Recomendo.

**514.** **Fila de notas a emitir (dec. 511):** com a nota gerada depois do faturamento, um pedido pode ficar sem nota por
esquecimento. Proposta: no faturamento, a fila **Notas a emitir** (pedidos faturados com tipo A combinar, ou com tipo Fiscal e a nota
rejeitada ou não enviada, do mais antigo para o mais novo, com a ação em lote) e aviso a quem fatura quando um passa de N horas na
fila (parâmetro). Recomendo, na etapa 5.

**515.** **Fechar o escopo da etapa 1:** as análises desta conversa deixaram maiores as tarefas da etapa 1 (42 tarefas): prontidão
fiscal com a tabela NCM, sócios, disponível nas outras empresas, documento gerencial, forma por empresa e qualidade dos cadastros.
Proposta: a partir de agora, a etapa 1 só muda por erro ou por necessidade da piloto; ideia nova vai para a etapa do módulo ou para a
etapa 11; e o próximo passo passa a ser a etapa 0 (servidor, modelo de dados e protótipo das telas). Recomendo.
