# Especificação — Marketplaces e site próprio, por hub de integração (etapa 7)

**App:** a definir na etapa 7 · **Etapas:** 7

Decisões: 325 (todas as empresas vendem em sites e marketplaces, com integração por API), 331 (vendas para outros estados; as
empresas são do Simples Nacional), 332 (integração por um **hub**), 333 (etapa posterior à nota fiscal: entra na etapa 7).
**Especificação preliminar:** é detalhada antes da etapa 7, com o hub já escolhido.

## 1. Princípios
- Um **hub de integração** (serviço pago) liga Mercado Livre, Shopee, Amazon e o site próprio ao App por uma API só. O App não
  integra direto com cada plataforma.
- O App continua sendo a fonte de produtos, preços, estoque, notas fiscais e financeiro; o hub leva e traz.
- Integração em módulo próprio (`apps/vendas/integracoes/`), credenciais criptografadas, testes com respostas simuladas e
  homologação com o ambiente de teste do hub (neutralizado pela rotina `atualizar_homologacao`).
- **Vendas para outros estados** (dec. 331): as regras fiscais da venda a consumidor final de outro estado pelo Simples Nacional são
  cadastradas e validadas com o contador antes da etapa 7; a API fiscal calcula. As vendas B2B continuam só na Bahia.

## 2. O que a integração cobre (a detalhar com o hub escolhido)
| Item | Como fica |
| --- | --- |
| Anúncios | Vínculo do produto e da embalagem com o anúncio de cada plataforma, por empresa |
| Estoque | O App envia o disponível, com margem de segurança por parâmetro; estoque guardado no armazém da plataforma (ex.: Full do Mercado Livre) fica num local de estoque **em terceiros** |
| Preço | Tabela de preço por plataforma, com as taxas da plataforma na formação de preço |
| Pedidos | O hub entrega o pedido pago; o App cria o pedido com a categoria e o canal do cadastro da plataforma (dec. 498), a conta de receita da plataforma (11 a 14 do plano financeiro), o cliente consumidor (CPF e endereço) e segue a reserva e o faturamento com NF-e |
| Nota e etiqueta | O App emite a NF-e, com os dados do **intermediador** (CNPJ da plataforma e identificação do vendedor nela, obrigatórios na venda por plataforma), e devolve ao hub a chave e o XML; o hub traz a etiqueta de envio para imprimir |
| Repasses | Cada repasse da plataforma vira títulos a receber da plataforma (cadastrada como pessoa), com taxas, fretes, Full, anúncios e devoluções lançados nas contas 222 a 228; o repasse é conciliado com o extrato |
| Devoluções e cancelamentos | O hub avisa; o App cancela o pedido ou abre a devolução (etapa 4) |

## 3. Preparado desde já
- Categoria e canal fixos por plataforma, no cadastro dela (`04_vendas.md`, dec. 498) e contas de receita por plataforma no plano financeiro (grupo 110).
- Local de estoque do tipo **em terceiros** (`05_estoque.md`).
- O bloqueio de nota para outro estado (`07_fiscal.md`) só sai quando as regras interestaduais forem validadas.

## 4. Escolha do hub (tarefa 7.9)
Comparar ao menos três hubs: plataformas atendidas (Mercado Livre, Shopee, Amazon e a do site), pedidos, estoque, preço, nota,
etiquetas, repasses, devoluções, avisos automáticos (webhooks), ambiente de teste, documentação, suporte em português e custo.
Registrar a escolha em `docs/decisoes.md`.

## 5. Decisões e dúvidas
As regras acima já trazem as decisões em vigor; o histórico fica em `docs/decisoes.md` e `docs/rastreabilidade.md`. O que falta
definir está em `docs/duvidas_em_aberto.md`: não implemente esses pontos antes da resposta.
