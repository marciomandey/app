# Rotinas agendadas

Rodam no Celery beat (`worker` e `beat` na pilha). Horários no fuso de São Paulo; "dia útil" pelo service de feriados.

## Regras de toda rotina
- **Idempotente:** rodar duas vezes não duplica nada (aviso, título, estorno, bloqueio).
- Roda **por empresa**, só nas empresas com o módulo ligado; rotina de cadastro compartilhado roda uma vez para o sistema.
- Registra início, fim, quantidade processada, resultado e erro (`ExecucaoRotina`).
- Falha gera aviso na central de notificações do administrador e e-mail; três falhas seguidas ficam em destaque.
- Desligada na homologação quando envia avisos para fora (rotina `atualizar_homologacao`).

## Tela "Rotinas" (`core.ver_rotinas`)
Lista de rotinas com última execução, duração, resultado, próxima execução e o erro da última falha; botão "Executar agora";
histórico das últimas 30 execuções de cada uma.

## Catálogo

| Rotina | Quando | O que faz | Etapa |
| --- | --- | --- | --- |
| Bloqueio e desbloqueio por atraso | diária, 06:00 (e na hora do pedido) | Bloqueia cliente e grupo econômico com atraso acima do limite; desbloqueia o que foi bloqueado automaticamente e já foi pago | 1 |
| Avisos de vencimento | diária, 06:10 | Anexos e documentos, CNH, exame toxicológico, licenciamento, certificado A1, lotes perto do vencimento; tabela do IBPT (etapa 5) e alíquota do Simples do mês não informada (dec. 530) | 1 |
| Alerta do grupo econômico | diária, 06:20 (e a cada venda) | Aviso quando o uso passa de 80% do limite global | 1 |
| Reanálise de crédito | diária, 06:30 | Clientes com consulta Serasa antiga ou nunca feita | 1 |
| Feriados nacionais | anual, 1º de dezembro (e botão manual) | Importa os feriados do ano seguinte pela BrasilAPI | 1 |
| Limpeza | diária, 03:30 | Log de acesso com mais de 90 dias; fotos com mais de 5 anos (mensal) | 1 |
| Extrato do Inter | a cada 30 min, 7h às 20h, dias úteis | Importa o extrato para a conciliação | 3 |
| Cobranças pendentes no Inter | a cada 15 min | Consulta boletos e Pix sem aviso de pagamento (reserva caso o aviso não chegue) | 3 |
| Retorno do pagamento em lote | a cada 30 min | Baixa os títulos pagos pelo banco | 3 |
| Despesas e receitas recorrentes | diária, 05:00 | Gera os títulos previstos dentro do horizonte | 3 |
| Promessas de pagamento | diária, 07:00 | Promessa vencida volta ao topo da fila de cobrança | 3 |
| Conferência contábil | diária, 06:50 | Compara os saldos contábeis com títulos, estoque e contas financeiras; diferença gera aviso | 1 |
| Tarefas atrasadas | diária, 07:15 (e na hora) | Avisa o responsável e o gestor da equipe, uma vez por dia | 2 |
| PCEs aguardando resultado | a cada hora | Coloca na lista as PCEs encerradas há mais de 1 hora | 2 |
| Encerramento sem ganho | diária, 08:00 | PCE sem resultado em D+1 vira "sem ganho" | 2 |
| Cotações vencidas | diária, 05:10 | Marca cotações com mais de 15 dias | 2 |
| Orçamentos vencidos e parados | diária, 05:20 | Vence orçamentos; avisa orçamento parado há 7 dias | 1 |
| Pedidos e reservas parados | diária, 05:25 | Avisa pedido aprovado sem faturar e reserva sem saída além do prazo (dec. 488) | 1 |
| Situação do CNPJ | diária, 04:30 | Reconsulta pela BrasilAPI, em lotes pequenos, o CNPJ dos clientes com compra no período e consulta vencida (dec. 485); atualiza os sócios (dec. 507) | 1 |
| Comissões | diária, 05:30 (estorno por atraso); segunda, 06:00 (fechamento) | Estorna comissão de título vencido (modo por venda); monta o fechamento da semana | 4 |
| Canhotos pendentes | diária, 07:30 | Lista notas entregues sem comprovante | 4 |
| Notas em processamento | a cada 5 min | Consulta na API fiscal as notas enviadas sem retorno | 5 |
| Notas recebidas | a cada 2 horas | Busca notas emitidas contra o CNPJ e registra a ciência (dec. 540); avisa duplicata sem título e nota sem entrada há mais de `dias_aviso_nota_sem_entrada` dias | 5 |
| Notas a emitir | a cada hora | Avisa os pedidos na fila Notas a emitir há mais de `horas_aviso_nota_a_emitir` (dec. 514) | 5 |
| Ponto de pedido | diária, 05:00 | Recalcula o ponto de pedido e avisa o comprador | 6 |
| Lista do inventário rotativo | segunda, 05:50 | Monta a lista de contagem da semana pela curva ABC e avisa quem cuida do estoque (dec. 503) | 8 |
| CRM do cliente | diária, 05:40 | Status comercial, ciclo de compra (também por grupo de produto), temperatura, queda de compras, indicadores do Painel 360 (também ao faturar, dec. 455), score, carteira a vencer e vencida, lista do dia, aniversariantes | 7 |
| Metas diárias | diária, no horário do parâmetro | Avisa o gestor de quem está abaixo da meta do dia | 7 |
| Classificação ABC | mensal, dia 1, 04:00 | Curva ABC de produtos e clientes (Ouro, Prata, Bronze) | 7 |
| Logística | diária, 07:40 | Despachos sem comprovante além do prazo; manutenção preventiva por data | 8 |
| Orçado × realizado | diária, 06:40 | Aviso de categoria ou centro de custo perto de estourar | 9 |
| Relatórios agendados | conforme a agenda de cada um | Gera e envia por e-mail | 9 |
| Resumo diário de notificações | diária, 07:00 | Envia por e-mail ou Telegram o resumo dos eventos que cada usuário escolheu receber assim (dec. 448) | 1 |
| Painéis | a cada 15 minutos, das 06:00 às 20:00 | Pré-calcula os indicadores dos painéis de vendas e financeiro (dec. 455) | 9 |

Fora do Celery (no servidor, pelo `admin`): backup diário às 02:00, backup contínuo do banco a cada 15 minutos, cópia incremental
dos arquivos às 03:00 e teste mensal de restauração (`docs/arquitetura.md`, 6.6).
