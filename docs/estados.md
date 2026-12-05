# Situações e transições

Cada documento muda de situação **só pelo service do módulo**, nunca direto na view. Transição fora do diagrama é rejeitada.
Os diagramas usam Mermaid (o GitHub mostra como figura).

## Pedido de venda (`04_vendas.md`)
A **venda direta** de balcão (etapa 5) vai de Rascunho a Faturado na hora. O pedido segue o diagrama desde a **etapa 1**; até a etapa 4 ele sai
de Aprovado direto para Faturado (sem separação nem carga):

```mermaid
stateDiagram-v2
    [*] --> Rascunho
    Rascunho --> AguardandoAprovacao: confirmar com bloqueios
    Rascunho --> Aprovado: confirmar sem bloqueios (reserva)
    AguardandoAprovacao --> Aprovado: todos os bloqueios liberados
    Aprovado --> AguardandoEstoque: falta, aguardar completo
    AguardandoEstoque --> Aprovado: estoque chegou (revalida)
    Aprovado --> EmSeparacao: ordem de separação
    EmSeparacao --> Faturado: conferido e carga faturada (etapa 4 em diante)
    Aprovado --> Faturado: faturamento direto (etapas 1 a 3)
    Rascunho --> Cancelado
    AguardandoAprovacao --> Cancelado
    Aprovado --> Cancelado: libera a reserva
    AguardandoEstoque --> Cancelado
    Faturado --> Cancelado: estornos, com as baixas estornadas antes
```
- Corte gera um **pedido de saldo** novo ("SALDO PEDIDO N"), que nasce em Aguardando estoque, com as mesmas formas de pagamento
  na mesma proporção (dec. 287).
- Pedido não faturado cancelado com pagamento antecipado já recebido gera crédito do cliente (dec. 289). Pedido faturado com título
  baixado só é cancelado depois de estornada a baixa (dec. 290); **Cancelar e copiar** cria um pedido novo em Rascunho para o ajuste.
- Pendente Financeiro não é situação do pedido: é a marca do pedido de cliente bloqueado dentro da carga.
- Devolução não muda a situação do pedido faturado; fica no documento de devolução.

## Orçamento
```mermaid
stateDiagram-v2
    [*] --> Aberto
    Aberto --> Convertido: vira pedido
    Aberto --> Perdido: motivo obrigatório
    Aberto --> Vencido: rotina diária
```

## Viagem e romaneio (`08_logistica.md`)
```mermaid
stateDiagram-v2
    [*] --> EmMontagem
    EmMontagem --> PendenteFinanceiro: pedido de cliente bloqueado na carga
    PendenteFinanceiro --> EmMontagem: pedido liberado ou retirado
    EmMontagem --> Faturado: faturar carga (todos os pedidos)
    Faturado --> Fechado: conferência do carregamento
    Fechado --> EmRota: saída
    EmRota --> Finalizado: acerto concluído
    EmMontagem --> Cancelado
```
- A **viagem** reúne romaneios de uma ou mais empresas: Em montagem → Em rota → Em acerto → Finalizada (ou Cancelada).
  Ela só sai quando todos os romaneios estão Fechados e termina quando todos estão Finalizados.

## Parada (entrega do romaneio)
```mermaid
stateDiagram-v2
    [*] --> Pendente
    Pendente --> Entregue
    Pendente --> EntregaParcial: inicia devolução
    Pendente --> Recusada: inicia devolução
    Pendente --> RecusadaSemPagamento: mercadoria volta
    Pendente --> ClienteAusente: volta para "sem carga" como reentrega
```

## Título (`03_financeiro.md`)
```mermaid
stateDiagram-v2
    [*] --> Aberto
    [*] --> EmFaturaAberta: cliente com fatura agrupada
    EmFaturaAberta --> Agrupado: fatura gerada
    Agrupado --> EmFaturaAberta: fatura revertida (sem baixa)
    Aberto --> Parcial: baixa parcial
    Parcial --> Quitado: baixa ou ajuste do restante
    Aberto --> Quitado
    Quitado --> Parcial: estorno de baixa
    Quitado --> Aberto: estorno de todas as baixas
    Parcial --> Aberto: estorno de baixa
    Aberto --> Cancelado: sem baixa ativa, com motivo
    Aberto --> Renegociado
    Aberto --> Desdobrado
    Aberto --> Agrupado: agrupar títulos
```
- Baixa conciliada só é estornada depois de desfeita a conciliação.

## Devolução de venda
```mermaid
stateDiagram-v2
    [*] --> Rascunho
    Rascunho --> Aprovada: vendas.aprovar_devolucao
    Aprovada --> EmConferencia: mercadoria chega ao depósito
    EmConferencia --> Concluida: conferência do retorno (estoque, nota, crédito, estorno de comissão)
    Rascunho --> Cancelada
    Aprovada --> Cancelada
```

## Oportunidade de licitação (PCE) (`12_licitacoes.md`)
```mermaid
stateDiagram-v2
    [*] --> Nova
    Nova --> EmAnalise
    EmAnalise --> VamosParticipar
    EmAnalise --> NaoVamosParticipar
    VamosParticipar --> PropostaEnviada
    PropostaEnviada --> EmDisputa
    EmDisputa --> AguardandoResultado: 1 hora após o término
    AguardandoResultado --> EncerradaComGanho: itens ganhos importados
    AguardandoResultado --> EncerradaSemGanho: sem ganho ou D+1
    EncerradaSemGanho --> AguardandoResultado: resultado chegou depois
```

## Recebimento de mercadoria (`06_compras.md`)
- **Etapa 1 (entrada simples):** Digitado → Finalizado → Estornado.
- **Etapa 6:** Aguardando conferência → Conferindo → (Divergente →) Finalizado → Estornado.

## Pedido de compra
```mermaid
stateDiagram-v2
    [*] --> Rascunho
    Rascunho --> Aprovado
    Rascunho --> Rejeitado: motivo
    Rejeitado --> Rascunho: ajustado
    Aprovado --> ParcialmenteRecebido
    ParcialmenteRecebido --> Recebido
    ParcialmenteRecebido --> EncerradoComSaldo: motivo
    Aprovado --> Recebido
    Rascunho --> Cancelado
    Aprovado --> Cancelado: sem recebimento
```

## Tarefa (`14_tarefas.md`)
```mermaid
stateDiagram-v2
    [*] --> Aberta
    Aberta --> EmAndamento: assumir ou começar
    EmAndamento --> Aguardando: depende de outra pessoa
    Aguardando --> EmAndamento
    Aberta --> Concluida
    EmAndamento --> Concluida
    Aguardando --> Concluida
    Concluida --> EmAndamento: reaberta pelo solicitante, com motivo
    Aberta --> Cancelada
    EmAndamento --> Cancelada
    Aguardando --> Cancelada
```
- Encaminhar não muda a situação: troca o responsável e fica no histórico.

## Processo (workflow)
```mermaid
stateDiagram-v2
    [*] --> EmAndamento: iniciado à mão ou por evento
    EmAndamento --> EmAndamento: etapa concluída abre a próxima, reprovada volta à etapa definida
    EmAndamento --> Concluido: última etapa concluída
    EmAndamento --> Cancelado: com motivo
```

## Liberação por outro usuário (`11_configuracoes.md`, dec. 353 e 427)
```mermaid
stateDiagram-v2
    [*] --> Pedida: botão Pedir liberação, com motivo
    Pedida --> Aprovada: aprovador com a permissão (sino, Telegram ou código)
    Pedida --> Recusada: com motivo
    Pedida --> Expirada: 10 minutos sem resposta
    Aprovada --> Usada: a operação é gravada
    Aprovada --> Expirada: não usada em 10 minutos
```

## Demais situações
As situações abaixo são fixas no código (`TextChoices`); as regras de passagem estão na especificação indicada.
| Entidade (especificação) | Situações | Observação |
| --- | --- | --- |
| Reserva de estoque (05) | Ativa, Atendida, Liberada manualmente, Cancelada | Não expira sozinha |
| Inventário (05) | Aberto, Contando, Finalizado, Cancelado | |
| Transferência entre empresas (05) | Rascunho, Enviada, Recebida, Cancelada | |
| Cotação de compra (06) | Aberta, Encerrada, Cancelada | Encerrada ao escolher o vencedor, que vira pedido |
| Devolução ao fornecedor (06) | Rascunho, Emitida, Cancelada | |
| Documento fiscal (07) | Rascunho, Enviando, Autorizada, Rejeitada, Cancelada, Denegada, Inutilizada | |
| Documento gerencial (04) | Emitido, Cancelado | Um por pedido faturado; cancelado só com o cancelamento do pedido (dec. 511) |
| Ordem de separação (08) | Pendente, Em separação, Separada, Conferida, Cancelada | |
| Despacho por transportadora (08) | Aguardando coleta, Coletado, Entregue, Devolvido | |
| Cheque (03) | Em custódia, Depositado, Compensado, Devolvido, Reapresentado, Repassado a fornecedor, Resgatado | |
| Caixa (03) | Aberto, Fechado, Conferido | |
| Cobrança Pix (03) | Ativa, Paga, Cancelada, Expirada | Gerar de novo cancela a ativa no banco; paga, baixa os títulos (dec. 509) |
| Uso do crédito do cliente (03) | Reservado, Usado, Liberado | |
| Borderô (03) | Rascunho, Aprovado, Enviado, Concluído, Cancelado | Concluído com o retorno do banco; cancelado só antes do envio |
| Fatura agrupada (04) | Emitida, Quitada, Revertida | Revertida só sem baixa; os títulos de origem voltam para "em fatura aberta" |
| Fechamento de comissão (09) | Aberto, Fechado, Pago | Fechado não muda; ajuste vai para o próximo |
| Contrato ou ata (12) | Vigente, Encerrado, Rescindido | |
| Conta bancária ou chave Pix da pessoa (01) | Aguardando aprovação, Aprovada, Inativa | Fornecedor: pagamento só depois da carência |
| Aviso (11) | Aberto, Resolvido | Some sozinho quando a pendência é resolvida |
