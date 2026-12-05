# Especificação — Produtos e Serviços (app `cadastros`)

**App Django:** `cadastros` · **Etapas:** 1; 5 (conferência fiscal antes da nota e grupo tributário nas ações em lote)

**Cadastro unificado**: a base do produto (código, descrição, unidade, dados fiscais) é **a mesma em todas as empresas**
(`CompartilhadoModel`), e o código do produto é o mesmo em todas. Dentro do produto, a aba **"Por empresa"** guarda as
informações que variam de empresa para empresa (`ProdutoEmpresa`), como o valor de venda. O estoque fica no módulo de estoque.

As empresas são **distribuidoras atacadistas com foco em venda B2B**: o produto é comprado em embalagens (caixa, fardo),
guardado em **unidade mínima** e vendido em unidade ou em embalagens (aba **"Embalagens"**).

## 1. Models

### Tabelas auxiliares (`CompartilhadoModel`, mesmas regras de Segmento: nome único no sistema, ativo, `PROTECT`)
- **UnidadeMedida:** sigla (UN, CX, FD, KG, M, L, H), descrição, aceita_fracao (bool).
- **Marca:** nome. É também o **fabricante** (decisão 165): um campo só, rotulado "Marca / Fabricante".

### GrupoProduto (`CompartilhadoModel`) — grupos em dois níveis: pai e filho
É a classificação do produto (antes chamada de categoria). Não confundir com a antiga entidade Grupo de empresas, que não existe.
| Campo | Tipo | Regra |
| --- | --- | --- |
| nome | texto | obrigatório; único dentro do mesmo pai |
| grupo_pai | FK GrupoProduto | vazio = grupo pai; preenchido = grupo filho. Só dois níveis |
| margem_minima_percentual | Decimal(5,2) | opcional; 0 a 100 |
| comissao_percentual | Decimal(5,2) | opcional; 0 a 100 |
| ativo | booleano | |
| lucro_desejado_percentual | Decimal(5,2) | opcional; ≥ 0 (decisão 139) |
| desconto_maximo_vendedor, desconto_maximo_gerente | Decimal(5,2) | opcionais; de 0 a 100 (dec. 389) |

**Regra de busca em cascata (margem mínima, comissão e desconto máximo):** o sistema usa o valor do **produto**; se estiver vazio,
o do **grupo filho**; se estiver vazio, o do **grupo pai**. Se nenhum tiver valor: não há margem mínima (não bloqueia)
e a comissão é zero. A função de busca fica em `cadastros/services.py` e é a única usada por vendas e comissões.

**Margem mínima** é única (igual em todas as empresas). **Comissão pode variar por empresa** (decisão 2026-11-15):
em cada nível da cascata, se existir um percentual específico da empresa, ele vale sobre o geral.
Ordem completa da comissão: produto na empresa (`ProdutoEmpresa.comissao_percentual`) → produto → grupo filho na empresa →
grupo filho → grupo pai na empresa → grupo pai.

**Desconto máximo** (dec. 389): no produto, no grupo filho e no grupo pai há o limite do **vendedor** e o do **gerente**, com a mesma
busca em cascata e **valores por empresa**, como na comissão (dec. 477): produto na empresa → produto → grupo filho na
empresa → grupo filho → grupo pai na empresa → grupo pai. O nível do usuário (Vendedor ou Gerente) vem dos perfis
(`11_configuracoes.md`, seção 3). Vazio em toda a cascata = desconto manual só com liberação.

**Lucro desejado (decisão 139):** percentual informado no **produto** (`Produto.lucro_desejado_percentual`), no **grupo filho** ou no
**grupo pai**, com a mesma busca em cascata. É único (igual em todas as empresas), como a margem mínima.
- **Aplicado sobre o custo** (decisão 152): preço sugerido = custo × (1 + lucro desejado ÷ 100). Ex.: custo 10,00 e 30% → 13,00.
- É o valor que a **formação de preço** (`04_vendas.md`) já traz preenchido.
- Quando o custo muda numa entrada de compra, o produto entra na lista **"Preços a revisar"** da empresa, com o preço atual,
  o preço sugerido pelo lucro desejado e a margem resultante. **Nada muda sozinho:** o usuário aceita, ajusta ou ignora.
- Como a margem mínima é sobre o preço, o cadastro avisa quando o lucro desejado resulta em margem abaixo da mínima
  (margem resultante = lucro ÷ (100 + lucro); ex.: 30% sobre o custo = 23,08% de margem).

### GrupoProdutoEmpresa (`EmpresaModel`) — comissão e desconto máximo do grupo numa empresa (opcional)
grupo (FK GrupoProduto), empresa, comissao_percentual, desconto_maximo_vendedor, desconto_maximo_gerente (dec. 477). Único por (grupo, empresa). Só é criado quando a empresa tem um
percentual diferente do geral.

### Produto (`CompartilhadoModel`)
| Campo | Tipo | Regra |
| --- | --- | --- |
| codigo | inteiro positivo (até 15 dígitos), único no sistema | **pode ser digitado** na inclusão, por exemplo para manter o código de um fornecedor (dec. 305). Em branco, o sistema dá o próximo da sequência, que começa no parâmetro `codigo_produto_inicial` (padrão **100001**, para todos terem 6 dígitos, dec. 307, 308): último código automático + 1, **pulando os códigos já usados**; um código alto digitado não faz a sequência saltar. Alterável só enquanto o produto não tem movimento. Na importação, o código vem da planilha, já no padrão (dec. 308) |
| tipo | escolha: Produto, Kit | obrigatório. Sem tipo Serviço: serviços são só lançamento financeiro (dec. 326) |
| descricao | texto (até 120) | obrigatório; usada na nota fiscal |
| descricao_complementar | texto longo | opcional |
| codigo_barras | texto (GTIN/EAN) | opcional; validar dígito verificador; único no sistema |
| sku | texto (até 30, letras e números) | opcional; único no sistema; aceito nos lançamentos (dec. 306) |
| codigo_fornecedor | texto | opcional (referência do fabricante) |
| unidade | FK UnidadeMedida | obrigatório; é a **unidade mínima (base)**: todo o estoque é guardado nela |
| grupo | FK GrupoProduto | obrigatório; o produto é ligado a um **grupo filho** |
| margem_minima_percentual | Decimal(5,2) | opcional; se vazio, vale a cascata do grupo |
| comissao_percentual | Decimal(5,2) | opcional; se vazio, vale a cascata do grupo |
| desconto_maximo_vendedor, desconto_maximo_gerente | Decimal(5,2) | opcionais; de 0 a 100; se vazios, vale a cascata do grupo (dec. 389) |
| controla_lote | booleano | padrão não; se sim, toda entrada e saída informa o lote |
| controla_validade | booleano | padrão não; se sim, o lote tem data de validade e a saída segue FEFO (vence primeiro, sai primeiro). Exige `controla_lote` |
| aceita_devolucao | booleano | padrão sim (dec. 257); não marcado, a devolução do produto exige permissão própria |
| marca | FK Marca | opcional |
| controla_estoque | booleano | padrão sim para Produto |
| peso_bruto, peso_liquido | Decimal(15,4) kg | opcionais; usados no frete e na NF-e |
| foto | imagem | opcional |
| ativo | booleano | exclusão lógica |

### ProdutoFiscal (`CompartilhadoModel`, 1 para 1 com Produto)
| Campo | Tipo | Regra |
| --- | --- | --- |
| ncm | texto (8 dígitos) | obrigatório para Produto; validar formato e **existência na tabela NCM vigente** (dec. 499; sem tabela carregada, só o formato); o campo busca por código ou descrição |
| cest | texto (7 dígitos) | opcional; exigido quando o NCM tem substituição tributária |
| origem | escolha 0–8 (tabela da NF-e) | obrigatório para Produto |
| grupo_tributario | FK GrupoTributario (módulo fiscal) | **exceção**: vazio na maioria dos produtos, que recebem o grupo pelo NCM + CEST (`07_fiscal.md`, dec. 529); preenchido só com `fiscal.gerir_grupos` e motivo. O grupo define CFOP, CSOSN, alíquotas e CBS/IBS por natureza. O botão **"Consultar tributação"** busca na API de tributação (dec. 521) a tributação indicada para a venda, como sugestão (`07_fiscal.md`) |

Regras tributárias detalhadas ficam no módulo fiscal (`07_fiscal.md`); o produto só aponta para o grupo tributário.

### Prontidão fiscal do produto (dec. 499)
- **Tabela NCM** (`Ncm`, `CompartilhadoModel`): código (8 dígitos), descrição, início e fim de vigência. Carregada do arquivo
  oficial da tabela NCM vigente por quem tem `cadastros.importar_tabela_ncm`; cada importação mostra o que entrou, mudou e saiu e
  fica registrada.
- **Tabela CEST** (`Cest`, `CompartilhadoModel`, a partir da etapa 5, dec. 542): código, descrição e os NCMs de cada CEST, do
  Convênio ICMS 142/2018, importada como a tabela NCM; ao escolher o NCM, o produto mostra os CEST possíveis.
- O produto mostra **Pronto para nota** ou a lista do que falta: NCM existente e vigente na tabela, origem e unidade; a partir da
  etapa 5, também o grupo tributário (pelo NCM + CEST ou pela exceção do produto, dec. 529), com regra para a natureza Venda, e o
  CEST quando o NCM tem linha com CEST em algum grupo.
- Calculado pelo service único da prontidão fiscal (arquitetura 2.9) ao salvar o produto e, em segundo plano, a cada importação da
  tabela NCM; a parte comum fica gravada no `ProdutoFiscal` (`pronto_para_nota`, `pendencias_fiscais`) para filtrar rápido, e a parte
  da empresa (grupo tributário) é conferida na hora, para a empresa ativa. Não bloqueia nada antes da etapa 5; na etapa 5, a mesma
  conferência roda antes de transmitir a nota (dec. 471, `07_fiscal.md`).
- Relatório **Pendências fiscais**: produtos e clientes ativos que não estão prontos, com o que falta em cada um, filtros e
  exportação (clientes: `01_cadastro_pessoas.md`); no topo, quantos estão prontos e quantos têm cada pendência, e um clique filtra
  por ela (levantamento 17).

### ProdutoEmpresa (`EmpresaModel`) — aba "Por empresa"
Informações do produto que pertencem a **uma empresa**. No máximo um registro por (produto, empresa).
| Campo | Tipo | Regra |
| --- | --- | --- |
| produto | FK Produto | obrigatório |
| empresa | FK Empresa | obrigatório; escolhida na aba |
| ativo | booleano | produto ativo ou inativo **nesta empresa**; padrão sim ao criar o registro |
| preco_venda | Decimal(15,2) | valor de venda do produto nesta empresa; ≥ 0 |
| custo | Decimal(15,6) | custo de referência informado manualmente (ex.: custo de reposição); ≥ 0. É diferente do **custo médio**, que o módulo de estoque calcula sozinho e aparece ao lado, só para leitura |
| ultimo_custo | Decimal(15,6) | **só leitura**; custo unitário da última entrada de compra nesta empresa, com a data; atualizado pelo recebimento |
| estoque_minimo | Decimal(15,4) | opcional; ≥ 0; usado no relatório de produtos abaixo do mínimo |
| estoque_maximo | Decimal(15,4) | opcional; ≥ estoque mínimo; **teto da sugestão de compra** (`06_compras.md`) |
| ponto_pedido | Decimal(15,4), **só leitura** | calculado todo dia: venda média diária × prazo do fornecedor + estoque mínimo (`06_compras.md`) |
| localizacao | texto | opcional; onde o produto fica no depósito desta empresa (ex.: "Corredor B, prateleira 3"). Texto livre: não haverá endereçamento estruturado (decisão 2026-11-15) |
| comissao_percentual | Decimal(5,2) | opcional; comissão deste produto **nesta empresa**; se vazio, vale a cascata geral |
| desconto_maximo_vendedor, desconto_maximo_gerente | Decimal(5,2) | opcionais; de 0 a 100; limites deste produto **nesta empresa**; se vazios, vale a cascata (dec. 477) |
| grupo_tributario | FK GrupoTributario | opcional; **exceção desta empresa** para o produto (dec. 529): passa à frente da exceção do produto e do grupo pelo NCM; para empresas com regimes tributários diferentes; exige `fiscal.gerir_grupos` e motivo |

Regras de disponibilidade do produto na empresa:
- **Sem registro `ProdutoEmpresa` ou com `ativo = não`: o produto não está disponível naquela empresa.** Não entra em novos
  orçamentos, pedidos de venda nem pedidos de compra dela. Saldos de estoque e histórico continuam visíveis.
- **Sem valor de venda (vazio ou zero): venda bloqueada naquela empresa** (regra confirmada pelo dono em 2026-11-15).
  O produto não pode ser incluído em orçamento ou pedido de venda; a mensagem indica que falta o valor de venda.
  Compras e movimentações de estoque continuam permitidas.
- O cadastro unificado tem o seu próprio `ativo`: produto inativo no cadastro fica indisponível em **todas** as empresas.
- A regra tributária por empresa é regra fiscal: precisa ser validada com o contador antes de ir para produção.

Como a aba funciona:
- No cadastro do produto, a aba "Por empresa" tem um **seletor de empresa**; ao escolher, aparecem e são editados os dados
  do produto naquela empresa. Abre já na empresa ativa.
- O seletor lista **só as empresas liberadas para o usuário**; ele não vê nem altera dados do produto em empresas sem acesso.
- Uma visão em tabela mostra, lado a lado, situação (ativo/inativo), valor de venda e custo em cada empresa liberada.
- O registro de uma empresa é criado na primeira vez que se salva algum dado para ela (é assim que o produto passa a
  estar disponível naquela empresa).
- Alterações ficam no histórico, com usuário, data e empresa.
- Esta aba é uma exceção controlada ao filtro por empresa ativa (ela alcança outras empresas): usa service e selector
  próprios, que conferem o acesso do usuário à empresa escolhida.

### ProdutoEmbalagem (`CompartilhadoModel`) — aba "Embalagens"
Formatos em que o produto é comprado, vendido e contado. A unidade mínima do produto é sempre a embalagem de fator 1.
| Campo | Tipo | Regra |
| --- | --- | --- |
| produto | FK Produto | obrigatório |
| unidade | FK UnidadeMedida | obrigatório (ex.: CX, FD); única por produto |
| descricao | texto | opcional (ex.: "Caixa com 12") |
| fator | Decimal(15,4) | **quantas unidades mínimas a embalagem contém**; > 0 (ex.: 12) |
| codigo_barras | texto (GTIN) | opcional; único no sistema (não repete o do produto nem o de outra embalagem) |
| peso_bruto | Decimal(15,4) kg | opcional |
| comprimento, largura, altura | Decimal(15,4) cm | opcionais (decisão 138); os três juntos ou nenhum |
| volume_m3 | Decimal(15,6) | calculado pelas dimensões (C × L × A ÷ 1.000.000); pode ser informado direto quando não há dimensões |
| usa_na_compra, usa_na_venda | booleanos | onde a embalagem pode ser usada |
| padrao_contagem | booleano | **embalagem padrão para contagem**; no máximo uma por produto |
| ativo | booleano | |

### ProdutoEmbalagemPreco (`EmpresaModel`) — valores por embalagem
produto_embalagem, empresa, preco_venda (Decimal 15,2). Único por (embalagem, empresa). Editado na aba "Por empresa",
numa lista com todas as embalagens de venda do produto.
- Se a embalagem tiver valor próprio na empresa, ele é usado (permite preço de caixa menor que 12 × unidade).
- Se estiver vazio, o preço da embalagem = valor de venda da unidade × fator.

### FaixaQuantidade (`CompartilhadoModel`) — desconto por quantidade, na aba "Embalagens"
produto_embalagem, quantidade_minima (em embalagens), desconto_percentual (0 a 100), ativo.
Várias faixas por embalagem (ex.: a partir de 10 CX, 3%; a partir de 50 CX, 5%); vale a maior faixa atingida.
As quantidades mínimas não se repetem na mesma embalagem. Regras de aplicação em `04_vendas.md`.

Regras das embalagens:
- **Estoque sempre em unidade mínima.** Compra em caixa entra no estoque em unidades (quantidade × fator);
  o custo unitário = custo da embalagem ÷ fator.
- **Venda em qualquer embalagem marcada para venda** (unidade, caixa, fardo). O pedido guarda a embalagem e a quantidade
  digitadas e converte para unidades ao reservar e baixar o estoque.
- **Contagem (inventário):** o contador digita **X embalagens padrão + Y unidades**; o total = X × fator + Y.
  Os saldos também são exibidos nesse formato (ex.: "10 CX + 3 UN").
- O fator de uma embalagem **não pode ser alterado** depois de usada em algum movimento; cria-se outra embalagem e inativa-se a antiga.
- Leitura de código de barras identifica o produto e a embalagem ao mesmo tempo.
- **Produto nos lançamentos** (dec. 306): em todo lançamento (orçamento, pedido, entrada, inventário, ajuste, transferência e
  importações por planilha), o campo do produto aceita o **código do produto**, o **código de barras** (do produto ou de uma
  embalagem, que já escolhe a embalagem) ou o **SKU**. Se o texto bater com mais de um produto (ex.: código 123 de um e SKU 123
  de outro), a tela mostra os encontrados para escolher; se não bater com nenhum, abre a busca (F2) por descrição com o texto.
  Um service único (`cadastros/services.py`) faz essa busca para todos os módulos.
- **Etiquetas** (decisão 77): impressão de etiqueta de produto e de embalagem (descrição, código, código de barras, e opcionalmente
  preço, lote e validade), em modelos configuráveis de tamanho; etiqueta de volume na conferência (`08_logistica.md`).

### KitItem (para tipo Kit)
kit (FK Produto), produto (FK Produto), quantidade (Decimal 15,4). Um kit não pode conter a si mesmo nem outro kit.

### ProdutoFornecedor (opcional, vários por produto)
produto, fornecedor (FK Pessoa com papel Fornecedor), codigo_no_fornecedor, embalagem_compra (FK ProdutoEmbalagem), prazo_entrega_dias.
Usado na entrada de notas de compra para reconhecer o item pelo código do fornecedor.

### Anexos do produto
Mesmo comportamento dos anexos da Pessoa (fichas técnicas, fotos, certificados, validade e aviso).
Na tarefa 1.21, decidir entre generalizar o model `Anexo` (vínculo genérico com qualquer cadastro) ou criar `AnexoProduto`;
a tela e as validações devem ser o mesmo componente.

### Histórico de preço de venda (decisão 174)
`HistoricoPreco` (`EmpresaModel`): produto, embalagem (vazio = unidade), tabela (vazio = preço base), preço anterior, preço novo,
margem anterior e nova (pelo custo médio do momento), usuário, data e hora, origem (manual, reajuste em massa, formação de preço,
"Preços a revisar"), motivo.
- Alterar preço exige `cadastros.alterar_preco`; toda alteração grava o histórico. **Motivo obrigatório** quando a nova margem fica abaixo da margem mínima da cascata.
- Consulta na aba "Por empresa" do produto; margem só para quem tem `ve_margem`.

## 2. Telas
- Listagem com filtros: tipo, grupo pai, grupo filho, marca, NCM, situação, pronto para nota; busca por código, SKU, descrição e código de barras (do produto ou de embalagem).
- Cadastro em abas: Dados · Fiscal · **Embalagens** · **Por empresa** · Fornecedores · Kit (só para tipo Kit) · Arquivos · Histórico.
- Telas das tabelas auxiliares (Unidade, Marca) e de Grupos de produtos (árvore pai → filho, com margem mínima e comissão).
- Formação de preço e reajuste em massa: ver `04_vendas.md`.
- **Ações em lote** (dec. 395): inativar e trocar grupo filho, marca ou NCM de vários produtos, alterar o **estoque mínimo e máximo**
  na empresa ativa e, a partir da etapa 5, a **exceção tributária** em lote, com as regras da exceção do produto (`fiscal.gerir_grupos`,
  motivo e `LogAcaoSensivel`, dec. 543), porque o grupo vem do NCM e do CEST; com prévia antes de aplicar e registro em `LogAcaoSensivel`.
- **Produtos parecidos** (levantamento 17): relatório de possíveis duplicados — descrição parecida (`pg_trgm`, semelhança mínima
  `similaridade_produtos_parecidos`) com a mesma marca ou o mesmo NCM —; o usuário decide se inativa o repetido. Nada é unido sozinho.
- **Qualidade dos cadastros** (levantamento 19): uma tela no menu Cadastros reúne as listas de limpeza em abas, com o contador no
  título de cada uma: **Pendências fiscais** (produtos e clientes, dec. 499), **Produtos parecidos**, **Clientes com sócios em comum**
  (dec. 507, `01_cadastro_pessoas.md`) e **Clientes com CNPJ não ativo** na Receita (dec. 485). Cada aba segue a permissão de ver o
  cadastro dela e abre o cadastro para corrigir.
- **Replicar para outras empresas** (PR13; tarefa 10.0, antes da segunda empresa, dec. 554): na aba "Por empresa", copia preço, custo de referência, estoque mínimo e máximo e comissão
  da empresa ativa para as empresas escolhidas (entre as liberadas ao usuário), com prévia; grava o histórico de preço.
- Campo de busca com autocompletar reutilizável para escolher produto em pedidos e notas.

## 3. Testes obrigatórios
- Produto sem NCM é rejeitado.
- NCM fora da tabela NCM vigente é rejeitado na tela; na importação da implantação, o produto entra e aparece em Pendências fiscais;
  produto cujo NCM saiu da tabela numa importação deixa de estar pronto para nota.
- Ação em lote só grava depois da prévia confirmada e registra cada produto alterado em `LogAcaoSensivel`; estoque máximo menor que o
  mínimo é rejeitado.
- Código de barras com dígito inválido é rejeitado; duplicado é rejeitado. SKU duplicado é rejeitado.
- Código digitado (ex.: 50010) é gravado; código já usado é rejeitado. Sem código digitado, vem o próximo da sequência, pulando
  os usados (sequência em 100200 e código 100201 já digitado: o próximo automático é 100202); digitar 900000 não muda a
  sequência. O primeiro produto automático recebe 100001 (parâmetro `codigo_produto_inicial`).
- No lançamento, o código, o código de barras (do produto ou da embalagem) e o SKU encontram o produto; texto que bate com dois
  produtos mostra os dois para escolher; código de barras de embalagem já escolhe a embalagem.
- Kit não aceita a si mesmo nem outro kit como item.
- Produto cadastrado a partir de uma empresa aparece para todas as outras, com o mesmo código.
- Valor de venda gravado para a empresa A não altera o da empresa B.
- Só existe um registro `ProdutoEmpresa` por (produto, empresa).
- Usuário não vê nem altera, na aba "Por empresa", dados de empresa não liberada para ele (nem forçando o endereço da tela).
- Valor de venda, custo e estoque mínimo negativos são rejeitados; desconto máximo fora de 0 a 100 é rejeitado.
- Desconto máximo: o do produto prevalece sobre o do grupo filho e o do grupo pai, e o valor da empresa sobre o geral em cada nível;
  vazio em toda a cascata não permite desconto manual sem liberação.
- Produto inativo numa empresa (ou sem registro nela) não entra em novos pedidos de venda e de compra dessa empresa, mas continua disponível nas outras.
- Produto inativo no cadastro unificado fica indisponível em todas as empresas.
- Produto sem valor de venda numa empresa não pode ser incluído em orçamento ou pedido de venda dessa empresa.
- Grupo tributário do produto: exceção na empresa → exceção do produto → NCM + CEST → NCM sem CEST (dec. 529); sem nenhum, o produto
  fica pendente.
- Unidade que não aceita fração rejeita quantidades fracionadas (validação reutilizada em vendas/estoque).
- Comissão: percentual da empresa prevalece sobre o geral em cada nível (produto, grupo filho, grupo pai); margem mínima não varia por empresa.
- Cascata: valor no produto prevalece; vazio no produto usa o grupo filho; vazio nos dois usa o grupo pai; vazio em todos = sem margem mínima e comissão zero.
- Grupo filho não pode ter outro filho (só dois níveis); produto só pode ser ligado a grupo filho.
- Compra de 2 caixas de fator 12 entra como 24 unidades, com custo unitário = custo da caixa ÷ 12.
- Preço da embalagem: usa o valor próprio da empresa; sem valor próprio, usa unidade × fator.
- Contagem de 3 caixas (fator 12) + 5 unidades resulta em 41 unidades.
- Faixa de quantidade: vale a maior faixa atingida; quantidade mínima repetida na mesma embalagem é rejeitada.
- Só uma embalagem padrão de contagem por produto; fator ≤ 0 é rejeitado; fator de embalagem já movimentada não pode ser alterado.
- Código de barras de embalagem não pode repetir o de outro produto ou embalagem.
- `controla_validade` sem `controla_lote` é rejeitado; produto sem controle de lote movimenta normalmente sem informar lote.
- Lucro desejado: custo 10,00 e 30% sugere 13,00; cascata produto → grupo filho → grupo pai; mudança de custo inclui o produto em "Preços a revisar" sem alterar o preço.
- Alterar preço grava o histórico; preço com margem abaixo da mínima exige motivo.
- Produtos parecidos: descrições com semelhança acima do parâmetro e a mesma marca aparecem juntas; nada muda sem o usuário.
- Pendências fiscais: grupo tributário sem regra para a venda deixa o produto pendente (etapa 5); os contadores do topo somam o
  mesmo que a lista filtrada.

## 4. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
Fora do escopo deste módulo: unidade tributável separada (dec. 177), kit físico — fica só o kit virtual (dec. 178) — e grade de
cor e tamanho (dec. 316).
