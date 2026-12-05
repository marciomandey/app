# Especificação — Cadastro de Pessoas (app `cadastros`)

**App Django:** `cadastros` · **Etapas:** 1 (cadastro); 5 (IE na consulta da SEFAZ e cliente avulso no balcão); 7 (status comercial e CRM)

Origem: análise da tela "Cadastro de Agentes" do sistema atual.
Conceito mantido: **um cadastro único de pessoas**, com papéis marcáveis (cliente, fornecedor etc.).
Assim, a mesma empresa pode ser cliente e fornecedora sem duplicar o cadastro.

## 1. O que a tela atual mostra

| Área | Conteúdo |
| --- | --- |
| Papéis | Administradora, Cliente, Funcionário, Vendedor, Fornecedor, Transportadora, Franquia, Outros |
| Identificação | Código, Nome (razão social), Nome fantasia, tipo Pessoa Física/Jurídica |
| Endereço | CEP (com busca), UF, Cidade (código + nome), Bairro, Tipo de logradouro, Endereço, Nº, Complemento, País, Ponto de referência |
| Contato | Site, E-mail |
| Dados fiscais | CNPJ (com busca), Inscrição Estadual, Inscrição Municipal, CNAE, Responsável, Suframa, Contribuinte de ICMS, Responsável retenção ICMS-ST |
| Abas secundárias | Financeiro, Observações, Histórico de alterações, Arquivos, Telefones, Endereços, Datas especiais |
| Outros | Foto, Log, navegação entre registros, links para Receita Federal e Sintegra |

## 2. Modelo proposto (Django)

**Decisões (2026-11-08, revistas em 2026-11-15):** o cadastro é **compartilhado entre todas as empresas** e o código
é único no sistema. Não existe a entidade Grupo. Por isso, Pessoa e todas as suas tabelas herdam de `CompartilhadoModel`
(sem campo de empresa), inclusive `PessoaFinanceiro`: limite de crédito e bloqueio valem para todas as empresas.
Todos usam `simple_history` (substitui "Log" e "Hist. Alterações").

### Segmento (`CompartilhadoModel`)
Tabela auxiliar cadastrada previamente (ex.: Governo, Varejo, Indústria, Saúde, Educação).
| Campo | Tipo | Regra |
| --- | --- | --- |
| nome | texto | obrigatório; único no sistema |
| descricao | texto | opcional |
| ativo | booleano | segmento inativo não aparece para escolha em novos cadastros |
| tabela_preco_padrao, condicao_pagamento_padrao | FKs, opcionais | **sugeridas no cliente novo** (decisão 163): ao escolher o primeiro segmento, preenchem a aba Financeiro se estiver vazia; o usuário pode trocar |

Não pode ser apagado se houver pessoa vinculada (`on_delete=PROTECT`); nesse caso, só inativar.

### Pessoa (`CompartilhadoModel`)
| Campo | Tipo | Regra |
| --- | --- | --- |
| codigo | inteiro sequencial único no sistema | gerado automaticamente a partir do parâmetro `codigo_pessoa_inicial` (padrão **100001**, para todos terem 6 dígitos, dec. 307, 308), sem repetir mesmo com cadastros simultâneos. Na importação, o código vem da planilha, já no padrão (`13_implantacao.md`) |
| tipo_pessoa | escolha: F (física) / J (jurídica) | obrigatório |
| cpf_cnpj | texto, só dígitos | validar dígitos; único no sistema. Vazio só no cliente padrão "Consumidor não identificado" |
| consumidor_padrao | booleano, só leitura | marca o cliente **"Consumidor não identificado"**, criado na instalação para vendas de balcão sem cadastro: um só no sistema, limite zero, só formas à vista, não pode ser inativado |
| nome | texto (razão social ou nome completo) | obrigatório |
| nome_fantasia | texto | opcional |
| situacao_receita, data_consulta_receita | texto e data, só leitura | gravados na consulta do CNPJ (ex.: ATIVA, BAIXADA, INAPTA, SUSPENSA); situação diferente de ATIVA mostra aviso no cadastro e **bloqueia a venda a prazo** (à vista segue), com liberação por quem tem `vendas.liberar_credito` (dec. 485); a rotina "Situação do CNPJ" reconsulta, a cada `dias_reconsulta_cnpj` dias, os clientes que compraram nos últimos `meses_compra_reconsulta_cnpj` meses |
| segmentos | ManyToMany para Segmento | **obrigatório, ao menos um**; vários permitidos; só segmentos ativos |
| eh_cliente, eh_fornecedor, eh_transportadora, eh_vendedor, eh_representante, eh_funcionario, eh_administradora_cartao, **eh_contador** (dec. 365), eh_outros | booleanos | ao menos um marcado |
| email, site | texto | validar e-mail |
| responsavel | texto | opcional |
| observacoes | texto longo | aba Observações |
| lembrete_venda | texto curto | opcional (dec. 362); aparece em destaque ao abrir orçamento e pedido do cliente (ex.: "exige número do empenho") |
| foto | imagem | opcional |
| ativo | booleano | exclusão lógica |

### Dados comerciais do cliente (aba "Comercial", só para papel Cliente) — `PessoaComercial`, 1 para 1 com Pessoa
| Campo | Tipo | Regra |
| --- | --- | --- |
| representante | FK Pessoa (papel Representante ou Vendedor) | opcional; **dono da carteira** do cliente, o mesmo em todas as empresas. Vazio = cliente da **base do televendas**. Só o dono da carteira e o televendas vendem para o cliente; a carteira vence após `dias_sem_venda_carteira_vencer` dias sem venda (`04_vendas.md`). Usado na divisão de comissão (`09_comissoes.md`) |
| data_ultima_venda | data | só leitura; atualizada no faturamento (na implantação, vem do sistema atual); base para o vencimento da carteira |
| rota | FK Rota | opcional; rota de venda e entrega do cliente (`08_logistica.md`) |
| sequencia_na_rota | inteiro | opcional; ordem de visita/entrega dentro da rota |
| dia_visita | escolha: segunda a sábado | opcional; dia de contato do televendas ou visita do representante |
| potencial_compra_mensal | Decimal(15,2) | opcional (decisão 176); quanto o cliente compra por mês no total do mercado, informado pelo vendedor. Participação (share of wallet) = média mensal comprada de nós nos 12 meses ÷ potencial; aparece no Painel 360 e nos painéis |
| classificacao_abc | Ouro (A), Prata (B), Bronze (C) | **só leitura** (decisão 175); curva ABC de clientes por receita dos últimos 12 meses, todas as empresas, recalculada todo mês (cortes em `ParametroGeral`); aparece no cadastro, no pedido e no Painel 360 |
| score_pontualidade | 0 a 100, só leitura | **informativo** (decisão 166): calculado pelos títulos dos últimos 12 meses em todas as empresas — percentual pago em dia e atraso médio em dias. Não muda limite nem bloqueia; aparece no Painel 360, no pedido e na aba Financeiro |
| janela_recebimento | dias da semana, horário inicial e final, exige agendamento (bool), restrição de veículo (texto ou tipos não permitidos) | opcional (decisão 221); usada na montagem da carga e na lista do motorista |
| entrega_so_com_pagamento | booleano | padrão não (decisão 225); sugerido no pedido |
| status_comercial | escolha: Lead, Prospectado, Ativo, Inativo | **só leitura, calculado pelo sistema** (decisão 129, regras abaixo); igual em todas as empresas |

**Status comercial automático (decisão 129).** É separado do status financeiro (ATIVO/BLOQUEADO/INATIVO da aba Financeiro) e não bloqueia vendas.
- **Lead:** cadastrado, nunca comprou, sem contato comercial nem orçamento.
- **Prospectado:** nunca comprou, mas já tem contato registrado ou orçamento.
- **Ativo:** tem venda faturada há até N dias (parâmetro geral `dias_sem_compra_para_inativo`, **padrão 60**).
- **Inativo:** já comprou e está há mais de N dias sem compra, em qualquer empresa.
- A mudança acontece na rotina diária e nos eventos (contato, orçamento, faturamento), fica no histórico e na linha do tempo do cliente.
- **Relatório de resgate:** clientes que viraram Inativo no período, com dono da carteira, última compra e valor médio; pode ser agendado por e-mail.
- Não se confunde com a carteira que vence: são dois prazos, cada um com o seu parâmetro.

### Vendedores e representantes
- **Vendedor:** funcionário interno. **Representante:** externo, normalmente pessoa jurídica.
- **Televendas:** vendedor com a opção `eh_televendas` marcada; pode vender para qualquer cliente da base.
- `percentual_carteira_na_divisao` (aba do vendedor/representante): parte da comissão que fica com ele quando o televendas vende
  para um cliente da sua carteira; vazio = usa o percentual geral (`09_comissoes.md`).
- **Cliente novo:** fica na base do televendas (sem dono de carteira), salvo se cadastrado por um usuário ligado a um vendedor
  ou representante — nesse caso entra na carteira de quem cadastrou.
- **As regras são as mesmas para os dois** (pedidos, metas, comissão); a diferença é só a marcação do papel e a carteira.
- Uma pessoa com papel Vendedor ou Representante pode ser ligada a um `Usuario` do sistema (campo `usuario`, opcional),
  para o sistema saber quem está vendendo.

### Dados da transportadora (aba "Transporte", só para papel Transportadora)
- `PessoaTransporte` (1 para 1): rntrc (registro na ANTT), observações.
- `Veiculo` (vários por transportadora): placa (validar formato antigo e Mercosul; única), uf, tipo (caminhão, van, utilitário, moto),
  capacidade_kg, **capacidade_m3** (volume útil, decisão 138), tara_kg, renavam, **vencimento_licenciamento**, **proprietario**
  (texto ou FK Pessoa), **reboque** (bool), ativo (decisão 198). Licenciamento a vencer em N dias (`dias_aviso_licenciamento`) ou vencido gera aviso
  na central de notificações e no romaneio.
- `Motorista` (vários por transportadora): nome, cpf (validar), cnh, categoria_cnh, validade_cnh, **validade_exame_toxicologico**
  (decisão 197), telefone, ativo. Com CNH ou exame vencido, o motorista **não pode ser escolhido** no romaneio.
- `PrazoTransportadora` (decisão 227): transportadora, cidade (IBGE), prazo em dias úteis.
- Cada empresa do sistema também é cadastrada como Pessoa com papel Transportadora quando entrega com **frota própria**,
  para ter veículos e motoristas (usados no romaneio e no MDF-e).

### PessoaFiscal (1 para 1 com Pessoa)
| Campo | Tipo | Regra |
| --- | --- | --- |
| indicador_ie | escolha: 1 Contribuinte / 2 Isento / 9 Não contribuinte | padrão da NF-e (substitui o checkbox "Contribuinte de ICMS") |
| inscricao_estadual | texto | obrigatório se indicador = 1; validar por UF |
| inscricao_municipal | texto | opcional |
| cnae | texto (7 dígitos) | opcional |
| suframa | texto | opcional |
| regime_tributario | escolha: Simples, Presumido, Real, MEI | importante para cálculo de impostos e para a CBS/IBS |
| compra_para | escolha: Revenda (inclui industrialização) / Uso e consumo | dec. 537; padrão Revenda para contribuinte (indicador 1); não contribuinte é sempre Uso e consumo; pode ser trocado no pedido; diz na nota se o cliente é consumidor final e escolhe a regra tributária (`07_fiscal.md`) |
| esfera_publica | escolha: vazia, União, Estado, DF, Município | dec. 534, 537; sugerida pela natureza jurídica da consulta de CNPJ (administração pública); preenchida, a pessoa é órgão público nas regras tributárias e a nota leva o grupo de compra governamental (`07_fiscal.md`) |
| responsavel_retencao_icms_st | escolha | opcional |
| ignora_conferencia_tributaria | booleano | só para fornecedor; padrão desmarcado (dec. 530). Marcado, as notas dele não geram as pendências da conferência tributária na entrada (`06_compras.md`): para fornecedor sem critério na classificação fiscal das notas. Marcar exige `fiscal.gerir_grupos` e motivo, e fica no histórico |

**Prontidão fiscal do cliente (dec. 499).** O cliente mostra **Pronto para nota** ou a lista do que falta: CPF ou CNPJ; indicador de
IE coerente com a IE (contribuinte com IE válida para a UF); endereço principal com CEP, logradouro, número, bairro e município pelo
código IBGE; e-mail para o XML (contato que recebe documentos ou o e-mail da pessoa). Calculado pelo service único da prontidão fiscal
ao salvar (arquitetura 2.9) e gravado para filtrar; não bloqueia nada antes da etapa 5 e aparece no relatório Pendências fiscais
(`02_produtos.md`). O cliente "Consumidor não identificado" fica fora. Na etapa 5, a IE também é conferida na consulta de cadastro
da SEFAZ, quando a API fiscal oferecer (`07_fiscal.md`).

### Sócios do cliente — `SocioPessoa` (`CompartilhadoModel`, dec. 507)
pessoa (cliente pessoa jurídica), nome do sócio, documento como vem da consulta (CNPJ do sócio pessoa jurídica ou CPF com os dígitos
que a Receita mostra), qualificação, data de entrada. Preenchido pela consulta do CNPJ (BrasilAPI) e atualizado na reconsulta
(`dias_reconsulta_cnpj`, dec. 485); não se digita. Dado público da Receita, usado só na análise de crédito.
- **Sócio em comum:** mesmo CNPJ de sócio, ou mesmo nome com os mesmos dígitos visíveis do CPF. Ao consultar o CNPJ e na aba
  Financeiro, o cliente mostra os outros clientes com sócio em comum — em destaque os bloqueados, com títulos em atraso ou de grupo
  econômico —, com o botão para incluir no grupo (para quem pode alterar o grupo econômico).
- O mesmo aviso aparece na liberação de crédito do pedido (`04_vendas.md`). Relatório **Clientes com sócios em comum** (tela Qualidade dos
  cadastros, `02_produtos.md`), para montar os grupos econômicos.

### TipoEndereco (`CompartilhadoModel`)
Tabela auxiliar cadastrada previamente. Mesmas regras do Segmento e do Setor.
Sugestão de carga inicial: Comercial, Cobrança, Entrega, Residencial, Depósito, Obra.
| Campo | Tipo | Regra |
| --- | --- | --- |
| nome | texto | obrigatório; único no sistema |
| ativo | booleano | tipo inativo não aparece para escolha |

Não pode ser apagado se houver endereço vinculado (`on_delete=PROTECT`); só inativar.

### Endereco (`CompartilhadoModel`, um ou mais por pessoa)
| Campo | Tipo | Regra |
| --- | --- | --- |
| tipo | FK para TipoEndereco | escolhido na lista de tipos ativos |
| principal | booleano | exatamente um endereço principal por pessoa (usado na nota fiscal) |
| cep, logradouro, numero, complemento, bairro | texto | CEP preenche o restante |
| municipio_ibge | código IBGE (7 dígitos) | obrigatório na NF-e |
| cidade, uf | texto | |
| pais | código (padrão 1058, Brasil) | |
| ponto_referencia | texto | opcional |
| local | texto livre | **obrigatório**; descreve a que se refere o endereço (ex.: "Almoxarifado da Secretaria de Saúde", "Escola Estadual X – portão 2") |
| contato | FK para Contato | opcional; só contatos **da mesma pessoa**; se o contato for removido, o vínculo fica vazio (`SET_NULL`) |
| latitude, longitude | Decimal(9,6) | opcionais (decisão 130); usados na roteirização futura; latitude entre −90 e 90, longitude entre −180 e 180; os dois juntos ou nenhum |
| link_maps | URL | opcional; link da localização no Google Maps; aceitar só links do Google Maps (google.com/maps, maps.google.com, maps.app.goo.gl, goo.gl/maps) |

No formulário do endereço, o campo Contato lista apenas os contatos já cadastrados nessa pessoa
(um contato recém-incluído na mesma tela deve aparecer na lista sem precisar salvar antes).
Na listagem de endereços, mostrar nome, telefone e WhatsApp do contato vinculado.

Na tela e na listagem de endereços, o `link_maps` aparece como botão "Abrir no Maps" (abre em nova aba).

**Localização exata (decisão 130).** O botão **"Ajustar no Maps"** abre o Google Maps no ponto atual (coordenadas, ou o endereço
quando ainda não há coordenadas). O usuário acha o ponto exato, copia as coordenadas (ou o link) e cola no campo "Localização":
o sistema extrai latitude e longitude e atualiza o `link_maps`. Sem chave paga do Google e sem mapa embutido na tela.
Link curto que não traz coordenadas é aceito só como link; o sistema pede as coordenadas.

### Setor (`CompartilhadoModel`)
Tabela auxiliar cadastrada previamente (ex.: Compras, Financeiro, Fiscal, Diretoria). Mesmas regras do Segmento.
| Campo | Tipo | Regra |
| --- | --- | --- |
| nome | texto | obrigatório; único no sistema |
| ativo | booleano | setor inativo não aparece para escolha |

Não pode ser apagado se houver contato vinculado (`on_delete=PROTECT`); só inativar.

### Contato (`CompartilhadoModel`, zero, um ou mais por pessoa — opcional)
Substitui a aba "Telefones" do sistema atual.
| Campo | Tipo | Regra |
| --- | --- | --- |
| pessoa | FK para Pessoa | obrigatório |
| nome | texto | obrigatório |
| email | e-mail | validar formato |
| telefone | texto, só dígitos (DDD + número) | validar 10 ou 11 dígitos |
| whatsapp | booleano | indica se o telefone tem WhatsApp |
| setor | FK para Setor | escolhido na lista de setores ativos |
| data_nascimento | data (dia/mês/ano) | opcional; não pode ser data futura |
| recebe_documentos | booleano | padrão não (levantamento 15); exige e-mail. Recebe NF-e, DANFE, XML, boletos e faturas; sem contato marcado, vale o e-mail da pessoa |
| recebe_copia_pedido | booleano | padrão não (decisão 131); exige e-mail. Ao **aprovar** o pedido, o sistema envia o PDF por e-mail aos contatos marcados; o envio fica no histórico do pedido |

Pelo menos e-mail ou telefone deve ser preenchido.
Na tela da pessoa, os contatos aparecem numa lista editável (incluir, alterar e remover linhas sem sair do cadastro).

### PessoaFinanceiro (`CompartilhadoModel`, 1 para 1 com Pessoa) — aba Financeiro
| Campo | Tipo | Regra |
| --- | --- | --- |
| limite_credito | Decimal(15,2) | padrão 0; não pode ser negativo. **Cliente novo nasce com limite zero** (dec. 256): só compra à vista até a análise de crédito; o segmento não sugere limite. Cliente **importado** mantém o limite do sistema atual (`13_implantacao.md`) |
| data_consulta_serasa | data | opcional; não pode ser futura |
| situacao_serasa | texto livre | opcional (ex.: "Sem restrições", "2 protestos") |
| (aviso de reanálise) | calculado | consulta Serasa com mais de N meses (`meses_reanalise_credito`) ou nunca feita, em cliente com limite de crédito: aparece em destaque na aba e na central de notificações do financeiro |
| status | escolha: ATIVO, BLOQUEADO, INATIVO | obrigatório; padrão ATIVO |
| motivo_bloqueio | texto livre | **obrigatório quando status = BLOQUEADO**; limpo ao voltar para ATIVO |
| bloqueia_por_atraso | booleano | padrão não |
| dias_para_bloqueio | inteiro ≥ 0 | obrigatório quando `bloqueia_por_atraso` = sim; dias de atraso tolerados |
| bloqueio_automatico | booleano, só leitura | marcado quando o status BLOQUEADO foi aplicado pelo sistema por atraso; é o que permite o desbloqueio automático |
| tabela_preco | FK para TabelaPreco | opcional; só tabelas ativas; `PROTECT` |
| tipo_nota | escolha: Fiscal, Gerencial, A combinar | obrigatório; padrão Fiscal |
| condicao_pagamento | FK para CondicaoPagamento | opcional; padrão sugerido nos pedidos; só condições ativas; `PROTECT` |
| grupo_economico | FK para GrupoEconomico | opcional; no máximo um grupo por pessoa (decisão 125); `PROTECT` |
| restringe_formas_pagamento | booleano | padrão não (decisão 128). Marcado: o pedido só aceita as formas da lista abaixo |
| formas_pagamento_autorizadas | ManyToMany para FormaPagamento | obrigatório ao menos uma quando a opção acima está marcada; só formas ativas |
| Data do cadastro | somente leitura | exibe `Pessoa.criado_em` (data e hora) e o usuário que cadastrou |
| Última atualização | somente leitura | exibe `Pessoa.atualizado_em` (data e hora) e o usuário que alterou |

Campos de data em `Pessoa`: `criado_em` (`auto_now_add`) e `atualizado_em` (`auto_now`), ambos não editáveis.
A última atualização considera qualquer alteração no cadastro **ou** nas suas abas (contatos, endereços,
datas especiais, dados fiscais, financeiro): o `services.py` atualiza `Pessoa.atualizado_em` ao salvar esses registros.
Os usuários vêm do histórico (`simple_history`).

Regras:
- Tudo vale para **todas as empresas**: o crédito disponível = limite − títulos em aberto do cliente em todas as empresas,
  e um status BLOQUEADO ou INATIVO impede vendas em todas as empresas.
- Status INATIVO = cliente sem relação comercial ativa; é diferente de inativar o cadastro da pessoa (`ativo`).
- Toda mudança de status fica no histórico (quem, quando, motivo).
- **Fase de Financeiro:** se `bloqueia_por_atraso` = sim e houver título vencido há mais de `dias_para_bloqueio` dias
  em qualquer empresa, o status passa a BLOQUEADO automaticamente, com motivo
  "Atraso superior a N dias". A conferência acontece na rotina diária e também **na hora do pedido**.
- **Desbloqueio:** se o bloqueio foi automático por atraso e os títulos vencidos foram pagos, o sistema volta o status para ATIVO
  sozinho; bloqueio feito manualmente só é desfeito por quem tem `cadastros.bloquear_cliente` (`03_financeiro.md`).
- **Grupo econômico (decisão 125):** o pedido precisa caber **no limite do CNPJ e no limite global do grupo** (regras abaixo).
- **Motivo obrigatório** (decisão 167): alterar o limite de crédito (do cliente ou do grupo, `cadastros.alterar_limite_credito`) ou desbloquear um cliente
  (`cadastros.bloquear_cliente`) exige motivo,
  gravado no histórico e em `LogAcaoSensivel`.
- **Cliente bloqueado comprando à vista** (decisão 169): pedido com forma à vista e **pagamento antecipado** (Pix ou dinheiro) é aceito
  para cliente BLOQUEADO. O pedido fica com o bloqueio "Aguardando pagamento antecipado" e segue sozinho quando o pagamento é
  baixado (Pix pelo Inter ou recebimento no caixa). Pedido a prazo continua bloqueado. Cliente INATIVO segue a regra normal.
- **Formas de pagamento (decisão 128):** com `restringe_formas_pagamento` marcado, pedido com forma fora da lista é rejeitado;
  desmarcado, o cliente aceita qualquer forma ativa.
- **Fase de Vendas:** `tipo_nota` define o padrão sugerido no pedido; `tabela_preco` define os preços sugeridos.

### Contas bancárias e chaves Pix — `ContaBancariaPessoa` (`CompartilhadoModel`, levantamento 15)
pessoa, tipo (Conta ou Pix), banco, agência, conta, tipo de conta, tipo da chave Pix (CPF/CNPJ, e-mail, telefone, aleatória), chave,
titular, CPF ou CNPJ do titular, principal, situação (Aguardando aprovação, Aprovada, Inativa), aprovada por e em.
- Sugerida nos dados para pagamento do título a pagar (`03_financeiro.md`, dec. 210) e na devolução de crédito em Pix ao cliente.
- **Fornecedor** (dec. 428): incluir ou alterar conta ou chave exige **aprovação de outro usuário** (`cadastros.aprovar_dados_bancarios`;
  quem alterou não aprova); o pedido de aprovação vai pelo sino e pelo Telegram, e pagamentos para a conta nova ficam bloqueados por
  **24 horas** depois da aprovação (`horas_carencia_dados_bancarios`). Tudo grava `LogAcaoSensivel`.
- Chave do tipo CPF ou CNPJ diferente do documento da pessoa pede confirmação.

### Dados do contador (aba "Contador", só para papel Contador, dec. 365)
`PessoaContador` (1 para 1): crc, uf_crc, validade_crc (aviso na central antes de vencer). A pessoa é ligada às empresas em
`Empresa.contador` (`11_configuracoes.md`).

### GrupoEconomico (`CompartilhadoModel`) — grupo econômico de clientes (decisão 125)
Reúne **quaisquer CNPJs ou CPFs** de clientes (não precisa ser matriz e filial) sob um limite de crédito global.
Não é o grupo de empresas do App (que não existe): é só um agrupamento de clientes para crédito.
| Campo | Tipo | Regra |
| --- | --- | --- |
| nome | texto | obrigatório; único no sistema |
| limite_credito_global | Decimal(15,2) | obrigatório; ≥ 0 |
| observacoes | texto | opcional |
| ativo | booleano | grupo inativo deixa de ser conferido; os clientes voltam a valer só pelo limite próprio |

Regras:
- Cada cliente continua com o **seu limite** (`PessoaFinanceiro.limite_credito`); o grupo tem o **limite global**.
- Crédito disponível do grupo = limite global − títulos em aberto de **todos os clientes do grupo, em todas as empresas**.
- O pedido a prazo passa se couber **nos dois**: no disponível do cliente e no disponível do grupo. Se faltar em qualquer um,
  gera bloqueio de crédito, e a mensagem diz qual limite estourou.
- A soma dos limites individuais pode ser maior que o global (a tela avisa); quem manda é o menor disponível.
- Tela do grupo: membros, limite e uso de cada um, uso total e disponível do grupo. Incluir ou retirar membro e alterar o
  limite global exigem permissão e gravam `LogAcaoSensivel`.
- Na aba Financeiro do cliente aparecem o grupo, o limite global e o disponível do grupo.
- **Alerta de uso do grupo** (decisão 168): quando o uso passa do percentual do limite global (`alerta_grupo_economico_percentual`, padrão 80%), o financeiro e o
  dono da carteira recebem aviso na central de notificações, uma vez por faixa atingida. Não há distribuição automática de limite.
- **Atraso bloqueia o grupo inteiro** (decisão 147): quando um CNPJ do grupo é bloqueado automaticamente por atraso, **todos os
  membros** ficam BLOQUEADOS, com o motivo "Atraso no grupo econômico: {nome do cliente em atraso}" e `bloqueio_automatico` marcado.
  Quando o atraso é quitado, o desbloqueio automático vale para todos. Bloqueio manual de um cliente não se espalha pelo grupo.

### TabelaPreco (`CompartilhadoModel`) — estrutura mínima agora
Criar já nesta fase só com nome e ativo, para permitir o vínculo; itens e preços entram na fase de Vendas.

### CondicaoPagamento (`CompartilhadoModel`) — estrutura mínima agora
Criar já nesta fase só com nome e ativo (ex.: "À vista", "30/60/90 dias"), para permitir o vínculo;
parcelas e prazos entram na fase de Financeiro.

### DataEspecial (`CompartilhadoModel`, zero, uma ou mais por pessoa)
Datas que se repetem com uma periodicidade (ex.: fundação da empresa — anual; reunião de acompanhamento — mensal).
| Campo | Tipo | Regra |
| --- | --- | --- |
| pessoa | FK para Pessoa | obrigatório |
| data | data (dia/mês/ano) | obrigatório; data de referência (primeira ocorrência) |
| periodicidade | escolha: Única, Semanal, Mensal, Anual | obrigatório |
| descricao | texto | obrigatório; diz o que é a data |
| contato | FK para Contato | preenchido só nas datas geradas automaticamente (aniversário); `CASCADE` |
| automatica | booleano | indica data gerada pelo sistema; não pode ser editada nem removida manualmente |

**Aniversário automático do contato** (regra em `services.py`, não em signals):
- Ao salvar um contato **com** data de nascimento, o sistema cria (ou atualiza) uma data especial na pessoa:
  data = data de nascimento, periodicidade = Anual, descrição = "Aniversário de {nome do contato}", automatica = sim.
- Se o nome ou a data de nascimento do contato mudar, a data especial é atualizada.
- Se a data de nascimento for apagada, ou o contato for removido, a data especial automática é removida.
- Cada contato tem no máximo uma data especial automática (único por contato).
- Na tela, as datas automáticas aparecem identificadas (ex.: ícone de bolo) e só podem ser alteradas pelo cadastro do contato.

Regras de repetição (função `proxima_ocorrencia(data_especial, hoje)` em `services.py`):
- **Única:** não se repete; a próxima ocorrência é a própria data, se ainda não passou; senão, nenhuma.
- **Semanal:** mesmo dia da semana da data de referência, toda semana.
- **Mensal:** mesmo dia do mês; se o mês não tiver esse dia (ex.: 31), usar o último dia do mês.
- **Anual:** mesmo dia e mês; 29/02 cai em 28/02 nos anos não bissextos.
- A data de referência pode ser passada (ex.: fundação em 1998); a próxima ocorrência é sempre calculada a partir de hoje.

Na tela, exibir a data (dd/mm/aaaa), a periodicidade e a próxima ocorrência. Lista editável dentro do cadastro da pessoa.

### Anexo (`CompartilhadoModel`, zero, um ou mais por pessoa) — aba Arquivos
Funciona como um pequeno "drive" de documentos da pessoa (contrato social, cartão CNPJ, certidões, fotos etc.).
| Campo | Tipo | Regra |
| --- | --- | --- |
| pessoa | FK para Pessoa | obrigatório |
| arquivo | FileField | obrigatório; PDF, JPG, JPEG, PNG ou WEBP; até 10 MB por arquivo |
| nome | texto | obrigatório; preenchido com o nome original, editável |
| data_validade | data | opcional |
| confidencial | booleano | padrão não (decisão 171); só quem tem `cadastros.ver_anexo_confidencial` vê, baixa ou altera |
| bloqueia_compra_se_vencido | booleano | padrão não (decisão 170); em fornecedor, documento obrigatório (alvará, licença sanitária): vencido, bloqueia a aprovação de pedidos de compra (`06_compras.md`) |
| dias_aviso | inteiro ≥ 0 | **obrigatório quando houver data de validade**; dias de antecedência para avisar o vencimento; vem preenchido com 10, editável; fica vazio sem validade |
| descricao | texto | opcional |
| tipo_mime, tamanho_bytes | automáticos | preenchidos no envio |
| enviado_por, enviado_em | automáticos | usuário e data/hora do envio |
| ativo | booleano | remoção lógica: o arquivo sai da lista, mas continua guardado |

Contratos e outros PDFs do cadastro podem ser **assinados com certificado digital** e ter as assinaturas conferidas; a versão
assinada fica ao lado do original (etapa 2, dec. 524, `11_configuracoes.md`).

Tela:
- Enviar vários arquivos de uma vez, clicando ou arrastando para a área de envio
- Lista com ícone/miniatura e as colunas: **nome do arquivo**, **data de inserção**,
  **data de validade**, situação, quem enviou
- Situação calculada pela validade: **Válido** (verde), **Vence em breve** (amarelo, dentro de `dias_aviso`),
  **Vencido** (vermelho), **Sem validade** (cinza)
- Filtro por situação; ordenação por validade
- Tela geral "Documentos a vencer": todos os anexos vencidos ou vencendo de todas as pessoas
- Visualizar PDF e imagem na própria tela (sem baixar), baixar, renomear e remover
- Busca por nome e filtro por tipo (PDF ou imagem)

Segurança e armazenamento:
- Validar o tipo pelo **conteúdo** do arquivo, não só pela extensão
- Arquivos **privados**: download só por uma view autenticada que confere login e permissão; nunca por link público
- Salvar com nome interno aleatório
- Armazenamento em disco (pasta/volume `media`, fora do Git), tanto em desenvolvimento quanto no servidor de produção; incluído no backup diário
- Permissões próprias: ver anexos, enviar anexos, remover anexos

## 3. Funcionalidades

- Busca de CEP preenchendo endereço e código IBGE (ex.: ViaCEP ou BrasilAPI)
- Busca de CNPJ preenchendo razão social, fantasia, CNAE, endereço e data de abertura, só leitura (ex.: BrasilAPI)
- **Cliente novo dentro do pedido** (dec. 444): cadastro rápido com o CNPJ (busca na Receita) e o segmento, com limite zero; o resto
  fica para depois. No balcão (etapa 5), **cliente avulso** pessoa física só com nome e CPF, para ligar a venda ao cliente (A01).
- Validação de CPF, CNPJ e Inscrição Estadual
- Tela de cadastro de Segmentos (listar, incluir, alterar, inativar)
- Tela de cadastro de Setores (listar, incluir, alterar, inativar)
- Tela de cadastro de Tipos de Endereço (listar, incluir, alterar, inativar)
- Na tela da pessoa, endereços numa lista editável; ao marcar um como principal, o anterior deixa de ser
- No cadastro da pessoa, campo Segmentos com seleção múltipla (caixas de marcar ou lista com busca) dos segmentos ativos
- A validação de "ao menos um segmento" fica no formulário e no `services.py` (ManyToMany não é validado pelo banco)
- Listagem com filtros por papel, segmento, representante, rota, nome, CPF/CNPJ, cidade e situação (ativo/inativo); exportar a
  listagem exige `cadastros.exportar_pessoas` (dec. 301)
- Transferência de carteira em lote: mover clientes de um representante para outro, com registro no histórico
- Histórico de alterações visível na tela
- Botões: Salvar, Limpar, Localizar, Imprimir, Histórico
- Permissões separadas: ver, incluir, alterar, inativar

## 4. Melhorias em relação ao sistema atual

- "Contribuinte de ICMS" vira o indicador oficial da NF-e (1/2/9), evitando rejeição de notas.
- Município pelo código IBGE (exigido nas notas).
- Telefones e endereços em tabelas próprias, sem limite de quantidade.
- Regime tributário no cadastro, preparando a reforma tributária.
- Histórico automático de quem alterou o quê e quando.

## 5. Testes obrigatórios

- CPF/CNPJ inválido é rejeitado
- CPF/CNPJ duplicado é rejeitado, mesmo quando o cadastro é feito a partir de empresas diferentes
- Pessoa cadastrada pela empresa A aparece para a empresa B
- Usuário sem a permissão de ver pessoas na empresa ativa não acessa o cadastro
- Código é sequencial único no sistema e não repete com dois cadastros simultâneos
- A primeira pessoa recebe o código 100001; parâmetro alterado para um valor abaixo do último código não faz a sequência voltar
- Bloqueio feito na empresa A impede vendas também na empresa B
- Limite de crédito negativo é rejeitado
- Data de consulta Serasa futura é rejeitada
- Status BLOQUEADO sem motivo é rejeitado
- Bloqueia por atraso marcado sem dias para bloqueio é rejeitado
- Tabela de preço inativa não pode ser vinculada
- Condição de pagamento inativa não pode ser vinculada
- Envio de PDF e imagem é aceito; outros formatos (ex.: .exe, .docx) são rejeitados
- Arquivo renomeado para .pdf mas com outro conteúdo é rejeitado
- Arquivo acima de 10 MB é rejeitado
- Anexo com data de validade e sem dias de antecedência é rejeitado
- Dias de antecedência são definidos por anexo (dois anexos do mesmo tipo podem ter avisos diferentes)
- Situação: vencido quando validade < hoje; vence em breve quando faltam até `dias_aviso` dias; válido nos demais; sem validade quando vazia
- Tela "Documentos a vencer" mostra só anexos ativos (os removidos não aparecem)
- Usuário sem login ou sem permissão não consegue baixar o anexo, nem com o link direto
- Remover um anexo tira da lista mas mantém o arquivo guardado
- Data do cadastro é preenchida ao criar e nunca muda
- Alterar um contato ou endereço atualiza a data de última atualização da pessoa
- Datas de cadastro e atualização não podem ser editadas pela tela
- Mudança de status fica registrada no histórico
- Pessoa com vários endereços de tipos diferentes é salva corretamente
- Tipo de endereço inativo não pode ser escolhido
- Link do Maps válido (Google Maps) é aceito; link de outro site é rejeitado
- Endereço sem local é rejeitado
- Endereço sem link do Maps é salvo normalmente
- Endereço aceita contato da mesma pessoa e rejeita contato de outra pessoa
- Ao remover um contato, os endereços vinculados continuam existindo, sem contato
- Data especial sem data, periodicidade ou descrição é rejeitada
- Próxima ocorrência semanal cai no mesmo dia da semana
- Próxima ocorrência mensal do dia 31 cai no último dia em meses de 30 dias e em fevereiro
- Próxima ocorrência anual de 29/02 cai em 28/02 em ano não bissexto
- Data de referência no passado calcula a próxima ocorrência a partir de hoje; se a ocorrência é hoje, retorna hoje
- Data única futura retorna a própria data; data única passada retorna nenhuma
- Contato salvo com data de nascimento gera data especial anual "Aniversário de {nome}"
- Alterar nome ou nascimento do contato atualiza a data automática (sem duplicar)
- Apagar a data de nascimento ou remover o contato remove a data automática
- Data automática não pode ser editada nem removida pela tela de datas especiais
- Pessoa com várias datas especiais é salva corretamente
- Contato sem data de nascimento é salvo; com data futura é rejeitado
- Pessoa sem contatos é salva corretamente
- Pessoa com dois ou mais contatos é salva corretamente
- Setor inativo não pode ser escolhido no contato
- Contato sem nome, ou sem e-mail e sem telefone, é rejeitado
- Telefone com quantidade de dígitos inválida é rejeitado
- Pessoa sem nenhum segmento é rejeitada
- Pessoa com dois ou mais segmentos é salva corretamente
- Filtro por segmento retorna pessoas que têm aquele segmento entre os seus
- Segmento com nome repetido é rejeitado
- Segmento inativo não aparece na lista de seleção
- Segmento com pessoas vinculadas não pode ser apagado
- Contribuinte (indicador 1) sem Inscrição Estadual é rejeitado
- Não contribuinte é sempre "uso e consumo"; contribuinte nasce como "revenda" (dec. 537)
- Consulta de CNPJ com natureza jurídica da administração pública sugere a esfera do órgão (dec. 537)
- Só um endereço principal por pessoa
- Inativar não apaga o registro

- Só pessoa com papel Representante ou Vendedor pode ser dona de carteira
- Transferência de carteira em lote move todos os clientes selecionados e registra no histórico
- Placa em formato inválido ou repetida é rejeitada; CNH vencida gera aviso ao montar o romaneio
- Aba Comercial só aparece para Cliente; aba Transporte só para Transportadora
- Grupo econômico: pedido dentro do limite do cliente, mas acima do disponível do grupo, gera bloqueio de crédito; e o contrário também
- Títulos em aberto de qualquer membro, em qualquer empresa, reduzem o disponível do grupo; pessoa não entra em dois grupos
- Cliente com formas restritas rejeita forma fora da lista; sem a opção marcada, aceita qualquer forma ativa; opção marcada sem nenhuma forma é rejeitada
- Status comercial: Lead → Prospectado ao registrar contato ou orçamento; → Ativo ao faturar; → Inativo após N dias sem compra; volta a Ativo ao comprar
- Latitude e longitude fora da faixa, ou só uma delas, são rejeitadas; colar coordenadas preenche os dois campos
- Contato marcado para receber cópia sem e-mail é rejeitado; aprovar o pedido envia o PDF só aos marcados
- Consulta de CNPJ grava a situação na Receita; situação diferente de ATIVA mostra aviso
- Bloqueio automático por atraso de um membro bloqueia todos os membros do grupo; a quitação desbloqueia todos; bloqueio manual não se espalha
- Motorista com CNH ou exame toxicológico vencido não aparece para escolha no romaneio
- Anexo confidencial não é listado nem baixado por usuário sem a permissão
- Alterar limite ou desbloquear sem motivo é rejeitado
- Cliente bloqueado: pedido à vista com pagamento antecipado é liberado ao baixar o pagamento; pedido a prazo continua bloqueado
- Grupo econômico acima de 80% do limite gera um único aviso por faixa
- Score: títulos pagos em dia somam 100; atrasos reduzem conforme a regra; o score não altera limite nem status
- Segmento com tabela e condição padrão preenche a aba Financeiro do cliente novo, sem sobrescrever o que já foi informado

- Conta ou chave Pix de fornecedor incluída ou alterada fica Aguardando aprovação; quem alterou não aprova; pagamento para a conta nova
  é recusado nas 24 horas seguintes à aprovação.
- O lembrete de venda aparece ao abrir orçamento e pedido do cliente.
- Cliente com CNPJ não ATIVO: pedido a prazo vai para liberação; à vista segue; a reconsulta atualiza a situação e a data.
- Cliente contribuinte sem IE, ou sem município IBGE no endereço principal, não fica pronto para nota e aparece em Pendências
  fiscais; com tudo preenchido, fica pronto; o "Consumidor não identificado" não aparece.
- Dois clientes com o mesmo sócio (mesmo CNPJ de sócio, ou mesmo nome e mesmos dígitos visíveis do CPF) mostram o aviso um no
  outro, com o bloqueado em destaque; sócio de mesmo nome com outros dígitos não gera aviso.

## 6. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
Fora do escopo deste módulo: rede de clientes (dec. 126) e mix de produtos por cliente (dec. 127).
