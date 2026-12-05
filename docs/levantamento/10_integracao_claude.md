# Levantamento 10 — Integração do App com o Claude (2026-11-18)

Pedido do dono: analisar como integrar o sistema ao Claude para automatizar rotinas e gerar relatórios com análises mais detalhadas.
Situação: **adiado em 2026-11-18** — o dono vai repensar a integração no futuro (tarefa 11.8). Nada daqui entra nas etapas atuais.

## Princípio
O App continua sendo a fonte dos números: cálculos, bloqueios, baixas e rotinas que mexem em dados ficam no próprio App (Celery),
sem IA. O Claude entra para **ler, explicar, resumir e extrair**: escreve análises a partir dos números que o App calculou, responde
perguntas sobre os dados e lê documentos. Nada é gravado pela IA sem alguém conferir.

## Formas de integrar
| Forma | Como funciona | Bom para | Cuidados |
| --- | --- | --- | --- |
| **A. Análises geradas no App (API do Claude)** | Uma rotina do App monta os números (agregados), envia à API com um roteiro fixo e recebe o texto da análise; o App guarda e mostra o relatório ou envia por e-mail | Análise do mês, resumo da manhã, análise do cliente, explicação de variações | Custo por uso (baixo); dado sai para a Anthropic; falha da API não pode travar o relatório |
| **B. Conector do App no Claude (MCP, só leitura)** | O App publica consultas prontas (vendas, títulos, estoque, clientes); quem tem conta no Claude conecta e pergunta livremente no Claude (web, desktop, celular), que monta tabelas, painéis e documentos | Perguntas livres do dono e da diretoria; painéis sob medida; cruzar com Gmail e Drive | Endereço público com login por usuário (OAuth); as mesmas permissões e empresas do App; registro de cada consulta |
| **C. Leitura de documentos (API do Claude)** | O usuário envia um PDF ou foto; o Claude extrai os dados; o App mostra para conferir antes de gravar | Boleto e nota no contas a pagar; edital e termo de referência nas licitações | Sempre com conferência humana |
| **D. Rotinas do Claude fora do App** | Tarefas agendadas no próprio Claude, usando o conector (B) e o Gmail ou o Drive | Relatório semanal por e-mail sem programar no App | Dependem do plano e da conta de quem agenda; não servem para rotina crítica |

Já existe um caso do tipo D: a coleta do Comprasnet.BA é feita por uma rotina do Claude no Windows, e o App só importa as planilhas.

## O que recomendo (em ordem)
1. **Forma A primeiro**, quando a piloto tiver 2 ou 3 meses de dados:
   - **Análise do mês:** vendas, margem por grupo, cliente, vendedor e rota, curva ABC, clientes que pararam de comprar, inadimplência,
     estoque parado e ruptura, devoluções; com os destaques, as causas prováveis e o que merece ação.
   - **Resumo da manhã** por e-mail: pedidos bloqueados, títulos a vencer e vencidos, vendas de ontem contra a meta, o que mudou.
   - **Análise do cliente** no Painel 360 e um **resumo para quem libera crédito** na fila de aprovação (quem decide é o aprovador).
   - **"Por que mudou?"**: explicar a variação de margem, de venda ou de custo entre dois períodos.
2. **Forma C** onde poupa digitação: boleto ou nota em PDF no contas a pagar (etapa 3) e edital ou termo de referência das dispensas
   (etapa 2).
3. **Forma B** depois, para o dono e a diretoria fazerem perguntas livres. Exige conta no Claude para quem usa e um endereço do App
   aberto para o Claude, só leitura.
4. **Forma D** só como complemento da B.

## Acesso direto ao banco (pergunta do dono)
**É possível** criar um usuário do PostgreSQL só de leitura e deixar o Claude escrever as consultas (SQL). **Nas tabelas do sistema,
não é recomendado:**
- passa por cima das regras do App: empresas liberadas para cada usuário, "vê custo, margem e resultado", dados pessoais;
- SQL nas tabelas do sistema erra com facilidade (cancelados, estornos, embalagem × unidade, custo do dia), e o número parece certo;
- **gravar direto no banco** (pedido, despesa) pularia bloqueios, reservas, trava de movimentação, auditoria e numeração: nunca;
- o banco não fica exposto na internet (arquitetura 6.3); abrir a porta ou levar a senha da produção para um computador cria risco.

**Recomendado: o mesmo resultado por dentro do App, pelo conector (forma B):**
| Rotina | Como fica |
| --- | --- |
| Gerar relatórios; analisar vendas e financeiro | Leitura de uma **área de análise** do banco: visões (views) já com as regras do negócio (só faturados, sem cancelados, custo do dia, quantidades em unidades e embalagens) e sem CPF, telefone, e-mail ou endereço. O Claude pode escrever SQL **só de leitura** nessas visões, com tempo máximo e limite de linhas; a consulta vem sempre filtrada pelas empresas liberadas do usuário, e a resposta mostra o SQL usado. Os relatórios de rotina continuam na forma A (agendados) |
| Lançar pedido | Ferramenta do conector que cria o pedido em **Rascunho** pelo mesmo service do App (canal "Claude"); o usuário confere e confirma no App, e o pedido segue bloqueios e aprovação normais |
| Lançar despesa | Ferramenta que cria o título a pagar **a conferir**, a partir do texto ou do PDF do boleto ou da nota (forma C); o financeiro confere e grava no App |

Nas ferramentas que lançam: só rascunho, mesmas permissões do usuário (login por usuário), registro de cada chamada. Um e-mail ou PDF
pode trazer instrução escondida para o Claude; por isso nada vira definitivo sem conferência no App.

## Regras propostas (entram na arquitetura depois das respostas)
- **Números vêm do App:** a IA recebe tabelas já calculadas e só escreve a análise; o relatório mostra os números do App, não os
  da resposta da IA.
- **Dados mínimos:** agregados por cliente, produto, grupo e período; sem CPF, telefone, e-mail ou endereço.
- **Mesmas permissões:** respeita "vê custo", "vê margem" e "vê resultado" e as empresas liberadas de quem pede ou recebe.
- **Rastreável:** cada análise guarda modelo, versão do roteiro (prompt), dados enviados, tokens e custo.
- **Limite de gasto mensal** por parâmetro; ao atingir, as análises param e o administrador é avisado.
- **Falha da IA** não impede o relatório: ele sai sem a parte escrita, que é refeita depois.
- **Homologação** sem chamada real à API (ou com chave de teste e limite baixo); testes com respostas simuladas, como as outras
  integrações.
- **Desenvolvimento:** o Claude Code continua sem dados reais; a integração com dados reais só existe na produção.
- **Conector (forma B):** somente leitura, login por usuário (OAuth), consultas prontas com limite de linhas, registro de cada
  consulta; nada de SQL livre no banco.

## Custo e dados
- A API cobra por volume de texto (tokens). Pelos preços publicados, uma análise mensal detalhada custa centavos de dólar, e resumos
  diários, poucos dólares por mês. O processamento em lote (rotinas da madrugada) tem 50% de desconto.
- Pela política da Anthropic, os dados enviados pela API não são usados para treinar modelos sem autorização expressa; cada recurso
  tem o seu prazo de retenção (o processamento em lote guarda por 29 dias).
- O conector (forma B) funciona em todos os planos do Claude, mas o servidor precisa estar acessível pela internet; nos planos
  Team e Enterprise, só os administradores da organização adicionam o conector.

## Outras ideias, para depois
Sugestão de categoria do plano de contas na conciliação do extrato (etapa 3) · mensagem de cobrança personalizada (etapa 3) ·
explicação da sugestão de compra (etapa 6) · análise dos resultados das licitações (preços vencedores e taxa de vitória) ·
resumo semanal das ações sensíveis (descontos, liberações, estornos) para o dono · revisão de cadastros (duplicados, dados incompletos).

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 309 | Análises geradas no App (forma A) | Adiado: repensar no futuro | `plano_construcao.md` (11.8) |
| 310 | Momento da integração | Adiado: repensar no futuro | `plano_construcao.md` (11.8) |
| 311 | Leitura de documentos (forma C) | Adiado: repensar no futuro | `plano_construcao.md` (11.8) |
| 312 | Resumo do cliente na liberação de crédito | Adiado: repensar no futuro | `plano_construcao.md` (11.8) |
| 313 | Conector do App no Claude com área de análise | Adiado: repensar no futuro | `plano_construcao.md` (11.8) |
| 314 | Biblioteca oficial da Anthropic | Adiado: repensar no futuro | `plano_construcao.md` (11.8) |
| 315 | Pedido e despesa lançados pelo Claude como rascunho | Adiado: repensar no futuro | `plano_construcao.md` (11.8) |

## Perguntas feitas (para quando o assunto voltar)
309. Começar pela forma A (análise do mês, resumo da manhã, análise do cliente e "por que mudou?")?
310. Em que momento: logo depois da etapa 3, com 2 ou 3 meses de dados da piloto, ou junto com a controladoria (etapa 9)?
311. Leitura de documentos (forma C): boleto e nota em PDF no contas a pagar e edital nas licitações?
312. Resumo do cliente para quem libera crédito na fila de aprovação (só informativo)?
313. Conector do App no Claude (forma B) com a área de análise: SQL só de leitura nas visões, filtrado pelas empresas do usuário e
     sem dados pessoais? Quem usa precisa de conta no Claude.
314. Aprovar a biblioteca oficial da Anthropic para Python (`anthropic`) para chamar a API? A alternativa é usar o `httpx`, já aprovado.
315. Lançar pedido e despesa pelo Claude como **rascunho**, confirmado depois no App?

## Fontes
- Preços e desconto do lote: [Claude — Pricing](https://platform.claude.com/docs/en/about-claude/pricing).
- Conectores (MCP remoto): [Get started with custom connectors using remote MCP](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp).
- Retenção e uso dos dados da API: [API and data retention](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention).
