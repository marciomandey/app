# Levantamento 11 — Alinhamento antes de iniciar (2026-11-18)

Pergunta do dono: é preciso enviar telas dos sistemas usados hoje, ou já dá para iniciar? O dono quer o plano bem alinhado, para
incluir necessidades no futuro sem mudar a estrutura nem reprogramar muito.
Situação: **respondido em 2026-11-18** (316 a 319).

## Avaliação
- **A etapa 0 pode começar já:** a infraestrutura não depende de telas.
- **Telas: só as da etapa 1, e em paralelo à etapa 0.** O cadastro de pessoas já foi analisado por telas; o restante foi
  especificado por levantamentos e decisões. O risco de retrabalho está no que a Mandey usa todo dia. As telas das etapas
  seguintes são pedidas quando cada etapa chegar, antes do protótipo dela (como a tarefa 4.0).
- **O que mais evita retrabalho** já está no plano: modelo de dados revisado antes de programar (0.14), protótipo validado com os
  usuários (0.15), homologação por blocos, especificação antes do código, "pergunte em vez de supor".
- **Dois pontos em aberto mexem na estrutura** e precisam de resposta antes do modelo de dados (0.14): grade de cor e tamanho
  (316) e plano de contas e DRE (317).

## Telas e arquivos a enviar (etapa 1)
Com dados fictícios ou borrados (LGPD), uma imagem por tela:
- Orçamento e pedido: digitação (cabeçalho e itens), consulta de pedidos e a impressão do pedido.
- Cadastro de produto: dados, embalagens, preços e tributação.
- Contas a receber e a pagar: listagem, baixa e relatório de vencimentos; caixa do balcão.
- **Relatórios usados toda semana:** nome e uma imagem de cada. É a maior fonte de reclamação na virada ("cadê o relatório X?").
- **Exportações em Excel** de clientes, produtos e títulos: só a linha de cabeçalho das colunas, para os modelos de importação
  (dado real não vai para o desenvolvimento).

## O que já deixa o sistema pronto para crescer
Módulos ligados por empresa · parâmetros em vez de números fixos · catálogo de permissões e perfis · regras só nos services ·
situações documentadas · nota fiscal por API de terceiros · reforma tributária, MDF-e, CT-e e retenções previstas no modelo ·
testes de isolamento, de cobertura de telas e de fluxo.

## Feito sem objeção ("salvo objeção")
1. **Eventos de negócio no núcleo** (`core/eventos.py`): os services avisam o que aconteceu (pedido aprovado, faturado ou cancelado;
   título baixado ou estornado; entrada finalizada; devolução concluída), e os módulos novos se ligam a esses eventos sem mexer no
   código de vendas e do financeiro. Ex.: comissões (etapa 4) e nota fiscal (etapa 5) passam a reagir ao faturamento.
2. **Regra no `CLAUDE.md`:** um app não grava em tabela de outro app; chama o service dele. Classificação que o usuário pode querer
   mudar (motivos, categorias, tipos) é tabela cadastrada, não lista fixa no código; só as situações (estados) são fixas.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 316 | Grade de cor e tamanho | Não | `02_produtos.md` |
| 317 | Plano de contas e DRE | O dono envia um modelo | `03_financeiro.md` |
| 318 | Campos extras configuráveis | Não | — |
| 319 | Colunas e filtros salvos nas listagens | Sim | `arquitetura.md` |

## Perguntas feitas
316. Há produtos com grade (variação de cor ou tamanho)? Se houver, muda o cadastro de produto e o estoque desde o início.
317. Plano de contas e DRE: modelo padrão de distribuidora, montado por mim, ou o modelo do contador?
318. Campos extras configuráveis: o administrador cria campos simples (texto, número, data, lista) em clientes, produtos e pedidos,
     sem programar? Só aparecem na tela, na busca e na exportação; não entram em regra de negócio.
319. Listagens com escolha de colunas e filtros salvos por usuário, para reduzir pedidos de relatório novo?
