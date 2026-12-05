# Especificação — Configurações, segurança e avisos (app `core`)

**App Django:** `core` · **Etapas:** 0 e 1; 2 (assinatura digital de PDF)

Complementa `docs/arquitetura.md` (usuários, perfis, empresas, isolamento). Aqui ficam: matriz e filiais, parâmetros,
alçadas, auditoria de ações sensíveis, central de notificações, liberações e documentos das empresas.

## 1. Empresas, matriz e filiais
- `Empresa.matriz` (FK para Empresa, opcional): preenchido nas **filiais**. Cada filial é uma empresa completa no sistema
  (CNPJ, inscrições, estoque, financeiro e notas próprios), ligada à sua matriz.
- Validação: matriz e filial têm a mesma raiz de CNPJ (8 primeiros dígitos); filial não pode ter filial. Entre as 6 empresas há
  matriz e filial (dec. 335).
- `Empresa.pessoa`: a pessoa com o CNPJ da empresa (cadastro de pessoas), usada nas vendas, compras e contas entre empresas
  (`16_contabilidade.md`) e como transportadora da frota própria (`01_cadastro_pessoas.md`).
- Relatórios e painéis permitem agrupar matriz + filiais. O acesso do usuário continua empresa a empresa.
- Transferência entre matriz e filial: `05_estoque.md` e `07_fiscal.md`.

### Dados complementares da empresa (decisão 161)
- **Contador** (dec. 365): é uma pessoa com o papel **Contador** (CRC, UF e validade do CRC, `01_cadastro_pessoas.md`), ligada a cada
  empresa (`Empresa.contador`); hoje é o mesmo nas 6, mas pode mudar em uma só. O e-mail dele aparece como sugestão no pacote do contador
  (`07_fiscal.md`), que continua sendo baixado e enviado manualmente.
- **Aba Responsável legal:** nome, CPF (validado), telefone, e-mail e endereço.
- O contador **não tem login** no App (decisão 162).
- **Outros dados** (levantamento 15): **cor** da empresa (faixa do topo, dec. 442), logomarca para relatórios e documentos, logo do
  boleto, latitude e longitude (etapa 4).

### E-mail por empresa e por função (decisão 160)
`ConfiguracaoEmail` (`EmpresaModel`): função (Notas fiscais, Cobrança, Pedidos e orçamentos, Compras, Sistema), nome e endereço do
remetente, servidor, porta, segurança (SSL/TLS), usuário e senha (**guardada criptografada**, nunca exibida), ativo, botão "Enviar teste".
- Cada envio usa a configuração da **empresa ativa** e da **função**; sem configuração própria, usa a da função Sistema (`.env`).
- O App envia pelo **SMTP da Hostinger** (dec. 363), com SPF, DKIM e DMARC no domínio.
- **Modelos de e-mail editáveis** por função (faturamento, vencimento de título, pedido de compra), com variáveis (cliente, documento,
  valor, vencimento). As respostas vão para a caixa real (Reply-To), e cada envio fica no histórico do documento e na linha do tempo do
  cliente (dec. 380). A leitura da caixa nfe@ não é necessária: as notas de compra vêm da SEFAZ (dec. 415).
- Models: `ModeloEmail` (função, empresa — vazia = todas —, assunto, corpo com variáveis, ativo) e `EnvioEmail` (empresa, função,
  destinatários, assunto, registro de origem, situação Enviado ou Falhou, erro, enviado em).
- Só administrador vê e altera; alteração grava `LogAcaoSensivel`.

### Feriados (decisão 153)
`Feriado` (`CompartilhadoModel`): data, nome, tipo (Nacional, Estadual, Municipal), UF e município (IBGE) conforme o tipo, repete todo ano (bool), ativo.
- **Nacionais importados** todo ano pela BrasilAPI (já usada para CEP e CNPJ); estaduais da Bahia e municipais cadastrados pelo usuário.
- **Dia útil** = segunda a sexta, sem feriado nacional, estadual da UF ou municipal da cidade da empresa. Função única em `core/services.py`.
- Usos: vencimento que cai em fim de semana ou feriado vai para o **próximo dia útil** (`ajuste_vencimento_dia_nao_util`);
  data de entrega prevista e dias de entrega da rota pulam feriados; a lista do dia do televendas não é gerada em feriado;
  prazos contados em dias úteis (orçamento parado, avisos) usam a mesma função.

### Trava de movimentação por empresa (decisão 154)
`TravaMovimentacao` (`EmpresaModel`): **data limite**, motivo, quem travou e quando; histórico de todas as travas.
- Nenhum lançamento, alteração, cancelamento ou estorno com data **igual ou anterior** à data limite é aceito naquela empresa:
  vendas, compras, estoque, financeiro (emissão, competência, baixa, conciliação) e fiscal. A conferência é feita num único
  service, chamado por todos os módulos.
- Só quem tem `core.gerir_trava_movimentacao` inclui ou recua a trava; recuar exige motivo e grava `LogAcaoSensivel`.
- É complementar ao fechamento mensal do DRE (`10_controladoria.md`), que trava por competência.

### Módulos ligados por empresa (dec. 249)
Tela do administrador: para cada empresa, caixas de marcar com os módulos (cadastros, estoque, vendas, financeiro, logística,
compras, fiscal, licitações, controladoria). Desligado: some do menu, telas e API recusam acesso, rotinas não rodam para a empresa.
Cadastros compartilhados continuam visíveis. Ligar ou desligar exige `core.gerir_modulos` e grava `LogAcaoSensivel`.

## 2. Parâmetros do sistema — `ParametroGeral` e `ParametroEmpresa`
Catálogo completo, com escopo, valor padrão e onde é usado: **`docs/parametros.md`**.
Tela única, em árvore por módulo e assunto, com busca. Cada parâmetro tem valor padrão, descrição e histórico de alterações.
**Valor geral com sobrescrita por empresa** (dec. 354): o parâmetro de empresa tem um valor geral, e cada empresa pode ter o seu; sem
valor na empresa, vale o geral. A tela mostra quantos foram alterados e não salvos. **Exportar e importar** (arquivo JSON) replica a
configuração em outra instalação, com prévia das diferenças antes de aplicar.
| Assunto | Parâmetros |
| --- | --- |
| Vendas | **pedido mínimo geral**; dias e desconto padrão para lote perto do vencimento; validade padrão do orçamento (dias); limite de bonificação sem aprovação; dias sem comprar para a agenda do televendas; exige conferência antes de faturar; **dias sem venda para a carteira vencer** e o cliente ir para a base do televendas; dias de antecedência do aviso de carteira a vencer |
| Estoque | permite estoque negativo; tolerância de divergência no inventário (%); dias de antecedência do aviso de validade; validade mínima aceita no recebimento (dias) |
| Compras | valor limite para aprovação do pedido; tolerância de preço e de quantidade no recebimento; período de análise e dias de cobertura da sugestão de compra |
| Fiscal | limite de valor da NFC-e sem identificação do consumidor; largura do cupom (80 mm) |
| Financeiro | conta, categoria e **centro de custo** padrão (dec. 402); juros e multa só lançados à mão na baixa, sem cobrança no boleto (dec. 406, 482); dias para o MDF-e aberto virar pendência; horizonte de geração das despesas recorrentes (meses); ajuste de vencimento em fim de semana |
| Comissões | **comissão gerada por recebimento ou por venda**; dias de atraso do cliente para estornar a comissão (no modo por venda); fechamento semanal, toda segunda-feira (semana de segunda a domingo), com pagamento na sexta-feira seguinte |
| Licitações | **margem padrão para participar: 15%** sobre a cotação (`margem_padrao_licitacao`); **validade das cotações em dias** (`validade_cotacao_dias`, padrão 15); **alíquota de ICMS da Bahia (20,5)** e **fator de desconto para pagamento do ICMS (0,8)** do cálculo de custo do Mapa de Cotação (parâmetros gerais); horas após o término para a PCE entrar na lista "aguardando resultado" (1); dias de espera pelo resultado antes de encerrar como "sem ganho" (**1, D+1**) |
| Controladoria | cortes da curva ABC; período padrão de análise |

- Alterar parâmetro exige `core.alterar_parametros` e entra na auditoria de ações sensíveis.
- Botão "copiar parâmetros de outra empresa" ao criar uma empresa nova.
- O código nunca usa número fixo para essas regras: sempre lê o parâmetro (função única em `core/services.py`).

### Parâmetros gerais (valem para todas as empresas)
Alguns parâmetros não são de uma empresa, mas do sistema inteiro, porque tratam de cadastros compartilhados
(`ParametroGeral`): dias sem venda para a carteira vencer, antecedência do aviso de carteira, **divisão padrão da comissão
televendas × dono da carteira**, meses para reanálise de crédito (consulta Serasa), cortes da curva ABC de clientes.
Também são gerais: **margem mínima do pedido** (decisão 192); **percentual de alerta do grupo econômico** (padrão **80%**, decisão 168);
**dias para o orçamento parado virar aviso** (padrão **7**, decisão 194); horário do aviso de metas diárias (decisão 196).
Também são gerais: **dias sem compra para o status comercial Inativo** (`dias_sem_compra_para_inativo`, padrão **60**), quantidade de
compras do ciclo médio (padrão **6**) e tolerância do aviso de recompra (padrão **20%** do ciclo) — decisões 148 e 149.
Na tabela acima, o prazo da carteira é geral, pois a carteira é a mesma em todas as empresas.

### Parametrização no nível do usuário
No cadastro do usuário, além de empresas, empresa padrão e perfis, ficam as opções individuais:
**vê custo**, **vê margem**, **vê resultado (DRE e painéis de resultado)**. Padrão: desmarcadas.
O **menu recolhido** (`menu_recolhido`, dec. 522) também fica no usuário, mas é escolha dele, pelo botão do próprio menu, e não entra
na auditoria.
Elas valem em todas as empresas liberadas e não dependem do perfil. Alterá-las entra na auditoria de ações sensíveis.

**Tela do perfil** (levantamento 18): as permissões aparecem numa grade módulo × ação (ver, incluir, alterar, inativar e as especiais
do módulo, de `docs/permissoes.md`), com marcar a seção ou tudo; ao lado, os usuários do perfil.

## 3. Alçadas por perfil
Campos no `Perfil`: **`nivel_desconto`** (Nenhum, Vendedor ou Gerente: o limite de desconto de cada item vem da cascata do produto,
dec. 389, `04_vendas.md`), `valor_maximo_aprovacao_compra`, `valor_maximo_liberacao_credito`. O nível e as alçadas do usuário são os
**maiores** entre os seus perfis (vazio = sem alçada).
Regras de uso em `04_vendas.md` e `06_compras.md`.

## 4. Auditoria de ações sensíveis — `LogAcaoSensivel` (`EmpresaModel`)
Além do histórico de alterações de cada registro, um relatório próprio do que precisa de governança:
| Campo | Conteúdo |
| --- | --- |
| data_hora, usuario, empresa, endereço IP | quem, quando, de onde |
| acao | tipo da ação (lista abaixo) |
| objeto | registro afetado (pedido, cliente, título…), com link |
| valor_anterior, valor_novo, motivo | o que mudou e por quê |
| aprovador | quem liberou, quando houve aprovação |

Ações registradas: desconto acima do limite; **liberação por outro usuário** (quem pediu, quem liberou e o canal); liberação de crédito, de margem e de bonificação; alteração de limite de crédito e de
status do cliente; exclusão de item e cancelamento de pedido aprovado ou faturado; alteração de preço e reajuste em massa; ajuste manual de
estoque; estorno de baixa; cancelamento de título; ajuste manual em conta e em comissão; fechamento de caixa com diferença; troca de lote
sugerido; alteração de parâmetros, de perfis e de acessos de usuários; inclusão e alteração de conta bancária e chave Pix de fornecedor; exportações de dados em massa; logins com falha repetida.
- **Somente leitura:** ninguém altera ou apaga o log pelas telas. Consulta com filtros (período, usuário, ação, empresa) e exportação.
- Acesso por permissão própria (`core.ver_auditoria`).

## 5. Central de notificações, pendências e liberações
Ícone de sino no topo, com contador, e página própria. Cada usuário vê só o que as suas permissões e empresas alcançam.
| Aviso | Para quem |
| --- | --- |
| Pedidos aguardando liberação (crédito, desconto, margem, bonificação), devoluções a aprovar | quem tem a permissão de liberar |
| Pedidos de compra a aprovar; recebimentos com divergência | compras |
| Documentos e certidões a vencer ou vencidos (de pessoas e das empresas) | cadastros / licitações |
| Prazos de proposta e sessões de licitação; contratos a vencer e saldo baixo de contrato ou empenho | licitações |
| Clientes prestes a sair da carteira; consulta Serasa a refazer | vendedor / financeiro |
| Certificado digital A1 a vencer | administrador |
| Lotes a vencer e vencidos; produtos abaixo do estoque mínimo; lista semanal do inventário rotativo (dec. 503) | estoque / compras |
| Títulos a pagar vencendo hoje; promessas de pagamento do dia; cheques a depositar | financeiro / cobrança |
| MDF-e em aberto; romaneios sem acerto | logística |
| Pedidos na fila Notas a emitir além do prazo (dec. 514) | quem emite notas |
| Aniversários e datas especiais de clientes; retornos agendados | vendedor responsável / televendas |
| Falha no backup ou no envio ao Google Drive | administrador |

- `Aviso`: tipo, texto, link para a tela onde se resolve, destinatários (por permissão), criado em, resolvido em.
- `PreferenciaNotificacao`: usuário, evento, canal (Sino, E-mail, Telegram), modo (Na hora, Resumo diário). Sem registro, vale o
  padrão do evento.
- `VinculoTelegram`: usuário, chat_id, vinculado em, ativo. Criado pelo código que o usuário gera em "Meu perfil" e manda ao robô;
  desativado ao inativar o usuário.
- `Liberacao` (`EmpresaModel`): solicitante, permissão ou regra pedida, registro (objeto), motivo, aprovador, canal (Sino, Telegram,
  Código), código de uso único (guardado com hash), expira em, situação (`docs/estados.md`), respondida em, motivo da recusa.
- O aviso some sozinho quando a pendência é resolvida (não depende de "marcar como lido").
- Gerados por rotinas diárias e por eventos do sistema.
- **Canais** (dec. 355): o sino sempre; **e-mail** e **Telegram** (robô do sistema, vinculado em "Meu perfil" por código gerado no App e
  desvinculado ao inativar o usuário). A mensagem do Telegram traz só o necessário (cliente, documento, valor) e o link para o App.
- **Eventos iniciais** (dec. 356): **pedidos de liberação** (para quem pode aprovar, com Aprovar e Recusar no Telegram) e **pedidos**
  (aprovado, bloqueado e faturado, para o vendedor do pedido). Os demais avisos da tabela ficam no sino e podem ganhar outros canais
  depois, sem mudar o código de quem publica o evento (arquitetura 2.8). Destinatários por usuário ou perfil e por empresa.
- **Sem excesso** (dec. 448): cada usuário escolhe, por evento e canal, **na hora** ou **resumo diário**; avisos repetidos são agrupados.
- As tarefas (etapa 2) avisam pela mesma central: nova, encaminhada, comentada, concluída e atrasada (`14_tarefas.md`).

### Liberação por outro usuário (dec. 353 e 427)
- Ação bloqueada por falta de permissão ou por regra (crédito, margem, desconto acima do limite, cliente bloqueado, pedido mínimo,
  bonificação) mostra o motivo e o botão **"Pedir liberação"** (dec. 441), com motivo.
- Libera quem tem a **permissão da ação** e está marcado no cadastro como **"aprova liberações de outro usuário"**
  (`Usuario.aprova_liberacoes`; alterar a marcação grava `LogAcaoSensivel`). Ninguém aprova o próprio pedido.
- Formas: pela **fila de liberações** do sino, pelo **Telegram** (Aprovar e Recusar) ou por **código de 6 dígitos de uso único** que o
  aprovador gera na fila dele e passa a quem pediu; o aprovador nunca digita a senha na tela de outra pessoa (dec. 158).
- A liberação vale só para aquela operação e **expira em 10 minutos** (`minutos_validade_liberacao`); grava `LogAcaoSensivel` com quem
  pediu, quem liberou, canal e motivo. Estados em `docs/estados.md`.
- **Nunca liberadas por outro usuário** (dec. 473): alterar conta bancária ou chave Pix da própria pessoa de quem pede; recuar a trava
  de movimentação; alterar perfis, permissões, empresas liberadas e as opções vê custo, vê margem e vê resultado; estornar ou cancelar
  título ou baixa já conciliados. Para elas, o botão "Pedir liberação" não aparece: só faz quem tem a permissão.
- O Telegram aprova qualquer valor, sem exigir abrir o App (dec. 479).

## 6. Documentos e certidões das empresas
Passaram para o módulo de licitações (`12_licitacoes.md`, seção 1), junto das empresas ativas para licitação.

### Relatórios agendados por e-mail (decisão 82)
`RelatorioAgendado`: relatório (qualquer um do sistema que aceite exportação), filtros salvos, empresa(s), formato (PDF ou Excel),
frequência (diária, semanal, mensal) e horário, destinatários (usuários do sistema), ativo.
- O relatório é gerado **com as permissões de quem agendou** e só pode ser enviado a usuários que também teriam acesso a ele
  (mesmas empresas e opções "vê custo", "vê margem", "vê resultado").
- Exemplos: vendas do dia para a diretoria; títulos a vencer na semana; estoque abaixo do mínimo; documentos a vencer.
- Histórico de envios e de falhas; falha repetida vira aviso na central de notificações.

### Login
Verificação em duas etapas **não será adotada** (decisão 83). Ficam o bloqueio por tentativas, a senha forte e o registro de acessos.
- **Histórico de senhas** (decisão 155): a nova senha não pode repetir **as 2 últimas**.
- **Log de acesso** (decisão 156): aba no cadastro do usuário com os acessos dos últimos 90 dias (data e hora, sucesso ou falha,
  motivo, IP, navegador). Só consulta, sem alerta por horário.
- **Mudança de perfil ou de permissão** (decisão 157): só registro na auditoria (`LogAcaoSensivel`), sem segunda aprovação.
- **Liberação de bloqueio** (decisão 158): pela fila de liberações, pelo Telegram ou por código de uso único (seção 5); nunca com a
  senha do supervisor na tela do vendedor.
- **Senha** (dec. 377): no mínimo 8 caracteres (`tamanho_minimo_senha`); o usuário cria a própria senha pelo link enviado ao e-mail no
  cadastro e na redefinição; o administrador nunca define nem vê a senha. E-mail do usuário obrigatório. A **sessão** expira após
  30 minutos sem uso (dec. 378).
- **Painel do administrador** (dec. 369): usuários ativos e inativos por perfil, acessos do dia, falhas de login, parâmetros alterados,
  certificados e documentos vencendo; relatório usuário × perfil × empresas; no perfil, a lista dos seus usuários, com remover (dec. 352).
- **Central de chamados internos** (decisão 159): atendida pelo módulo de tarefas (`14_tarefas.md`, etapa 2).

## 7. Gestão do certificado digital
Somente A1 (decisão 2026-11-15). Upload do arquivo e da senha por empresa, guardados criptografados; leitura automática da
validade e do CNPJ do certificado (deve ser o da empresa); aviso 30, 15 e 5 dias antes de vencer.

### Assinatura digital de documentos em PDF (dec. 524, etapa 2)
- **Onde:** ação **Assinar** nos PDFs anexados ao cadastro da pessoa (contratos, `01_cadastro_pessoas.md`), na proposta da dispensa
  (`12_licitacoes.md`) e no orçamento em PDF enviado como proposta (`04_vendas.md`). O service é único (arquitetura 2.9), para servir
  outras telas depois.
- **Padrão:** PAdES com certificado ICP-Brasil (assinatura qualificada, Lei 14.063/2020), pela biblioteca `pyHanko`. O PDF guarda as
  informações de validade do certificado (LTV), para a assinatura continuar verificável depois do vencimento. A data e a hora são as
  do servidor (sem carimbo do tempo de terceiros por ora).
- **Certificado da empresa (e-CNPJ):** o mesmo A1 da NF-e (seção 7); assina em nome da empresa, só com
  `core.assinar_com_certificado_empresa`, e grava `LogAcaoSensivel`.
- **Certificado da pessoa (e-CPF A1):** `CertificadoUsuario` (usuário, arquivo criptografado, titular e CPF lidos do certificado,
  validade, ativo). A senha é digitada a cada assinatura e nunca é guardada; só o próprio usuário usa o seu certificado; aviso de
  vencimento como o da empresa.
- **Token ou cartão (A3):** o servidor não usa; a pessoa assina num programa assinador do computador e anexa o PDF assinado, que o
  sistema confere.
- **Carimbo visível** (opcional) na última página ou na página escolhida: nome do signatário, documento com parte oculta
  (ex.: ***.456.789-**), data e hora e "Assinado digitalmente com certificado ICP-Brasil".
- **Original preservado:** assinar cria a **versão assinada** do arquivo, com o hash (SHA-256) do original e o do assinado; o original
  não muda. Uma segunda assinatura (ex.: empresa e representante legal) parte da versão assinada e mantém as anteriores.
- `AssinaturaDocumento`: arquivo de origem (anexo ou documento gerado), versão assinada, certificado usado (empresa ou usuário),
  signatário (nome e documento do certificado), tipo (e-CNPJ ou e-CPF), `assinado_por` (usuário), `assinado_em`, carimbo visível.
- **Conferir assinaturas:** em qualquer PDF anexado, mostra quem assinou, quando, o tipo do certificado e se cada assinatura é válida
  (documento íntegro, cadeia ICP-Brasil e certificado válido na data); o resultado fica registrado. Serve para contratos e atas
  recebidos já assinados.
- Certificado vencido ou revogado não assina; a mensagem explica o motivo.

## 8. Testes obrigatórios
- Filial com raiz de CNPJ diferente da matriz é rejeitada; filial de filial é rejeitada.
- Parâmetro alterado numa empresa não muda o de outra; alteração gera registro na auditoria.
- Nível de desconto e alçadas do usuário são os maiores entre os perfis.
- Opções "vê custo", "vê margem" e "vê resultado" nascem desmarcadas; marcar ou desmarcar gera registro na auditoria.
- Ação sensível gera log com usuário, valores e motivo; o log não pode ser alterado nem apagado pelas telas.
- Aviso aparece só para quem tem a permissão e acesso à empresa; some quando a pendência é resolvida.
- Certificado de CNPJ diferente da empresa é rejeitado.
- Relatório agendado não é enviado a quem não teria acesso a ele; usa as empresas e opções de quem agendou.
- Dia útil: sábado, domingo e feriado nacional, da Bahia ou da cidade da empresa não são dias úteis; vencimento em feriado vai para o próximo dia útil.
- Trava de movimentação: lançamento, baixa ou estorno com data na trava ou antes dela é rejeitado em todos os módulos; recuar a trava exige permissão e motivo.
- Nova senha igual a uma das 2 últimas é rejeitada.
- E-mail sai pela configuração da empresa ativa e da função; senha nunca aparece na tela nem em log.
- Liberação: quem pediu não aprova; aprovador sem a permissão ou sem a marcação é recusado; código usado duas vezes ou depois de
  10 minutos é recusado; a liberação vale só para a operação pedida; as ações da lista que nunca é liberada não podem ser pedidas.
- Parâmetro sem valor na empresa usa o geral; exportar e importar reproduz os valores, com prévia.
- Senha com menos de 8 caracteres é rejeitada; o administrador não define a senha de outro usuário.
- Notificação respeita a preferência do usuário (na hora ou resumo) e só chega a quem tem acesso à empresa; o Telegram é desvinculado
  ao inativar o usuário.
- PDF assinado com o certificado de teste da empresa é conferido como íntegro; alterar um byte do arquivo invalida a assinatura na
  conferência. Os testes usam certificados gerados para teste, nunca certificados reais.
- Assinar com o e-CNPJ sem `core.assinar_com_certificado_empresa` é recusado; com a permissão, grava `LogAcaoSensivel`.
- Senha errada do e-CPF não assina e não fica guardada; certificado vencido não assina.
- Duas assinaturas no mesmo PDF (empresa e pessoa) aparecem válidas na conferência, e o original mantém o mesmo hash.

## 9. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
