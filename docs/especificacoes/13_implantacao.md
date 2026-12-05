# Especificação — Implantação (importação e virada)

**App:** core e cada módulo (importação) · **Etapas:** 1 (tarefas 1.41 e 1.42); 10 (demais empresas)

Vale para a piloto **Mandey (empresa 1)**, na tarefa 1.41 e na virada (tarefa 1.42), e depois para as demais empresas (etapa 10).
Decisões: 259 (o que migrar), 260 (virada em qualquer dia), 292 a 296, e os itens "salvo objeção" do levantamento 09.

## 1. Princípios
- **Planilhas Excel** (dec. 292): o App oferece um **modelo de planilha** para cada tipo de dado; o dono converte a exportação do
  sistema atual para o modelo (mantido em 2026-11-29, sem leitura direta da exportação do B2Click, dec. 562). A leitura usa `openpyxl` (já aprovado).
- **Comando de importação** (`manage.py importar_implantacao`), rodado pelo `admin` na homologação (ensaio) e na produção (virada).
  Não há tela: a importação é um evento único, feito por quem administra o servidor.
- **Modo conferência** (padrão): lê tudo, não grava nada e gera uma planilha de retorno com cada linha aceita ou recusada e o motivo.
  **Modo gravação:** só roda se a conferência do mesmo arquivo não tiver erros; grava numa transação por arquivo.
- **Idempotente:** rodar de novo não duplica (chaves: CPF/CNPJ da pessoa, código do produto, pessoa + documento +
  vencimento do título).
- **Códigos no padrão** (dec. 308): pessoas e produtos já vêm com o código no padrão de 6 dígitos e entram com ele; o código do
  sistema antigo não é guardado. Código repetido é recusado; fora do padrão gera aviso na conferência. Depois da importação, o
  próximo código automático é o **maior código importado + 1**, e a conferência mostra esse número para o dono conferir.
- Cada execução fica registrada (quem, quando, arquivo, modo, totais lidos, gravados e recusados).
- **Dado real não entra no desenvolvimento:** o comando é feito e testado com arquivos fictícios no mesmo formato.

## 2. O que é importado (dec. 259)
| Ordem | Planilha | Conteúdo | Regras |
| --- | --- | --- | --- |
| 1 | Pessoas | dados, papéis, segmento, endereço principal, contatos, dados fiscais, **código** (no padrão de 6 dígitos), **limite de crédito, situação financeira e carteira (representante) do sistema atual**, **data da última venda** | Chave: CPF/CNPJ validado. Entra com o **código da planilha** (dec. 308). O limite zero de cliente novo (dec. 256) **não vale** para cliente importado. A data da última venda é a base da carteira e do status comercial |
| 2 | Produtos | dados, grupo, marca, unidade mínima, NCM e dados fiscais, código de barras, SKU, **código** (no padrão de 6 dígitos); embalagens (fator, código de barras, uso na compra e na venda); por empresa: preço por embalagem, estoque mínimo e máximo, localização; **custo por unidade mínima** do sistema atual na data da virada | Entra com o **código da planilha** (dec. 308). O custo vira o custo médio inicial do produto na empresa (`CustoProduto`), antes do inventário |
| 3 | Títulos em aberto | a receber e a pagar: pessoa (CPF/CNPJ), documento, parcela, emissão, vencimento, valor em aberto, forma de pagamento, categoria do plano de contas, vendedor (a receber) | Origem **Implantação**, nas contas de saldo de implantação (901 a receber, 902 a pagar, parâmetros); não geram comissão; entram no crédito disponível e no bloqueio por atraso como os demais |

Não são importados:
- **Quantidade em estoque** (dec. 293): o saldo inicial vem de um **inventário geral contado no App na véspera da virada**
  (tarefa 1.30), lançado pelo custo importado; lote e validade dos produtos que controlam são informados na contagem.
- **Pedidos** (dec. 294): os pedidos em aberto no sistema atual são concluídos lá ou lançados no App como pedido novo.
- Tabelas auxiliares (segmentos, rotas, condições e formas de pagamento, marcas, grupos, unidades), contas correntes e caixas:
  cadastradas à mão antes da importação. O **saldo inicial** de cada conta e caixa é o do fim da véspera.

- **Vendas não são importadas** (dec. 481): o Painel 360, a curva ABC, o ciclo de compra e os painéis começam com as vendas feitas
  no App; dos clientes vem só a data da última venda, como já previsto.

## 3. Conferência pelo dono (na homologação)
- Ensaio completo na homologação com a exportação real, pelo `admin`.
- Amostra: 20 clientes, 20 produtos e 20 títulos comparados com o sistema atual.
- **Pendências fiscais** (dec. 499, tela Qualidade dos cadastros): o relatório dos cadastros importados mostra o que corrigir antes da etapa 5; na importação,
  produto com NCM fora da tabela entra e fica na lista.
- **Produtos parecidos** (`02_produtos.md`): possíveis duplicados do cadastro importado, para limpar antes da virada.
- Totais: quantidade de clientes e produtos ativos; total a receber e a pagar por mês de vencimento; valor do estoque depois do
  inventário de teste.

## 4. Virada direta (dec. 295)
Sem período em paralelo com o sistema atual. Checklist:
- **Até D−7:** ensaio na homologação aprovado; treinamento dos usuários com o usuário de teste `mandey`; usuários e perfis prontos;
  **segundo link de internet** no balcão e no depósito testado (`requisitos_nao_funcionais.md`).
- **D−2:** uso de memória e disco do servidor conferido, com folga para a produção (arquitetura 6.1, dec. 523); importação de pessoas e produtos (com custo) na produção; módulos da etapa 1 ligados.
- **D−1, no fim do expediente:** último faturamento no sistema atual; inventário geral contado no App; importação dos títulos em
  aberto atualizados; saldos iniciais das contas e caixas; lançamentos contábeis de abertura contra a conta de saldo de implantação
  (`16_contabilidade.md`) e **balanço de abertura do contador** (imobilizado, empréstimos, obrigações, capital e lucros), que zera
  essa conta; balancete inicial conferido.
- **D:** a Mandey opera no App. O sistema atual fica só para consulta e, até a etapa 5, para emitir as notas fiscais.
- **D+1 a D+5:** acompanhamento diário das pendências, dos erros e das dúvidas dos usuários.

**Plano de volta:** se um problema grave impedir faturar ou receber no primeiro dia e não for corrigido no mesmo dia, o dono pode
voltar ao sistema atual, refazer lá o que foi lançado no App e remarcar a virada.

## 5. Quem lança os pedidos (dec. 296)
Depois da virada, os pedidos dos representantes são **lançados pelo vendedor interno**, em nome do representante (o vendedor do
pedido é o representante; carteira e comissão são dele), com a permissão `vendas.lancar_para_outro_vendedor` (`04_vendas.md`).

## 6. Demais empresas (etapa 10)
Mesmo processo, uma empresa por vez. Como pessoas e produtos são compartilhados, a importação confere **duplicados** (mesmo
CPF/CNPJ, mesmo código de barras): quando já existem, mantêm o código do App e só ganham os dados da nova
empresa; os novos entram com o código da planilha, no padrão. **Conflitos** de carteira e de limite vão para a planilha de retorno e são resolvidos pelo dono antes de gravar.
- **Produtos parecidos** (levantamento 17): além do mesmo código de barras, a conferência lista os produtos da planilha com descrição
  parecida a um produto já cadastrado (mesma marca ou NCM), para o dono dizer se é o mesmo produto ou um novo.
- **Roteiro da empresa na tela** (levantamento 17): o que falta configurar na empresa antes de ligar os módulos — configuração
  fiscal, contas e caixas, formas de pagamento da empresa, parâmetros, usuários e módulos —, com o que já está pronto marcado.

## 7. Testes obrigatórios
- Importar a mesma planilha duas vezes não duplica pessoa, produto nem título.
- Modo conferência não grava nada; modo gravação recusa arquivo cuja conferência teve erro.
- Cliente importado mantém limite, situação e carteira; cliente cadastrado depois no App nasce com limite zero.
- Título importado tem origem Implantação, entra no crédito disponível e não gera comissão.
- Inventário de abertura entra pelo custo importado, e o custo médio do produto fica igual a ele.
- Balancete de abertura bate com o estoque do inventário, os saldos das contas e os títulos importados; depois do balanço de
  abertura, o Saldo de implantação fica zerado.
- Pessoa e produto importados entram com o código da planilha; código repetido é recusado; depois da importação, o próximo
  código automático é o maior importado + 1.
- Etapa 10: pessoa com CPF/CNPJ já cadastrado não é duplicada; conflito de carteira aparece na planilha de retorno e não é gravado.

## 8. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
