# Levantamento 29 — Revisão da solução e pendências para iniciar (2026-11-28)

Pedido do dono: revisar a solução, sugerir melhorias e perguntar as pendências para iniciar a construção. Revisados o `CLAUDE.md`, a
arquitetura, o plano (etapas 0 e 1 em detalhe), as dúvidas em aberto, os parâmetros e as perguntas ainda sem resposta.
Situação: **respondido em 2026-11-29** (544 a 550); a revisão fiscal que falta segue no levantamento 28.

## Avaliação
A solução está pronta para começar:
- 134 tarefas em 12 etapas, cada uma do tamanho de uma sessão do Claude Code, com definição de pronto da tarefa e da etapa e teste de
  fluxo no fim de cada etapa.
- Especificações por módulo, catálogos (permissões, parâmetros, rotinas e estados), rastreabilidade gerada e conferência automática
  da documentação, sem problemas.
- `CLAUDE.md` com cerca de 2.400 palavras: bom tamanho para ser lido em toda sessão.
- Arquitetura com isolamento entre empresas, services únicos, eventos, auditoria, backup contínuo com cópia no Drive, reconstrução do
  servidor em até 4 horas e homologação por blocos.

Riscos que as melhorias atacam:
1. **Digitação dupla das notas** até a etapa 5: são as etapas 1 a 4 (70 tarefas) com a piloto emitindo no emissor atual (dec. 297) → 544.
2. **Desenvolvimento no mesmo servidor da produção:** CPU e memória têm limite (tarefa 1.42); disco não tem → 545.
3. **Pendências de dados segurando o código:** parâmetros, categorias e contas são cadastros editáveis, conferidos na implantação → 546.
4. **Respostas do contador** com prazo na etapa 1 (DAE, bonificação de fornecedor e retenção sobre lucros) → 549.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 544 | Notas fiscais antes das etapas 2 a 4 | Não: o volume é pequeno; mantida a ordem, com a escolha da API na tarefa 4.10 e as notas na etapa 5 | `plano_construcao.md` |
| 545 | Proteções do desenvolvimento no mesmo servidor | a: sem cota de disco; b: sim — hooks do Claude Code (ruff a cada arquivo editado e testes rápidos ao encerrar a resposta) | `arquitetura.md`, `plano_construcao.md` |
| 546 | Pendências de dados na implantação | Sim: valores sugeridos dos parâmetros, categorias, canais, marcadores, contas, caixas, usuários e perfis conferidos na virada (tarefa 1.42) | `duvidas_em_aberto.md`, `plano_construcao.md` |
| 547 | Adiantar a etapa 0 | Sim: guia do servidor (tarefas 0.1 a 0.6), modelo de dados da etapa 1 (tarefa 0.14) e protótipo navegável (tarefa 0.15), em rascunho para revisão | `guia_servidor_etapa0.md`, `modelo_dados_etapa1.md`, `prototipos/` |
| 548 | Roteiro de homologação por bloco | Sim: roteiro curto para os usuários-chave no fim de cada bloco da etapa 1 | `arquitetura.md`, `plano_construcao.md` |
| 549 | E-mail para o contador | Sim: um e-mail com todas as dúvidas do contador, por prazo | `duvidas_em_aberto.md` |
| 550 | Origem documental do estoque | Painel no formato Kardex: o documento de cada movimento e os totais com documento fiscal, só gerencial e sem documento, para regularizar; um estoque só | `05_estoque.md`, `plano_construcao.md` |
| 551 | Cloudflare | Não é obrigatório agora: entra no fim do desenvolvimento (tarefa 10.2); até lá, o HTTPS é do próprio servidor | `arquitetura.md`, `plano_construcao.md`, `guia_servidor_etapa0.md` |

## Respostas (2026-11-29)
- **544:** o volume é pequeno; manter (a nota fiscal continua na etapa 5, com a escolha da API na tarefa 4.10, na etapa 4).
- **545:** a) sem cota de disco, o espaço não será problema; b) automatizar no Claude.
- **546:** perfeito. **547:** pode prosseguir. **548:** OK. **549:** OK.
- **Etapa 0:** VPS contratado; endereço app.mandey.com.br (o Cloudflare não é obrigatório; recomendado, dec. 433); conta no
  GitHub; plano Claude Pro; e-mail contratado; acesso à API do Inter também.
- **Nota manual:** modelo 1 (dec. 528 mantida).
- **Origem documental do estoque (550):** adicionar um painel de controle no formato Kardex.
- **Cloudflare (551):** não é obrigatório; adicionar no fim do desenvolvimento.
- **Planos:** pergunta sobre o prazo com o Max e o Ultra (respondida na estimativa).

## Estimativa (pergunta do dono)
Cerca de 125 tarefas até a etapa 10. O que mais limita é a revisão do dono em cada tarefa; o plano do Claude limita só a parte
dele:

| Plano | Ritmo provável | Piloto (fim da etapa 1) | Até a etapa 10 |
| --- | --- | --- | --- |
| Pro | 0,5 a 0,7 tarefa por dia (os limites param o trabalho no meio do dia) | 4 a 5 meses | 11 a 14 meses |
| Max (US$ 100 por mês, 5 vezes o Pro) | cerca de 1 tarefa por dia | cerca de 3 meses | 7 a 9 meses |
| Ultra (US$ 200 por mês, 10 vezes o Pro por semana, sem limite de 5 horas) | 1,3 a 1,5 tarefa por dia, com duas sessões | 2 a 2,5 meses | 6 a 7 meses |

## Perguntas (544 a 549)

**544.** **Notas fiscais antes das etapas 2 a 4.** Hoje a NF-e entra na etapa 5; até lá, a piloto digita cada nota no emissor atual
(dec. 297), durante as etapas 1 a 4. Proposta: fazer a etapa 5 logo depois da etapa 1 (ordem 0, 1, 5, 2, 3, 4, 6…), com a escolha
da API (tarefa 4.10) no início dela; as notas em lote pela carga entram quando a etapa 4 chegar. Depende do volume: quantas NF-e e
NFC-e a Mandey emite por mês? Recomendado, salvo se o volume for pequeno.

**545.** **Proteções do desenvolvimento no mesmo servidor.**
a) **Cota de disco do `dev`** (ex.: 50 GB, com as imagens e os volumes do Docker rootless), desde o início: um build ou um teste que
   encha o disco para o banco da produção.
b) **Hooks do Claude Code:** formatar com o ruff cada arquivo editado e rodar os testes rápidos antes de dar a tarefa por pronta,
   sem depender de lembrar.
Recomendado.

**546.** **Pendências de dados na implantação.** Os valores "sugerido" dos parâmetros (41), as categorias, os canais e os marcadores,
as contas bancárias e os caixas e os usuários e perfis entram como cadastro e são conferidos na virada (tarefa 1.42), sem segurar a
programação; só o que muda o código precisa de resposta antes da tarefa. Recomendado.

**547.** **Adiantar aqui, enquanto o servidor não fica pronto:** a) guia passo a passo das tarefas 0.1 a 0.5 (VPS, segurança, usuário
`dev` e Claude Code); b) modelo de dados da etapa 1 (tarefa 0.14, diagrama em Mermaid); c) protótipo navegável das telas principais
(tarefa 0.15), no tema aprovado, para testar com a equipe da Mandey. Recomendado.

**548.** **Roteiro de homologação por bloco:** ao fim de cada bloco da etapa 1, um roteiro curto para os usuários-chave — o que testar,
passo a passo, e o resultado esperado —, tirado dos testes da especificação, com espaço para anotar o problema. Supre em parte a ajuda,
retirada até o fim do projeto (dec. 513). Recomendado.

**549.** **Um e-mail só para o contador** com todas as dúvidas dele (`duvidas_em_aberto.md`), por prazo: antes da etapa 1
(vencimento do DAE, bonificação de fornecedor com custo zero e retenção sobre lucros), antes da etapa 2 (isenção nas vendas ao
governo), antes da tarefa 4.10 (MDF-e, pergunta 536) e na etapa 5 (o restante). Recomendado; o texto é preparado aqui.

## Pendências para iniciar

### Para a etapa 0 (agora)
- VPS Hostinger KVM 4 contratado? Domínio ou subdomínio do App (ex.: app.mandey.com.br) e se ele já está no Cloudflare.
- Conta do GitHub para o repositório privado e plano do Claude que vai rodar o Claude Code no servidor.
- Conta Google da empresa para o backup, com verificação em duas etapas.
- Providências da tarefa 0.12: e-mail do App na Hostinger, robô do Telegram e pedido de acesso à API do Inter de cada empresa (o
  banco costuma demorar; vale pedir já).

### Mudam o modelo ou o código da etapa 1 (responder antes da tarefa)
- Revisão fiscal: 534 a (alíquota do Simples do mês com as partes, tarefa 1.12), 537 a ("compra para" no cadastro do cliente, na
  etapa 1 ou só na 5), 538 d (número do pedido do cliente, tarefa 1.34) e 539 a (diferença de ICMS só na compra de fora da Bahia,
  tarefa 1.32 e Mapa de Cotação).
- Nota digitada "tipo 1" entendida como nota em papel modelo 1 ou 1-A (dec. 528): confirma?
- Controle da origem documental do estoque (proposto quando o estoque duplo foi recusado): incluir numa etapa futura ou descartar?

### Podem esperar
- Revisão fiscal: 534 b a e, 536 (antes da tarefa 4.10), 537 b e c, 538 a a c, e e f, 539 b a d, 540, 542 e 543 (etapa 5).
- Dono: marketplaces (etapa 7), portais além do Comprasnet.BA (etapa 2) e volume de notas (544 ou tarefa 4.10).
- Piloto: comissão das vendas de licitação (tarefa 4.7), taxas das maquininhas (etapa 3) e kit de habilitação das dispensas
  (etapa 2).

## Feito sem objeção
- O GitHub Actions também roda a conferência da documentação (`docs/ferramentas/conferir_docs.py`) (`arquitetura.md`, 6.8;
  tarefa 1.14).
- Banco e Redis de produção e homologação sem nenhuma porta publicada no servidor (nem em 127.0.0.1), e Redis com senha; a tarefa
  0.11 confere que o `dev` não consegue se conectar a eles (`arquitetura.md`, 6.3).
