# Levantamento 16 — Revisão da linguagem para o desenvolvimento e melhorias (2026-11-21)

Pedido do dono: revisar os documentos e a conversa para uma linguagem clara para o desenvolvimento e propor melhorias.
Situação: revisão feita sem mudar regra de negócio; respostas 484 a 490 e pedido 491 em 2026-11-21.

## O que foi revisado (sem mudar regra)
- **Leitura da documentação** (`CLAUDE.md`): o que vale (especificação) e o que é histórico (levantamento e decisões); o que significam
  `dec. N`, "etapa N" e os nomes entre crases; testes obrigatórios como critério de aceite; documentos que discordam ou ponto em
  dúvida: perguntar, não escolher.
- **Padrões de código** (`CLAUDE.md`): identificadores em português sem acento; situações em `TextChoices`; trava de linhas
  (`select_for_update()`) em quem confere e muda saldo; chave de idempotência em toda entrada externa.
- **Services únicos** (`arquitetura.md`, 2.9): onde fica cada regra que não pode ser reimplementada (parâmetro, trava, dia útil,
  numeração, liberação, cascata, conversão de embalagem, estoque, custo de entrada, preço e margem, crédito, contabilização).
- **Eventos de negócio** (`arquitetura.md`, 2.8): incluídos os das decisões novas (`pedido_bloqueado`, `liberacao_pedida`,
  `liberacao_respondida`, `conta_bancaria_pessoa_alterada`, `tarefa_criada`, `tarefa_atualizada`).
- **Especificações:** cabeçalho igual em todas (app e etapas); as listas de dúvidas e decisões antigas no fim de cada uma saíram (o
  histórico fica em `decisoes.md` e `rastreabilidade.md`) e deram lugar a uma seção padrão, com o que fica fora do escopo do módulo;
  todo parâmetro citado pelo nome (`docs/parametros.md`) e toda permissão especial citada na regra que a usa (`docs/permissoes.md`);
  "X dias" e "XX dias" trocados pelo parâmetro.
- **Models que faltavam:** `PreferenciaNotificacao`, `VinculoTelegram`, `Liberacao`, `ModeloEmail` e `EnvioEmail`
  (`11_configuracoes.md`); `Bordero` e `BorderoTitulo` (`03_financeiro.md`).
- **Situações:** `docs/estados.md` passou a listar todas (reserva, inventário, transferência, cotação de compra, devolução ao
  fornecedor, documento fiscal, separação, despacho, cheque, caixa, uso do crédito, borderô, fatura agrupada, fechamento de comissão,
  contrato, conta bancária da pessoa e aviso).
- **Termos únicos:** "central de notificações" (antes também "central de pendências") e "fila de liberações" (antes também "fila de
  aprovação"); item em promoção fora da conferência de margem do item (dec. 474), agora escrito na regra da margem.
- **Arquivos citados que ainda não existem:** `docs/modelo_dados_etapa1.md` e `prototipos/` são criados nas tarefas 0.14 e 0.15.
- **Conferência automática** (script da revisão): tarefas sem buraco, decisões rastreadas, permissões catalogadas e citadas,
  parâmetros citados existentes no catálogo.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 484 | Título em duplicidade | Sim: aviso para o mesmo fornecedor, valor e vencimento; recusa da mesma linha digitável ou Pix | `03_financeiro.md` |
| 485 | CNPJ não ativo na Receita | Sim: venda a prazo bloqueada, com liberação; reconsulta a cada 90 dias | `01_cadastro_pessoas.md`, `04_vendas.md` |
| 486 | Venda perdida por falta de estoque | Sim: registro na etapa 1 e uso na sugestão de compra | `04_vendas.md`, `06_compras.md` |
| 487 | Dias de pagamento a fornecedores | Não: paga sempre na data combinada com o fornecedor | `03_financeiro.md` |
| 488 | Pedido parado | Sim: aviso de pedido aprovado sem faturar e de reserva sem saída | `04_vendas.md`, `05_estoque.md` |
| 489 | Qualidade automática do código | Sim: mypy (com django-stubs) e pytest-cov no CI | `arquitetura.md`, `CLAUDE.md` |
| 490 | Contrato da API | Sim: drf-spectacular na etapa 7 | `arquitetura.md` |
| 491 | Fluxo do Claude Code | Antes de cada ponto, explica e sugere melhorias; desenvolve depois da resposta, com foco na velocidade de resposta ao usuário | `CLAUDE.md`, `arquitetura.md` |

## Perguntas feitas (484 a 490)

**484.** **Título em duplicidade:** ao lançar um título a pagar com o mesmo fornecedor, valor e vencimento de outro em aberto, o
sistema avisa e pede confirmação; a mesma linha digitável ou o mesmo Pix copia e cola em dois títulos é bloqueado. Evita pagar duas
vezes. Recomendo, na etapa 1.

**485.** **CNPJ não ativo na Receita:** hoje o cadastro e o pedido só avisam. Proposta: venda a prazo bloqueada (à vista segue) para
cliente com situação diferente de ATIVA, com liberação; e uma rotina que reconsulta, a cada 90 dias, o CNPJ dos clientes que compraram
nos últimos 12 meses (BrasilAPI, já usada). Recomendo.

**486.** **Venda perdida por falta de estoque:** registrar o que foi cortado sem pedido de saldo ou cancelado em "Aguardando estoque"
(produto, cliente, quantidade, valor), com relatório e uso na sugestão de compra. Recomendo o registro na etapa 1 e o uso na etapa 6.

**487.** **Dias de pagamento a fornecedores:** a empresa define os dias da semana em que paga (ex.: terça e sexta); o título mantém o
vencimento da nota, e o sistema sugere a data de pagamento no último dia de pagamento antes do vencimento, usada no borderô e no fluxo
de caixa. Recomendo.

**488.** **Pedido parado:** aviso ao vendedor e ao gestor para pedido aprovado e não faturado há mais de N dias, e para reserva sem
saída há mais de N dias (parâmetros). Recomendo.

**489.** **Qualidade automática do código:** incluir `mypy` (confere os type hints) e `pytest-cov` (cobertura mínima de 90% nos
`services.py`) no CI. São dependências novas, só de desenvolvimento. Recomendo.

**490.** **Contrato da API:** quando a API for usada por terceiros (etapa 7, hub de marketplaces), gerar a documentação OpenAPI com
`drf-spectacular` (dependência nova). Recomendo para a etapa 7.
