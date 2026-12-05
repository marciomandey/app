# Especificação — Estoque (app `estoque`)

**App Django:** `estoque` · **Etapas:** 1; 5 (transferência entre empresas, com a nota); 8 (inventário rotativo programado)

Saldo por empresa e local, sempre na **unidade mínima** do produto, com custo médio e histórico de custo.
O **custo médio é único por produto em cada empresa**: o mesmo em todos os locais e lotes (não há custo por lote nem FIFO).
Movimentos por empresa (`EmpresaModel`). Quantidades em `Decimal(15,4)`; **custos unitários em `Decimal(15,6)`** (o estoque fica na unidade mínima, e item barato em caixa
grande perde precisão com menos casas); valores totais em `Decimal(15,2)`.
**Saldo nunca é editado direto**: muda só por movimentações, sempre em `transaction.atomic()`.
Separação, conferência e romaneio ficam em `08_logistica.md`.

## 1. Models (`EmpresaModel`)

| Model | Campos | Regras |
| --- | --- | --- |
| LocalEstoque | nome, tipo (Normal, **Avaria**, Em trânsito, **Em terceiros** — ex.: Full do Mercado Livre, etapa 7), padrao (bool), ativo | Ex.: Depósito, Loja, Avarias. Um padrão por empresa. Saldo em local de Avaria **não entra no disponível** para venda |
| Lote | produto, numero, data_fabricacao (opcional), data_validade (obrigatória se o produto controla validade) | Só para produtos com `controla_lote`. Único por (empresa, produto, numero) |
| Saldo | produto, local, lote (vazio se o produto não controla lote), **quantidade (físico)**, **reservado**, atualizado_em | Único por (produto, local, lote); atualizado só pelo `services.py`. **Disponível = físico − reservado** |
| CustoProduto | produto, quantidade_total, custo_medio, atualizado_em | Único por (empresa, produto); **custo médio do produto na empresa**, igual em todos os locais e lotes; atualizado só pelo `services.py` |
| Movimentacao | data_hora, produto, local, lote, tipo, quantidade (+/−), custo_unitario, saldo_apos (total do produto na empresa), custo_medio_apos, origem (Venda, Compra, Devolução de cliente, Devolução a fornecedor, Bonificação, Ajuste, Transferência, Transferência entre empresas, Inventário, Estorno), referência, usuario, motivo | Nunca apagada; estorno gera movimentação contrária |
| Reserva | produto, local, lote (opcional), quantidade, pedido de venda (item), situacao (Ativa, Atendida, Liberada manualmente, Cancelada), criada_em, liberada_por, liberada_em, motivo | Controla o que está comprometido com pedidos |
| Inventario | tipo (Geral, Rotativo), data, local, filtro usado (grupo, marca, curva ABC, lista de produtos), situacao (Aberto, Contando, Finalizado, Cancelado), responsavel | |
| InventarioItem | inventario, produto, lote, quantidade_sistema, embalagens_contadas, unidades_contadas, quantidade_contada (calculada), diferenca, recontagem (bool) | |
| (Inventário) | importação da contagem por arquivo do coletor (decisão 182): CSV ou TXT com código do produto, código de barras ou SKU e quantidade; linhas não reconhecidas são listadas | A contagem importada continua cega e pode ser corrigida antes de finalizar |
| TransferenciaEmpresas | numero, empresa_origem, empresa_destino, itens, situacao (Rascunho, Enviada, Recebida, Cancelada), nota fiscal vinculada | Ver regra abaixo |

## 2. Regras

### Saldo, reserva e disponível
- **Físico:** o que está no depósito. **Reservado:** comprometido com pedidos aprovados. **Disponível:** físico − reservado.
- **Pedido aprovado reserva** o estoque dos itens; a venda só considera o **disponível**.
- A reserva é baixada quando o pedido é faturado (vira saída) e liberada quando o pedido é cancelado.
- **A reserva não expira sozinha** (decisão 2026-11-15); a que passa de `dias_reserva_sem_saida` dias sem saída fica em destaque no
  painel e gera aviso (dec. 488). O controle é feito no **painel de reservas**: todas as reservas ativas,
  por produto, pedido, cliente, vendedor e **idade da reserva** (dias), com destaque para as mais antigas. Quem tem
  `estoque.liberar_reserva` desfaz a reserva **manualmente**, informando o motivo; o pedido volta para Aguardando estoque
  e a liberação entra na auditoria de ações sensíveis.
- **Estoque negativo:** bloqueado, salvo parâmetro da empresa. O disponível nunca fica negativo por reserva.
- **Concorrência:** `select_for_update` no saldo, para dois pedidos simultâneos não reservarem a mesma unidade.
- **Estoque das outras empresas** (dec. 508; tarefa 10.0, antes da segunda empresa, dec. 554): a consulta de saldo e o item do pedido mostram, só para consulta, o disponível do
  produto nas outras empresas liberadas para o usuário (selector próprio, exceção controlada, arquitetura 2.3); empresa sem acesso
  não aparece. A venda continua na empresa ativa, e levar a mercadoria de uma empresa para a outra segue a transferência (tarefa 5.5).

### Custo (precisão histórica)
- **Entrada (compra):** recalcula custo médio = (quantidade total na empresa × custo médio atual + qtd entrada × custo entrada) ÷
  (quantidade total + qtd entrada). A quantidade total soma todos os locais e lotes do produto na empresa.
- **Transferência entre locais** e troca de lote não mudam o custo médio.
- Entradas, saídas, ajustes e inventário geram o lançamento contábil pelo custo do dia (`16_contabilidade.md`).
  O custo de entrada é o custo da embalagem ÷ fator, com frete e despesas rateados.
- **Bonificação de fornecedor** (dec. 261): a mercadoria recebida em bonificação entra com **custo zero** e entra no cálculo do
  custo médio (dilui o custo). Não gera título a pagar.
- **Saída (venda):** usa o custo médio do momento e não o altera.
- **Toda movimentação grava o custo unitário e o custo médio daquele instante.** Cada item faturado guarda o
  **custo médio do dia da venda** (`custo_unitario_na_venda`), que nunca mais muda: é ele que alimenta margem, comissão,
  rentabilidade e DRE.
- **Custo em qualquer data:** consulta do custo médio e do saldo de um produto numa data passada, pelo histórico de movimentações.
- **Não existe lançamento retroativo:** a movimentação recebe a data e hora em que é lançada. Correções são feitas com
  movimentação nova (ajuste ou estorno), para o custo histórico nunca ser reescrito.
- Devolução de cliente volta ao estoque pelo custo que saiu na venda original.

### Demonstrativo e recálculo do custo médio (decisões 183 e 211)
- **Demonstrativo de custo** (tela "Custo médio do produto", por empresa e período): movimento a movimento — data, origem, quantidade,
  custo unitário da entrada, saldo antes e depois, custo médio antes e depois, a conta feita
  ((saldo × custo atual + qtd × custo entrada) ÷ (saldo + qtd)) e, nas **vendas faturadas, o custo do dia da venda** usado na margem.
  Exporta para Excel. Só para quem tem `ve_custo`.
- **Recálculo desde uma data:** o usuário corrige o custo de uma entrada (ou informa o custo médio correto num dia) e o sistema refaz o
  demonstrativo **daquela data em diante**, em ordem cronológica: novo custo médio após cada entrada e novo custo de cada saída. As
  **vendas faturadas** passam a gravar o custo do dia delas já corrigido (`custo_unitario_na_venda`), e com ele a margem, a
  rentabilidade e o CMV do DRE. Devoluções de cliente acompanham o custo da venda de origem.
- **Prévia obrigatória:** antes de confirmar, mostra os movimentos e vendas afetados, o custo e a margem antes × depois, a diferença no
  CMV por mês e o valor do estoque.
- **Limites:** a data de início tem de ser **posterior à trava de movimentação** da empresa (`11_configuracoes.md`) e a um mês já fechado
  no DRE; permissão `estoque.recalcular_custo`; motivo obrigatório; `LogAcaoSensivel`.
- **Transferência entre empresas** no período: o custo corrigido segue para a empresa de destino e o recálculo continua lá
  (o usuário precisa ter acesso às empresas afetadas; a prévia lista quais são).
- **Histórico:** cada recálculo fica registrado (`RecalculoCusto`: produto, empresa, data de início, motivo, usuário, e os valores
  anteriores e novos de cada movimento e item de venda). Nada é apagado.
- **Comissões já fechadas não mudam** (a base da comissão não usa o custo). Bloqueios e liberações de margem já feitos ficam como estão.
- Tudo numa transação (`transaction.atomic()`), com o produto bloqueado para novas movimentações enquanto recalcula.

### Lote e validade (opcional por produto)
- Produto **sem** `controla_lote`: movimenta normalmente, sem lote.
- Produto **com** `controla_lote`: toda entrada informa o lote (e a validade, se `controla_validade`); toda saída indica o lote.
- **FEFO:** na reserva e na separação, o sistema sugere o lote com validade mais próxima; trocar o lote exige `estoque.trocar_lote`.
- Lote vencido não pode ser vendido; aparece em relatório próprio e na central de notificações.
- Aviso de vencimento próximo (dias de antecedência nos parâmetros da empresa).
- Rastreabilidade: de um lote, listar todas as notas de entrada e todos os clientes que o receberam.

### Movimentações internas
- **Transferência entre locais** da mesma empresa: saída de um, entrada no outro, mesmo custo e mesmo lote.
- **Ajuste manual:** exige `estoque.ajustar_estoque` e motivo obrigatório.
- **Estoque de avaria** (decisão 76): produto avariado, vencido ou devolvido sem condição de venda é transferido para o local de
  Avaria, com motivo (avaria no transporte, no depósito, vencimento, devolução, outro). De lá, sai por **descarte** (baixa com
  custo, motivo e, quando exigido, nota fiscal de baixa — regra validada com o contador), por **devolução ao fornecedor** ou por
  retorno ao estoque normal após reavaliação.
- Relatório de **perdas** por período, motivo, produto, grupo e fornecedor, com o valor a custo; as perdas entram no DRE.
- **Kits:** movimentam os componentes, não o kit. Serviços e produtos com `controla_estoque = não` não movimentam.

### Transferência entre empresas
- Envio: baixa o estoque na empresa de origem e gera o documento fiscal de saída (`07_fiscal.md`).
- Recebimento: a empresa de destino dá entrada a partir da nota, com conferência.
- Entre **matriz e filial** (mesma raiz de CNPJ) é transferência; entre **empresas de CNPJ diferente** é venda e compra entre
  elas, com título a receber numa e a pagar na outra.
- **O preço da transferência é o custo médio** do produto na empresa de origem, no momento do envio (decisão 2026-11-15).
  A regra fiscal é validada com o contador.
- O usuário precisa ter acesso às duas empresas, ou o recebimento é feito por um usuário da empresa de destino.

### Inventário
- **Geral:** todos os produtos de um local. **Rotativo:** parte dos produtos (por grupo, marca, curva ABC ou lista),
  sem parar a operação; o sistema sugere o que contar, priorizando o que não é contado há mais tempo.
- **Contagem por embalagem padrão:** o contador digita **X embalagens + Y unidades** (ex.: 3 CX + 5 UN); o sistema converte
  para unidades pelo fator da embalagem padrão de contagem. Produto sem embalagem padrão é contado só em unidades.
- A folha de contagem **não mostra a quantidade do sistema** (contagem cega).
- Divergência acima da tolerância (`tolerancia_inventario_percentual`) pede **recontagem** antes de finalizar.
- Congela a quantidade do sistema na abertura; ao finalizar, gera ajustes só das diferenças, com o custo médio do momento.
- **Inventário de abertura** (implantação, dec. 293): o saldo inicial vem de um inventário geral contado na véspera da virada; os
  ajustes entram pelo custo importado do sistema atual, que já é o custo médio inicial do produto (`13_implantacao.md`).
- Durante o inventário, os produtos em contagem ficam bloqueados para movimentação (no rotativo, só os itens da lista).
- **Rotativo programado** (dec. 503, etapa 8): toda segunda-feira, a rotina monta a lista de contagem da semana pela curva ABC de
  produtos (a mesma do relatório e do filtro do rotativo): classe A a cada `dias_contagem_curva_a` dias, B a cada
  `dias_contagem_curva_b` e C a cada `dias_contagem_curva_c` (produto sem classe conta como C), com os mais atrasados primeiro, até
  `limite_itens_contagem_semana` itens; quem cuida do estoque recebe o aviso e abre o inventário rotativo com a lista.
- **Acurácia do estoque** (dec. 503): itens contados com a contagem final dentro da tolerância (`tolerancia_inventario_percentual`)
  ÷ itens contados, por inventário e por período.

## 3. Telas
- Consulta de saldo por produto, local e lote: **físico, reservado e disponível**, em unidades e em embalagem padrão,
  com custo médio, último custo e valor total; detalhe das reservas (qual pedido reservou); e o disponível nas outras empresas
  liberadas para o usuário (dec. 508, a partir da tarefa 10.0).
- **Painel de reservas**, com liberação manual.
- **Kardex do produto** (dec. 344), em tela e relatório (PDF e Excel): toda a movimentação de um produto na empresa (a ativa ou outra
  liberada), com filtros por local, lote e período. Saldo anterior no início do período; por movimento: data e hora, tipo e origem
  (compra, venda, devolução, bonificação, ajuste, inventário, transferência, estorno), documento com link, pessoa, usuário e motivo,
  entrada, saída e saldo em unidades (e na embalagem padrão), custo unitário, custo médio após o movimento, valor do movimento e do
  saldo; totais no rodapé. Custos e valores só para quem tem a opção "vê custo". Consulta de custo em uma data.
- **Origem documental no Kardex** (dec. 550): cada movimento mostra o documento que o acompanha — na entrada, a nota do fornecedor
  (NF-e, nota em papel modelo 1 ou 1-A ou de produtor) ou nenhuma; na saída, o documento gerencial e, a partir da etapa 5, a NF-e
  ou a NFC-e. Um painel de controle no mesmo formato filtra e totaliza por situação no período (com documento fiscal, só
  gerencial, sem documento), com o link para regularizar (Notas a emitir na saída; a nota do fornecedor na entrada). O estoque é
  um só: o painel não cria saldo separado.
- Ajuste, transferência entre locais, transferência entre empresas.
- Inventário geral e rotativo: abertura, folha de contagem, digitação, recontagem e fechamento.
- Lotes: posição por validade, vencidos e a vencer, rastreabilidade.
- Relatórios: posição de estoque, abaixo do estoque mínimo, curva ABC, valor do estoque, giro, produtos sem movimento, acurácia do
  estoque (dec. 503).

## 4. Testes obrigatórios
- Kardex: saldo anterior + entradas − saídas = saldo final, igual à consulta de saldo; cada linha mostra o custo gravado no movimento;
  usuário sem "vê custo" não vê custos nem valores.
- Kardex mostra o documento de cada movimento; o painel da origem documental totaliza com documento fiscal, só gerencial e sem
  documento, e a soma bate com o Kardex do período (dec. 550).
- Custo médio correto após entradas com custos diferentes; saída não altera o custo médio.
- Produto em dois locais e dois lotes tem um só custo médio na empresa; transferência entre locais não o altera.
- Item faturado guarda o custo médio do momento e ele não muda com entradas posteriores.
- Consulta de custo em data passada devolve o custo daquela data.
- Reserva reduz o disponível sem alterar o físico; faturar baixa físico e reserva; cancelar libera a reserva.
- Reserva antiga continua ativa até ser liberada manualmente; liberar exige permissão e motivo, devolve o disponível e põe o pedido em Aguardando estoque.
- Transferência entre empresas usa o custo médio da origem no momento do envio.
- Saldo em local de Avaria não aparece como disponível nem pode ser reservado; descarte baixa o estoque pelo custo e exige motivo.
- Dois pedidos simultâneos não reservam mais que o disponível.
- Saída sem saldo é rejeitada quando estoque negativo não é permitido.
- Produto sem controle de lote movimenta sem lote; produto com controle exige lote; validade obrigatória quando controla validade.
- FEFO sugere o lote que vence primeiro; lote vencido não pode ser vendido.
- Contagem de 3 embalagens (fator 12) + 5 unidades = 41; divergência acima da tolerância exige recontagem.
- Inventário rotativo bloqueia só os produtos da lista; inventário finalizado gera ajustes só das diferenças.
- Estorno devolve quantidade e custo corretamente; kit baixa os componentes nas quantidades corretas.
- Transferência entre empresas baixa a origem e só entra no destino após o recebimento.
- Saldo de uma empresa não é visto nem alterado por usuário sem acesso a ela.
- Recálculo desde uma data: vendas faturadas depois da data passam a ter o custo do dia corrigido; vendas antes da data não mudam.
- Recálculo com início na trava de movimentação ou antes, ou em mês fechado, é rejeitado; sem permissão ou sem motivo, também.
- Recálculo grava os valores anteriores; refazer o cálculo sobre os dados corrigidos dá o mesmo resultado (idempotente).
- Transferência entre empresas no período leva o custo corrigido à empresa de destino.
- Demonstrativo recalcula o custo médio de cada movimento igual ao gravado e mostra nas vendas o custo do dia.
- Importação da contagem soma linhas repetidas do mesmo produto e lista os códigos não encontrados.
- Entrada bonificada com custo zero: 10 un a R$ 10 + 10 un bonificadas = custo médio R$ 5; não gera título.
- Rotativo programado: a lista da semana traz só os produtos com a contagem vencida pela classe, os mais atrasados primeiro, até o
  limite; acurácia = itens dentro da tolerância ÷ itens contados.
- Estoque das outras empresas (tarefa 10.0): usuário sem acesso à empresa B não vê o saldo dela; com acesso, vê o disponível e não movimenta nada.

## 5. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
Fora do escopo deste módulo: marcação "pode vender" por local, aceite na transferência entre locais e dupla contagem obrigatória
no inventário (dec. 179 a 181); número de série; endereçamento de depósito.
