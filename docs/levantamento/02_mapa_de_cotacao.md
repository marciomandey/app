# Levantamento 02 — Planilha "Mapa de Cotação"

Data: 2026-11-16. Origem: planilha enviada pelo dono (`MAPA DE COTAÇÃO.xlsx`, uma aba). É a base do **Painel de cotação** do módulo
de licitações (`docs/especificacoes/12_licitacoes.md`, seção 3.1). A planilha tem custos reais e **não é guardada no projeto**;
aqui fica só a estrutura.

## Estrutura (colunas A a N)

| Coluna | Conteúdo | Observação |
| --- | --- | --- |
| COD | código do item do governo da Bahia | formato `00.00.00.00000000-0` |
| ITEM | descrição do item no catálogo do governo | |
| VALOR | preço de compra da caixa/embalagem cotada | linhas sem cotação trazem o texto "R$" ou zero |
| IPI | percentual de IPI | preenchido em poucas linhas |
| ICMS | alíquota de ICMS da compra | 20,5 na maioria; também 4, 7 e 12 |
| FRETE | frete em R$ por caixa | raro |
| CX | unidades por caixa | 1 na maioria; também 5, 6, 10, 12, 20, 50, 100… |
| CUSTO+IPI | `= VALOR + VALOR × IPI%` | fórmula |
| CUSTO+IMP | `= CUSTO+IPI + CUSTO+IPI × ((20,5 − ICMS) × 0,8) ÷ 100` | fórmula |
| CUSTO T | `= (CUSTO+IMP + FRETE) ÷ CX` | fórmula; custo unitário final |
| MARCA, MODELO | texto | modelo às vezes numérico |
| FORNECEDOR | texto livre | cerca de 70 nomes, incluindo marketplaces |
| DATA | data da cotação | |

As três fórmulas são iguais em todas as linhas.

## Números da planilha
- 2.005 itens com código (1.978 códigos distintos); 195 linhas vazias no fim, só com as fórmulas.
- **898 itens com cotação** e cerca de 1.100 ainda sem preço.

## Pontos encontrados na planilha
A planilha **não será importada** (decisão do dono em 2026-11-16): ela serviu para entender a lógica, e os dados serão lançados
pelo usuário no próprio sistema. Os achados abaixo viraram **validações na digitação**.

| Achado | Quantidade | Validação no sistema |
| --- | --- | --- |
| Código repetido | 27 códigos | mostrar as linhas e usar a de data mais recente, com confirmação |
| Código com espaço ou quebra de linha | 4 | limpar e validar o formato |
| ICMS vazio em linha com valor | 4 | a fórmula trata como zero e acresce 16,4%; o sistema exige o ICMS |
| Data digitada como texto, com erro (ex.: ano "1026", "206") | 26 | apontar para correção |
| Data fora do esperado (ano 1900; uma data futura, em 2027) | 3 | apontar para correção |
| Linhas com valor e sem data | 64 | apontar; a data é obrigatória no sistema |
| Valor em texto "R$" | 832 | importar como item sem cotação ("a cotar") |

## Decisões aplicadas
- A cotação é única para todas as empresas.
- O "preço da cotação" das dispensas ativas é o **CUSTO T**.
- A margem da dispensa é um percentual sobre o CUSTO T: valor para participar = CUSTO T × (1 + margem ÷ 100).
- Os números 20,5 (alíquota interna) e 0,8 (fator) viram parâmetros.
- 20,5 é a alíquota de ICMS da Bahia (pode mudar); 0,8 é o desconto para pagamento do ICMS.
- O CUSTO T está sempre na unidade em que o governo compra o item.
- A cotação vale 15 dias, com o prazo em parâmetro.
