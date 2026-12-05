# Especificação — Logística: rotas, separação, conferência e entrega (app `logistica`)

**App Django:** `logistica` · **Etapas:** 4; 8 (logística avançada e frota)

Do pedido aprovado até a mercadoria entregue. Movimentos por empresa (`EmpresaModel`); rotas compartilhadas (`CompartilhadoModel`).
Saldos, lotes e inventário ficam em `05_estoque.md`. Sem endereçamento estruturado: a separação usa a localização em texto do produto.

## 1. Rotas (`CompartilhadoModel`)
| Model | Campos | Regras |
| --- | --- | --- |
| Rota | nome, descrição, cidades/bairros atendidos (texto), dias de entrega (segunda a sábado), responsável (vendedor ou representante, opcional), ativo | Usada na venda (agenda do televendas) e na entrega (romaneio) |

O cliente é ligado à rota no cadastro (aba Comercial), com sequência e dia de visita (`01_cadastro_pessoas.md`).
O pedido herda a rota do cliente e pode ser trocado de rota.

## 2. Separação (picking) — `EmpresaModel`
| Model | Campos |
| --- | --- |
| OrdemSeparacao | numero, tipo (por pedido ou **por carga**: vários pedidos juntos), pedidos, separador, situação (Pendente, Em separação, Separada, Conferida, Cancelada), início e fim |
| OrdemSeparacaoItem | produto, lote (sugerido por FEFO), localização (texto do produto), quantidade pedida (em embalagens + unidades), quantidade separada, motivo do corte |

Regras:
- Gerada a partir de pedidos **Aprovados** (com reserva feita). Pode agrupar por rota ou por data de entrega.
- A lista de separação sai **ordenada pela localização** do produto, mostrando embalagens + unidades (ex.: 2 CX + 4 UN).
- Separação por carga soma os produtos de vários pedidos; a divisão por pedido acontece na conferência.
- **Corte:** se faltar produto, o separador informa a quantidade encontrada e o motivo; o item cortado libera a reserva
  e o pedido segue a regra de corte definida em `04_vendas.md`.
- Trocar o lote sugerido exige permissão; lote vencido não pode ser separado.

## 3. Conferência (packing) — `EmpresaModel`
`Conferencia`: ordem de separação, pedido, conferente (diferente do separador, quando o parâmetro exigir), volumes, peso, situação.
- Conferência **por leitura de código de barras** (produto ou embalagem) ou digitação; **cega**: o conferente não vê a quantidade esperada.
- Divergência (produto errado, quantidade a mais ou a menos, lote diferente) bloqueia a liberação até ser corrigida ou aprovada.
- Ao concluir: registra **quantidade de volumes** e peso, imprime etiquetas de volume (cliente, pedido, volume X de Y, rota)
  e libera o pedido para faturamento.
- Só pedido conferido pode ser faturado (`exige_conferencia_antes_faturar` desligado dispensa a conferência na empresa).

## 4. Tipos de entrega (decisão 2026-11-15)
O pedido informa o tipo de entrega, que define o caminho depois da conferência:
| Tipo | Como funciona |
| --- | --- |
| **Frota própria** | Vai para o **romaneio**, com veículo e motorista da empresa; MDF-e quando exigido |
| **Terceirizado** (freteiro contratado) | Também vai para o romaneio, com veículo e motorista do terceiro (cadastrados na pessoa do terceiro). Duas modalidades (decisão 212): **frete fechado** — valor combinado e final, gera o título a pagar na saída; **frete variável** — gera um **adiantamento de viagem** na saída e o valor final é fechado no retorno (título = total − adiantamento) |
| **Transportadora** | **Despacho:** transportadora, data da coleta, volumes, peso, valor do frete (lançado manualmente; vira título a pagar e despesa da venda **só em pedido CIF**), número do conhecimento e código de rastreio; **prazo de entrega** (pelo prazo da transportadora para a cidade); situação (Aguardando coleta, Coletado, Entregue, Devolvido). Sem romaneio |
| **Cliente retira** | **Retirada:** fila de pedidos prontos; na entrega registra-se quem retirou (nome, documento, placa) e a data e hora. Sem romaneio |

## 5. Romaneio de carga — `EmpresaModel`
| Model | Campos |
| --- | --- |
| Viagem | numero, data de saída, veículo, motorista, ajudantes, romaneios (de **uma ou mais empresas**), km inicial e final, situação (Em montagem, Em rota, Em acerto, Finalizada, Cancelada — `docs/estados.md`), custo total. Decisão 216: o mesmo caminhão leva pedidos de várias empresas; a capacidade é conferida pela soma dos romaneios e o custo da viagem é rateado entre as empresas (por peso ou valor). `CompartilhadoModel`; cada romaneio continua sendo da sua empresa |
| Romaneio | numero, viagem, data de saída, rota, veículo, motorista, ajudantes, situação (Em montagem, **Pendente financeiro**, Faturado, Fechado, Em rota, Finalizado, Cancelado), km inicial e final, totais (pedidos, volumes, peso, **volume em m³**, valor), MDF-e vinculado |
| RomaneioEntrega | romaneio, **sequência de entrega**, pedido/nota fiscal, cliente, endereço, volumes, peso, valor, forma de recebimento, situação (Pendente, Entregue, Entrega parcial, Recusada, Cliente ausente, Reentrega), data e hora, recebedor (nome e documento), observação, foto do canhoto (anexo) |

Regras:
- Usado nas entregas com frota própria e com terceirizados. Peso ou volume (m³) acima da capacidade do veículo **bloqueia** a carga;
  liberar exige `logistica.liberar_excesso_carga`, com motivo (decisões 138 e 215). A conferência soma todos os romaneios da viagem.
- **A carga é montada antes de faturar** (decisão 141): o romaneio reúne **pedidos aprovados**, por caminhão e rota. Ordem:
  montar a carga → separar (por carga ou por pedido) → conferir → **Faturar carga** → fechar → saída.
- **Faturar carga:** fatura todos os pedidos conferidos do romaneio de uma vez. Cada pedido é faturado na sua própria transação
  (títulos, estoque e documento gerencial); o que falhar fica listado para corrigir, sem desfazer os demais. A carga considera
  sempre o documento gerencial (dec. 535): a nota fiscal, quando o tipo de nota do pedido pedir, sai em seguida e não segura a
  carga; rejeitada ou não enviada, vai para Notas a emitir (`07_fiscal.md`).
- O romaneio só é **fechado** quando todos os pedidos estão faturados; pedido que não vai seguir é retirado da carga antes
  (volta para "sem carga"). Incluir ou retirar pedido depois de faturado exige `logistica.alterar_carga_faturada`.
- **Pendente Financeiro** (decisão 142): pedido de **cliente bloqueado** (`04_vendas.md`) pode entrar na carga em montagem e aparece
  marcado como PF; a carga fica na situação Pendente financeiro e **não pode ser faturada nem fechada** enquanto houver PF.
  Resolve-se liberando o pedido (quem tem a permissão) ou retirando-o da carga.
- **Roteirização manual** (decisão 2026-11-15): a ordem de entrega começa pela sequência do cliente na rota e pode ser
  reordenada arrastando. Cada parada tem o botão "Abrir no Maps" (link do endereço). Roteirização automática: fase futura.
- Impressões: romaneio (ordem de carregamento inversa à de entrega), lista de entregas para o motorista, recibos.
- **MDF-e na etapa 5** (dec. 536; exigido nas entregas com a frota própria): gerado a partir do romaneio (viagem, veículo, motorista,
  notas, peso e valor) quando as notas da carga são emitidas; motorista com CNH ou exame toxicológico vencido não pode ser escolhido (decisão 197).
- **Retorno (acerto do romaneio):** para cada entrega, informa-se o resultado; entrega recusada ou parcial inicia a
  **devolução** (`04_vendas.md`), com a nota de entrada de retorno de mercadoria não entregue (dec. 540); recebimentos em dinheiro ou cheque trazidos pelo motorista são lançados no caixa
  (`03_financeiro.md`) e o acerto confere o total recebido × o esperado.
- Romaneio só é finalizado com todas as entregas resolvidas (e, quando o MDF-e for implantado, com ele encerrado).
- **Custo da entrega** (decisões 74, 212, 217, 219): não há tabela de frete por rota. No **acerto da viagem**, o custo é composto por:
  frete do terceirizado (fechado: o título já lançado, sem repetir; variável: fechado aqui), custo da frota própria (km rodados ×
  custo por km da gestão de frota) e **despesas da viagem** em linhas livres — **categoria (plano de contas), descrição e valor**
  (combustível pago na rua, pedágio, diárias, chapa). O total é rateado entre as entregas pelo valor ou pelo peso, para a
  rentabilidade por pedido, cliente e rota. Não há pagamento de motorista por entrega, viagem ou peso.
- **Adiantamento de viagem** (decisão 218): na saída, valor entregue ao motorista (ou ao terceirizado de frete variável) para despesas,
  lançado como adiantamento (`03_financeiro.md`). No acerto: adiantamento − despesas comprovadas + dinheiro recebido nas entregas =
  valor a devolver ou a pagar; a diferença gera o lançamento correspondente.
- **Conferência do carregamento** (decisão 220): leitura das etiquetas de volume ao subir no caminhão; volume de outra carga ou
  faltando bloqueia a saída. Pular a conferência exige `logistica.dispensar_conferencia_carregamento`, com motivo.
- **Janela de recebimento do cliente** (decisão 221): dias, horários, exige agendamento e restrição de veículo (`01_cadastro_pessoas.md`)
  aparecem na montagem da carga (com aviso quando o veículo é restrito ou a data não bate) e na lista do motorista.
- **Reentrega** (decisão 214): entrega "Cliente ausente" volta para a fila "sem carga" marcada como **reentrega**, já faturada, e entra
  num novo romaneio sem nova nota. Relatório de reentregas por cliente e motivo.
- **Pagamento na entrega** (decisão 225): pedido marcado "entrega só com pagamento" mostra o aviso ao motorista; sem pagamento, a
  entrega é registrada como **Recusada – sem pagamento** e a mercadoria volta.
- **Aviso "saiu para entrega"** (decisão 223): quando a viagem sai, botão de WhatsApp por cliente com texto pronto (sem API).
- **Comprovante de entrega no celular** (decisão 79): o motorista abre o romaneio no celular (tela simples, com login próprio),
  vê as paradas na ordem, abre o Maps, e em cada entrega registra o resultado, o nome do recebedor, a **foto do canhoto** e a
  **assinatura na tela**, além do recebimento (dinheiro, cheque, Pix, cartão). Sem sinal, o app guarda tudo e envia quando a internet volta (dec. 250).
  A **localização (GPS)** do celular é gravada junto do comprovante, quando o motorista permite (decisão 199).
  **Fotos obrigatórias** (decisão 224): **foto da entrega** (mercadoria no local) e **foto da nota assinada** pelo recebedor; nas entregas
  a órgãos públicos, a foto da nota com o atesto é exigida para concluir a entrega.
  O motorista vê só o romaneio dele, sem preços de custo.
- **App do motorista — fluxo** (dec. 250, 265, 267; arquitetura 3.5; acesso com `logistica.app_motorista`):
  1. **Carregar a viagem:** digita o número ou lê o **QR Code impresso no romaneio**; o app baixa as paradas e guarda no aparelho.
  2. **Jornada** (dec. 265): botões Início da jornada, Pausa (refeição, descanso, espera), Retorno e Fim, com data, hora e GPS;
     relatório de jornada por motorista e período (horas, intervalos), para a lei do motorista.
  3. **Entrega a entrega**, na ordem: "Ir para a próxima" abre o Google Maps da parada; no local, registra o resultado, o recebedor,
     as fotos, a assinatura e o recebimento; a parada fica marcada e o app passa para a seguinte. A ordem pode ser alterada com motivo.
  4. **Sem sinal**, tudo fica na fila do aparelho e é enviado quando a internet volta; o painel mostra o que ainda não chegou.
  5. Ao terminar, o resumo da viagem (entregas, recusas, recebimentos) segue para o acerto.
  6. **Tarefas** (dec. 320, 472): aba com as tarefas do motorista e as da equipe dele, do módulo de tarefas (`14_tarefas.md`).
- Indicadores: entregas no prazo, devoluções por motivo, custo por entrega, ocupação do veículo.

### Viagem com várias empresas — acesso (regra de segurança)
- A viagem é compartilhada, mas cada romaneio continua da sua empresa. O usuário vê os dados (pedidos, clientes, valores) só dos
  romaneios das **empresas liberadas para ele**; dos demais vê apenas peso, volume e quantidade de paradas, para conferir a capacidade.
- O motorista vê todas as paradas da viagem dele, sem valores de custo.
- Montar uma viagem com romaneios de outra empresa exige acesso a essa empresa.

## 5A. Retorno, comprovantes e transportadoras
- **Conferência do retorno** (decisão 230; pular exige `logistica.dispensar_conferencia_retorno`, com motivo): mercadoria que volta (recusa, entrega parcial, avaria) é conferida às cegas no depósito antes de
  concluir a devolução e voltar ao estoque. Conferência manual (digitada, sem leitura) ou dispensada exige permissão e motivo.
- **Coleta de devolução** (decisão 231): devolução pedida pelo cliente gera uma **Coleta**, que entra no próximo romaneio da rota dele como
  parada de coleta; o motorista registra o que recolheu e a mercadoria passa pela conferência do retorno.
- **Painel de canhotos pendentes** (decisão 229): notas entregues sem comprovante (fotos ou canhoto físico), por motorista, terceirizado e
  transportadora, com dias em aberto.
- **Transportadora** (decisão 227): prazo de entrega por cidade no cadastro da transportadora; despacho sem comprovante de entrega
  há mais de N dias (`dias_cobranca_comprovante_transportadora`) além do prazo gera pendência. Rastreio pelo código informado.
- **Avaria ou falta no transporte** (decisão 228): devolução com motivo "avaria/falta no transporte", feita por transportadora ou
  terceirizado, gera cobrança contra ele: título a receber ou desconto no próximo frete, à escolha do financeiro.
- **Tabela de frete por transportadora:** não agora; só se houver transportadora com API de cálculo (decisão 226).
- **CT-e de transportadoras:** importação e documentos fiscais de frete ficam para o futuro (decisão 213); o modelo fica preparado.

## 5B. Gestão da frota própria (decisão 217)
`CompartilhadoModel`, ligada ao `Veiculo` da frota própria:
- **Abastecimento:** data, veículo, motorista, km, litros, valor, posto; consumo (km/l) calculado.
- **Manutenção:** preventiva (a cada X km ou dias, com aviso) e corretiva; data, km, oficina, itens, valor, anexos.
- **Pneus** (posição, km de instalação, troca) e **documentos** (licenciamento, seguro, tacógrafo) com validade e aviso.
- **Custo por km** por veículo (combustível + manutenção + pneus no período ÷ km rodados), usado no custo da viagem.
- Despesas lançadas aqui geram título a pagar com categoria e centro de custo do veículo.

## 5C. Depósito: prioridade, produtividade e reposição
- **Prioridade na separação** (decisão 237): marcador que sobe na fila (ex.: Urgente, dec. 512) e janela de recebimento mais cedo sobem na fila de separação.
- **Produtividade** (decisão 238): itens e volumes separados e conferidos por pessoa e por hora; erros de conferência por separador.
- **Reposição entre locais** (decisão 239): produto sem saldo suficiente no local de separação, mas com saldo em **outro local de estoque**
  da empresa, entra numa lista de transferência antes da separação do dia, com a quantidade sugerida pelos pedidos do dia.

## 5D. Acompanhamento em tempo real (decisão 235)
Painel das viagens em rota: cada parada com a situação registrada pelo motorista no celular (pendente, entregue, recusada, ausente),
horário e fotos; atualiza sozinho.

## 6. Telas
- Rotas (cadastro e clientes da rota em ordem).
- Painel de expedição: pedidos aprovados por rota e data, em cada etapa (a separar, em separação, a conferir, a faturar, a carregar).
  Filtros também por **cidade, bairro e transportadora**, e a opção **"sem carga"** (ainda fora de romaneio).
- Separação e conferência em telas simples, próprias para **tablet ou coletor**, com leitura de código de barras.
- **Mapa da carga** (dec. 267): na montagem, os clientes dos pedidos aparecem num mapa (Leaflet + OpenStreetMap, pela latitude e
  longitude do endereço), coloridos por carga; clicar no ponto mostra o pedido e permite incluí-lo na carga.
- **Manutenção de pedidos e cargas:** pedidos sem carga em cima, cargas embaixo (expansível para ver os pedidos), com totais de
  pedidos, peso, volume e valor; arrastar pedidos para a carga, ordenar paradas, faturar carga, acompanhamento e acerto do retorno.
- Despachos por transportadora e fila de retirada pelo cliente.
- Telas de separação, conferência, contagem e entrega pensadas para **tablet e coletor com leitor de código de barras**
  (confirmado em 2026-11-15): botões grandes, poucos campos por tela, leitura contínua sem usar o mouse.

## 7. Testes obrigatórios
- Ordem de separação só inclui pedidos aprovados e reservados; lista ordenada pela localização.
- Quantidade exibida em embalagens + unidades confere com a quantidade em unidades do pedido.
- Corte libera a reserva do item cortado.
- Conferência cega não mostra a quantidade esperada; divergência impede a liberação.
- Pedido não conferido não pode ser faturado (quando o parâmetro exige conferência).
- Romaneio avisa excesso de peso e de volume; totais conferem com a soma dos pedidos.
- Motorista com CNH ou exame toxicológico vencido não pode ser escolhido; veículo com licenciamento vencido gera aviso.
- Faturar carga fatura todos os pedidos conferidos; falha em um não desfaz os outros; romaneio não fecha com pedido sem faturar.
- Carga com pedido Pendente Financeiro não fatura nem fecha; liberar ou retirar o pedido destrava.
- Reordenar as paradas mantém todas as entregas e a sequência sem buracos.
- Entrega recusada inicia devolução; acerto aponta diferença entre recebido e esperado.
- Romaneio não finaliza com entrega pendente ou MDF-e aberto.
- Pedido com tipo Transportadora ou Cliente retira não entra em romaneio; retirada exige o registro de quem retirou.
- Entrega com terceirizado gera o título a pagar do frete combinado.
- Isolamento entre empresas.
- Excesso de peso ou de m³ na viagem bloqueia; liberação exige permissão e motivo.
- Frete fechado gera o título na saída e não é somado de novo no acerto; frete variável fecha no retorno descontando o adiantamento.
- Acerto: adiantamento − despesas + recebido = valor a devolver ou a pagar.
- Viagem com romaneios de duas empresas soma a capacidade e rateia o custo entre elas; cada empresa vê só o seu romaneio.
- Reentrega volta à fila sem carga, sem nova nota.
- Entrega a órgão público não conclui sem a foto da nota com atesto.
- Volume não lido no carregamento bloqueia a saída, salvo dispensa com permissão.
- Devolução por avaria no transporte gera a cobrança contra a transportadora ou o terceirizado.
- Custo por km = custos da frota no período ÷ km rodados.
- App sem sinal: registros feitos offline são enviados uma única vez quando a conexão volta.
- Jornada: início, pausas e fim gravados com hora e GPS; relatório soma horas e intervalos.
- Usuário sem acesso à empresa B vê só peso, volume e paradas dos romaneios dela na viagem compartilhada.

## 8. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
Fora do escopo deste módulo: saldo em veículo e pronta-entrega (dec. 140), horário de corte por rota, tabela de frete, pagamento
de motorista por entrega e paletes e vasilhames.
