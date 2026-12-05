# Modelo de dados — etapa 1 (tarefa 0.14)

**Rascunho de 2026-11-29 (dec. 547), para a revisão do dono antes da tarefa 1.1.** Feito a partir das especificações da etapa 1
(`arquitetura.md`, `11_configuracoes.md`, `01_cadastro_pessoas.md`, `02_produtos.md`, `05_estoque.md`, `06_compras.md`,
`04_vendas.md`, `03_financeiro.md`, `16_contabilidade.md`). A especificação continua sendo a fonte: se este modelo e ela discordarem,
vale a especificação, e o modelo é corrigido. Nomes marcados com **(sugerido)** não aparecem nas especificações; o Claude Code
confirma com o dono na tarefa em que entram.

## 0. Como ler
- **Base:** C = `CompartilhadoModel` (sem empresa, igual em todas); E = `EmpresaModel` (campo empresa, filtrado pela empresa ativa).
  Os dois herdam de `ModeloBase`: id, criado_em, criado_por, atualizado_em e atualizado_por. Os de negócio têm histórico
  (django-simple-history); os cadastros têm ativo (exclusão lógica).
- **Tipos:** dinheiro em Decimal(15,2); custo unitário em Decimal com 6 casas; quantidade de estoque em Decimal(15,4), sempre na
  unidade mínima; situações em `TextChoices` (`docs/estados.md`).
- **Diagramas:** mostram as ligações (um para um, um para muitos e muitos para muitos); os campos estão nas tabelas abaixo de cada
  diagrama, só os principais. Os campos completos e as regras estão na especificação indicada.
- **Partes 1A e 1B** (dec. 555): o modelo cobre a etapa 1 inteira; VinculoTelegram, PreferenciaListagem, FiltroSalvo e o inventário
  rotativo só entram em uso nas tarefas da parte 1B (1.43 a 1.50, logo depois da virada).

## 1. Núcleo (app core)

```mermaid
erDiagram
    Empresa ||--o{ Empresa : "matriz de"
    Empresa ||--o| Pessoa : "é a pessoa"
    Empresa ||--o{ UsuarioEmpresa : libera
    Usuario ||--o{ UsuarioEmpresa : acessa
    Usuario }o--o{ Perfil : tem
    Usuario }o--|| Empresa : "empresa padrão"
    Empresa ||--o{ ModuloEmpresa : liga
    Empresa ||--o{ EmpresaRegimeIbsCbs : "por semestre"
    Empresa ||--o{ ParametroEmpresa : sobrescreve
    ParametroGeral ||--o{ ParametroEmpresa : "valor geral"
    Empresa ||--o{ AliquotaSimplesMensal : "por competência"
    Empresa ||--o{ TravaMovimentacao : trava
    Empresa ||--o{ SequenciaDocumento : numera
    Usuario ||--o{ Liberacao : pede
    Usuario ||--o{ Liberacao : aprova
    Usuario ||--o{ PreferenciaNotificacao : escolhe
    Usuario ||--o| VinculoTelegram : vincula
    Usuario ||--o{ Aviso : recebe
    Empresa ||--o{ ConfiguracaoEmail : envia
    ConfiguracaoEmail ||--o{ EnvioEmail : registra
    Usuario ||--o{ PreferenciaListagem : guarda
    Usuario ||--o{ FiltroSalvo : salva
    Usuario ||--o{ LogAcesso : registra
```

| Entidade | Base | Campos principais | Onde |
| --- | --- | --- | --- |
| Empresa | própria | matriz (filial), pessoa, razao_social, nome_fantasia, cnpj, inscricao_estadual, inscricao_municipal, regime_tributario, contador e responsável legal (pessoas), cor, logo, endereço, ativo | arquitetura 2.1; 11 |
| EmpresaRegimeIbsCbs (sugerido) | E | início do semestre, regime do IBS e da CBS (no DAS ou regular) | 11; 07, seção 5 (dec. 300) |
| Usuario | AbstractUser | nome, email (login), perfis, empresa_padrao, ve_custo, ve_margem, ve_resultado, aprovador de liberações, menu_recolhido, ativo | arquitetura 2.1; 11 |
| Perfil | C | nome, permissões, alçadas, ativo | arquitetura 2.6; `permissoes.md` |
| UsuarioEmpresa | — | usuario, empresa (com acesso) | arquitetura 2.1 |
| ModuloEmpresa | E | módulo, ligado | arquitetura 2.7 (dec. 249) |
| ParametroGeral, ParametroEmpresa | C, E | chave, valor (o da empresa sobrescreve o geral), histórico | 11; `parametros.md` |
| AliquotaSimplesMensal | E | competência, alíquota efetiva, partes do ICMS, da CBS e do IBS, quem informou e quando | 07 (dec. 530, 534) |
| Feriado | C | data, nome, tipo, UF, município (IBGE), repete todo ano, ativo | 11 |
| TravaMovimentacao | E | data limite, motivo, quem travou e quando | 11 (dec. 154) |
| Sequencia, SequenciaDocumento | C ou E, E | nome ou tipo, último valor (com `select_for_update`) | arquitetura 2.9 |
| LogAcaoSensivel | E | data e hora, usuario, IP, ação, objeto, valor anterior e novo, motivo, aprovador | 11 |
| LogAcesso (sugerido) | — | usuario, data e hora, IP, resultado (guardado por 90 dias) | 11 (dec. 156) |
| Aviso, PreferenciaNotificacao, VinculoTelegram | E, C, C | tipo, texto, link, destinatários, resolvido em; evento, canal, modo; chat_id | 11 |
| Liberacao | E | solicitante, permissão pedida, objeto, motivo, aprovador, canal, código de uso único, expira em, situação | 11 (dec. 353, 427) |
| ConfiguracaoEmail, ModeloEmail, EnvioEmail | E, C, E | função, remetente, credencial criptografada; assunto e corpo; envio e erro | 11 (dec. 363) |
| PreferenciaListagem, FiltroSalvo | C | usuario, tela, colunas; nome e filtros | arquitetura 3.2 |

## 2. Cadastros — pessoas

```mermaid
erDiagram
    Pessoa ||--|| PessoaFiscal : "dados fiscais"
    Pessoa ||--o| PessoaComercial : "dados comerciais"
    Pessoa ||--o| PessoaFinanceiro : "dados financeiros"
    Pessoa ||--o{ Endereco : tem
    Pessoa ||--o{ Contato : tem
    Pessoa ||--o{ ContaBancariaPessoa : tem
    Pessoa ||--o{ SocioPessoa : "sócios (CNPJ)"
    Pessoa ||--o{ DataEspecial : tem
    Pessoa ||--o{ Anexo : tem
    Pessoa }o--o{ Segmento : "faz parte"
    GrupoEconomico |o--o{ PessoaFinanceiro : reúne
    TipoEndereco ||--o{ Endereco : classifica
    Setor |o--o{ Contato : classifica
    Rota |o--o{ PessoaComercial : atende
    Pessoa |o--o{ PessoaComercial : "representante de"
    Pessoa ||--o| PessoaTransporte : transportadora
    PessoaTransporte ||--o{ Veiculo : tem
    PessoaTransporte ||--o{ Motorista : tem
    PessoaTransporte ||--o{ PrazoTransportadora : "prazo por cidade"
    Usuario |o--o| Pessoa : "vendedor ligado"
```

| Entidade | Base | Campos principais | Onde |
| --- | --- | --- | --- |
| Pessoa | C | codigo (a partir de 100001), tipo_pessoa, cpf_cnpj, consumidor_padrao, nome, nome_fantasia, situacao_receita, data_consulta_receita, papéis (cliente, fornecedor, transportadora, vendedor, representante e outros), segmentos, email, site, lembrete_venda, usuario (vendedor), foto, ativo | 01 |
| PessoaFiscal | C, 1 para 1 | indicador_ie, inscricao_estadual, inscricao_municipal, cnae, suframa, regime_tributario, compra_para (dec. 537), responsavel_retencao_icms_st, ignora_conferencia_tributaria, pronto_para_nota, pendencias_fiscais | 01 (dec. 499) |
| PessoaComercial | C, 1 para 1 | representante (dono da carteira), data_ultima_venda, rota, sequencia_na_rota, dia_visita, janela_recebimento, entrega_so_com_pagamento, status_comercial | 01 |
| PessoaFinanceiro | C, 1 para 1 | limite_credito (cliente novo nasce com zero), situacao_serasa, status, motivo_bloqueio, bloqueia_por_atraso, dias_para_bloqueio, tabela_preco, tipo_nota, condicao_pagamento, grupo_economico, formas de pagamento autorizadas | 01 (dec. 256) |
| Endereco | C | pessoa, tipo, principal, cep, logradouro, numero, complemento, bairro, municipio_ibge, cidade, uf, ponto_referencia, contato, latitude, longitude | 01 (dec. 130) |
| Contato | C | pessoa, nome, email, telefone, whatsapp, setor, data_nascimento, recebe_documentos, recebe_copia_pedido | 01 |
| ContaBancariaPessoa | C | pessoa, banco, agência, conta, chave Pix, aprovada em (carência de 24 horas no fornecedor) | 01 (dec. 428) |
| SocioPessoa | C | pessoa, nome e documento do sócio, qualificação (da consulta de CNPJ) | 01 (dec. 507) |
| GrupoEconomico | C | nome, limite_credito_global, observacoes, ativo | 01 |
| Segmento, Setor, TipoEndereco, Rota | C | nome e ativo; o segmento tem tabela e condição padrão; a rota é mínima na etapa 1 | 01 (dec. 163) |
| DataEspecial, Anexo | C | pessoa, data, periodicidade; arquivo, validade, confidencial, bloqueia compra se vencido | 01 (dec. 170, 171) |
| PessoaTransporte, Veiculo, Motorista, PrazoTransportadora | C | rntrc; placa; cnh e validades; prazo por cidade | 01 (dec. 197, 198, 227) |

## 3. Cadastros — produtos

```mermaid
erDiagram
    GrupoProduto ||--o{ GrupoProduto : "pai de"
    GrupoProduto ||--o{ Produto : agrupa
    Marca |o--o{ Produto : fabrica
    UnidadeMedida ||--o{ Produto : "unidade mínima"
    Produto ||--|| ProdutoFiscal : "dados fiscais"
    Ncm ||--o{ ProdutoFiscal : classifica
    Produto ||--o{ ProdutoEmpresa : "dados por empresa"
    Empresa ||--o{ ProdutoEmpresa : tem
    Produto ||--o{ ProdutoEmbalagem : "vendido e comprado em"
    UnidadeMedida ||--o{ ProdutoEmbalagem : unidade
    ProdutoEmbalagem ||--o{ ProdutoEmbalagemPreco : "preço na empresa"
    ProdutoEmbalagem ||--o{ FaixaQuantidade : "desconto por quantidade"
    Produto ||--o{ KitComponente : "kit virtual"
    Produto ||--o{ ProdutoFornecedor : "código do fornecedor"
    Pessoa ||--o{ ProdutoFornecedor : fornece
    Produto ||--o{ HistoricoPreco : registra
    Produto ||--o{ AnexoProduto : tem
```

| Entidade | Base | Campos principais | Onde |
| --- | --- | --- | --- |
| Produto | C | codigo (digitado ou a partir de 100001), tipo, descricao, descricao_complementar, codigo_barras, sku, unidade, grupo (filho), marca, margem_minima_percentual, comissao_percentual, desconto máximo do vendedor e do gerente, controla_lote, controla_validade, aceita_devolucao, controla_estoque, peso_bruto, peso_liquido, foto, ativo | 02 |
| ProdutoFiscal | C, 1 para 1 | ncm, cest, origem, grupo_tributario (exceção, etapa 5), pronto_para_nota, pendencias_fiscais | 02 (dec. 499, 529) |
| ProdutoEmpresa | E | produto, ativo, preco_venda, custo de referência, ultimo_custo, estoque_minimo, estoque_maximo, ponto_pedido, localizacao, comissao_percentual, desconto máximo do vendedor e do gerente | 02 |
| ProdutoEmbalagem | C | produto, unidade, descricao, fator (para a unidade mínima), codigo_barras, peso_bruto, medidas e volume_m3, usa_na_compra, usa_na_venda, padrao_contagem, ativo | 02 (dec. 138) |
| ProdutoEmbalagemPreco | E | embalagem, preço na empresa | 04 |
| FaixaQuantidade | C | embalagem, quantidade mínima, preço ou desconto | 02, 04 |
| GrupoProduto | C, árvore | nome, grupo_pai, margem_minima_percentual, comissao_percentual, lucro_desejado_percentual, desconto máximo do vendedor e do gerente, ativo | 02 (dec. 139, 389) |
| Marca, UnidadeMedida | C | nome; sigla, nome e se aceita fração | 02 (dec. 165) |
| Ncm | C | codigo (8 dígitos), descricao, início e fim de vigência | 02 (dec. 499) |
| KitComponente (sugerido) | C | kit, componente, quantidade (o kit baixa os componentes) | 02 (dec. 178) |
| ProdutoFornecedor, HistoricoPreco, AnexoProduto | C, E, C | fornecedor e código dele; preço anterior e novo, margens, usuário e motivo; arquivo | 02, 06 (dec. 174) |

## 4. Estoque

```mermaid
erDiagram
    Empresa ||--o{ LocalEstoque : tem
    Produto ||--o{ Lote : tem
    LocalEstoque ||--o{ Saldo : guarda
    Produto ||--o{ Saldo : "saldo por local e lote"
    Lote |o--o{ Saldo : separa
    Produto ||--o{ CustoProduto : "custo médio por empresa"
    Produto ||--o{ Movimentacao : movimenta
    LocalEstoque ||--o{ Movimentacao : em
    Lote |o--o{ Movimentacao : de
    Produto ||--o{ Reserva : reserva
    DocumentoVenda ||--o{ Reserva : "na aprovação"
    LocalEstoque ||--o{ Inventario : conta
    Inventario ||--o{ InventarioItem : tem
    Produto ||--o{ InventarioItem : contado
    Produto ||--o{ RecalculoCusto : recalcula
```

| Entidade | Base | Campos principais | Onde |
| --- | --- | --- | --- |
| LocalEstoque | E | nome, tipo (normal, avaria, em terceiros), padrao, ativo | 05 (dec. 76) |
| Lote | E | produto, numero, data_fabricacao, data_validade | 05 |
| Saldo | E | produto, local, lote, quantidade, reservado (com `select_for_update`) | 05 |
| CustoProduto | E | produto, quantidade_total, custo_medio | 05 |
| Movimentacao | E | data_hora, produto, local, lote, tipo, quantidade (+/−), custo_unitario (custo do dia), saldo_apos, custo_medio_apos, origem e documento (o Kardex mostra, dec. 550), usuario, motivo | 05 (dec. 183, 344) |
| Reserva | E | produto, local, lote, quantidade, pedido, situação, liberada por e quando, motivo | 05 |
| Inventario, InventarioItem | E | tipo (geral ou rotativo), data, local, situação; quantidade do sistema, embalagens e unidades contadas, diferença, recontagem | 05 (dec. 182) |
| RecalculoCusto | E | produto, data de início, motivo, usuário, valores anteriores guardados | 05 (dec. 211) |

## 5. Entrada de mercadoria (entrada simples)

```mermaid
erDiagram
    Pessoa ||--o{ Recebimento : "fornecedor"
    Recebimento ||--o{ RecebimentoItem : tem
    Produto ||--o{ RecebimentoItem : recebido
    ProdutoEmbalagem ||--o{ RecebimentoItem : "na embalagem"
    Recebimento ||--o{ Titulo : "a pagar e DAE"
    RecebimentoItem ||--o{ Movimentacao : entrada
```

| Entidade | Base | Campos principais | Onde |
| --- | --- | --- | --- |
| Recebimento | E | fornecedor, modelo do documento (NF-e 55, papel 1 ou 1-A, produtor 4), numero, serie, chave de acesso (NF-e), data de emissão e de entrada, condição de pagamento, frete, outras despesas, valor do DAE da antecipação, situação; pedido de compra fica vazio até a etapa 6 | 06 (dec. 340, 528) |
| RecebimentoItem | E | recebimento, produto, embalagem, quantidade, valor unitário, IPI %, ICMS %, bonificado, lote e validade, custo unitário calculado (diferença de ICMS só de fora da Bahia, dec. 539) | 06 (dec. 108, 261) |

## 6. Vendas: orçamento, pedido e faturamento gerencial

```mermaid
erDiagram
    Pessoa ||--o{ DocumentoVenda : cliente
    Pessoa ||--o{ DocumentoVenda : vendedor
    DocumentoVenda ||--o{ DocumentoVendaItem : tem
    DocumentoVenda ||--o{ PagamentoDocumento : "formas de pagamento"
    DocumentoVenda ||--o| DocumentoGerencial : "no faturamento"
    DocumentoVenda ||--o{ BloqueioDocumento : bloqueia
    BloqueioDocumento |o--o| Liberacao : libera
    DocumentoVenda |o--o{ DocumentoVenda : "saldo ou cópia de"
    CategoriaVenda ||--o{ DocumentoVenda : categoria
    CanalVenda ||--o{ DocumentoVenda : canal
    CategoriaVenda }o--o{ CanalVenda : permite
    MarcadorPedido |o--o{ DocumentoVenda : marca
    Produto ||--o{ DocumentoVendaItem : vendido
    ProdutoEmbalagem ||--o{ DocumentoVendaItem : "na embalagem"
    FormaPagamento ||--o{ PagamentoDocumento : forma
    CondicaoPagamento ||--o{ PagamentoDocumento : condição
    PagamentoDocumento ||--o{ Titulo : "gera no faturamento"
    DocumentoVendaItem ||--o{ Movimentacao : "saída no faturamento"
    TabelaPreco ||--o{ TabelaPrecoItem : tem
    TabelaPreco |o--o{ DocumentoVenda : preço
    DocumentoVenda ||--o{ VendaPerdida : registra
    Pessoa ||--o{ SubstitutoCarteira : substitui
    Empresa ||--o{ FormaPagamentoEmpresa : ativa
```

| Entidade | Base | Campos principais | Onde |
| --- | --- | --- | --- |
| DocumentoVenda | E | tipo (orçamento ou pedido), numero, cliente, vendedor, representante_carteira, categoria_venda, canal_venda, conta_receita, marcador, entrega_so_com_pagamento, datas, endereco_entrega, endereco_cobranca, contato, compra_para, numero_pedido_cliente, rota, tipo_entrega, modalidade_frete, pedido_origem, copia_de, tabela_preco, tipo_nota, desconto_geral, frete, outras_despesas, credito_utilizado, totais e margem, aliquota_simples, aliquota_simples_provisoria, situação, observações, motivo_perda, dados de governo | 04 (dec. 286, 511, 532, 537, 538) |
| DocumentoVendaItem | E | documento, produto, descricao, embalagem, quantidade, quantidade em unidades, preco, desconto, bonificado, total, lote, custo_unitario_na_venda e margem (gravados no faturamento) | 04 |
| PagamentoDocumento | E | documento, forma_pagamento, condicao_pagamento, valor, antecipado | 04 (dec. 286) |
| DocumentoGerencial | E | número próprio por empresa, pedido, data, cópia dos dados do faturamento | 04 (dec. 511) |
| BloqueioDocumento (sugerido) | E | documento, tipo (crédito, cliente bloqueado, desconto, margem, bonificação, pedido mínimo), situação, liberação | 04 |
| CategoriaVenda, CanalVenda, MarcadorPedido, MotivoPerda | C | nome, empresas da categoria, categorias do canal, cor do marcador e se sobe na fila, ativo | 04 (dec. 494, 512) |
| TabelaPreco, TabelaPrecoItem | C | nome, vigência, formas de pagamento, perfis; produto, embalagem, preço, desconto máximo | 04 |
| VendaPerdida | E | data, pedido, cliente, produto, embalagem, quantidade, valor, motivo | 04 (dec. 486) |
| SubstitutoCarteira | C | titular, substituto, início, fim, motivo | 04 (dec. 476) |
| FormaPagamentoEmpresa | E | forma de pagamento, ativa, conta sugerida | 03, 04 |

## 7. Financeiro

```mermaid
erDiagram
    CategoriaFinanceira ||--o{ CategoriaFinanceira : "pai de"
    CentroCusto ||--o{ CentroCusto : "pai de"
    ContaContabil ||--o{ CategoriaFinanceira : "de-para"
    ContaContabil ||--o{ ContaFinanceira : contabiliza
    Empresa ||--o{ ContaFinanceira : titular
    CondicaoPagamento ||--o{ CondicaoPagamentoParcela : parcelas
    Pessoa ||--o{ Titulo : "a pagar ou a receber"
    CategoriaFinanceira ||--o{ Titulo : classifica
    CentroCusto ||--o{ Titulo : "centro de custo"
    Titulo ||--o{ Baixa : baixa
    ContaFinanceira ||--o{ Baixa : "na conta"
    Baixa ||--o{ MovimentoFinanceiro : gera
    ContaFinanceira ||--o{ MovimentoFinanceiro : extrato
    Titulo ||--o{ AjusteTitulo : ajusta
    EncontroContas ||--o{ Baixa : "baixas por compensação"
    EncontroContas |o--o| Titulo : "título do saldo"
    ContaFinanceira ||--o{ CaixaSessao : "sessões do caixa"
    Usuario ||--o{ CaixaSessao : opera
    Pessoa ||--o{ CreditoCliente : tem
    CreditoCliente ||--o{ UsoCredito : usa
    UsoCredito }o--o| DocumentoVenda : "no pedido"
    UsoCredito }o--o| Titulo : "abate"
```

| Entidade | Base | Campos principais | Onde |
| --- | --- | --- | --- |
| CategoriaFinanceira | C, árvore | codigo, nome, natureza, categoria_pai, conta contábil e contrapartida, uso, centro de custo padrão, empresas, ativo | 03 (dec. 317, 327) |
| CentroCusto | C, árvore | nome, centro_pai, ativo | 03 (dec. 208) |
| ContaFinanceira | C | empresa titular (as participantes entram na tarefa 10.0, dec. 554), banco, agência, conta, tipo (corrente, poupança, caixa, aplicação, cartão), saldo inicial e data, conta contábil, limite do cheque especial, ativo | 03 (dec. 347, 348) |
| FormaPagamento, CondicaoPagamento, CondicaoPagamentoParcela | C | nome, tipo, dias de compensação, taxa, concede crédito; parcelas com dias e percentual | 03 |
| Titulo | E | tipo (pagar ou receber), numero, pessoa, documento, parcela, emissão, vencimento, competência, valor, categoria, conta_contrapartida, centro_custo (obrigatório), forma e conta previstas, origem, dados para pagamento, situação, saldo | 03 (dec. 201, 210, 286, 402, 484) |
| Baixa | E | titulo, data, principal, juros, multa, desconto, total, conta_financeira, forma_pagamento, estornada, motivo e autor do estorno | 03 (dec. 406) |
| MovimentoFinanceiro | E | conta, data, tipo (crédito ou débito), valor, descrição, origem (baixa, transferência, ajuste, estorno), referência, conciliado | 03 |
| AjusteTitulo | E | titulo, tipo (acréscimo, desconto, juros, multa, ajuste), valor, categoria, motivo, usuário | 03 (dec. 201) |
| EncontroContas (sugerido) | E | pessoa, data, outra pessoa e motivo (entre pessoas diferentes), valor compensado, título do saldo, estornado; as baixas por compensação apontam para ele | 03 (dec. 200, 565) |
| CaixaSessao | E | conta do tipo caixa, operador, abertura e saldo inicial, fechamento cego (contado, esperado, diferença, justificativa), situação | 03 |
| CreditoCliente, UsoCredito | E | cliente, origem, valor, saldo, documento de origem, situação; pedido ou título, valor, situação (reservado, usado, liberado) | 03 (dec. 288, 289) |

O uso do crédito em outra empresa, com os títulos de empréstimo entre elas (dec. 374), entra na tarefa 10.0 (dec. 554); o cadastro
completo de empréstimos e adiantamentos (`Emprestimo`) é da etapa 3.

## 8. Contabilidade

```mermaid
erDiagram
    ContaContabil ||--o{ ContaContabil : "pai de"
    RegraContabil ||--o{ RegraContabilLinha : linhas
    ContaContabil ||--o{ RegraContabilLinha : usa
    LancamentoContabil ||--|{ PartidaContabil : partidas
    ContaContabil ||--o{ PartidaContabil : "débito ou crédito"
    CentroCusto |o--o{ PartidaContabil : "centro de custo"
    Pessoa |o--o{ PartidaContabil : pessoa
    LancamentoContabil |o--o| LancamentoContabil : "estorno de"
```

| Entidade | Base | Campos principais | Onde |
| --- | --- | --- | --- |
| ContaContabil | C, árvore | codigo, nome, natureza, conta_pai, analítica, redutora, linha do DRE, exige pessoa, ativo | 16 (dec. 346, 492) |
| RegraContabil, RegraContabilLinha (sugerido) | C | evento, descrição, histórico padrão, ativo; conta ou papel, débito ou crédito, valor usado | 16 |
| LancamentoContabil | E | número, data, histórico, origem, automático ou manual, estorno_de, estornado | 16 (dec. 330) |
| PartidaContabil | E | lançamento, conta (analítica), débito ou crédito (nunca os dois), centro de custo, pessoa | 16 |

## 9. Ligações entre os apps
- Um app não grava em tabela de outro: chama o service dele (`CLAUDE.md`). O faturamento (vendas) chama os services do estoque
  (saída e custo), do financeiro (títulos) e da contabilidade (lançamento), tudo na mesma transação.
- Movimentacao, Titulo e LancamentoContabil guardam a origem (tipo e id do documento), que o Kardex e o razão usam para o link.

## 10. Fora da etapa 1
Aparecem nas especificações, mas entram depois; o modelo da etapa 1 não cria essas tabelas: pedido de compra, cotação, sugestão,
devolução a fornecedor e crédito com o fornecedor (etapas 3 e 6); transferência entre empresas, natureza de operação, grupo tributário
e documentos fiscais (etapa 5); devolução de venda, comissões, separação, carga e romaneio (etapa 4); Inter, cobrança Pix,
borderô, recebíveis de cartão, empréstimos, recorrentes e grupo de faturamento (etapa 3); tarefas e licitações (etapa 2); promoções,
campanhas de bonificação, metas e CRM (etapa 7); frota (etapa 8); orçado × realizado (etapa 9); conta compartilhada, rateio entre
empresas e crédito do cliente usado em outra empresa (tarefa 10.0, dec. 554).

## 11. Para revisar
1. **Nomes sugeridos:** EmpresaRegimeIbsCbs, LogAcesso, KitComponente, BloqueioDocumento, RegraContabilLinha e EncontroContas. Estão bons ou
   prefere outros?
2. **Documento gerencial** como tabela própria, ligada ao pedido (com número próprio por empresa), em vez de campos no pedido: assim
   a nota fiscal da etapa 5 fica ao lado dele, e o pedido não muda. Recomendado.
3. **Papéis da pessoa** como campos sim ou não (cliente, fornecedor, transportadora, vendedor, representante), como no cadastro atual,
   em vez de uma tabela de papéis: as consultas ficam mais simples e rápidas. Recomendado.
