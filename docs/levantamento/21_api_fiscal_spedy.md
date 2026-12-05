# Levantamento 21 — API fiscal: análise da Spedy (2026-11-23)

Pedido do dono: usar a Spedy (spedy.com.br/api) para emitir os documentos fiscais. Analisados a página da API e o contrato OpenAPI
público (api.spedy.com.br/swagger/v1/swagger.json), comparados com os critérios de `07_fiscal.md`, seção 1.
Situação: **respondido em 2026-11-23** (520 e 521); candidatas para a tarefa 4.10 pesquisadas no mesmo dia.

## Cobertura dos critérios
| Critério (`07_fiscal.md`) | Spedy |
| --- | --- |
| NF-e e NFC-e | Sim: emitir, consultar, cancelar, carta de correção (NF-e), inutilizar, XML e PDF (DANFE retrato, simplificado e cupom da NFC-e) |
| Manifestação do destinatário e notas recebidas | Sim para NF-e: busca das notas contra o CNPJ, XML, DANFE e manifestação; CT-e recebido, não |
| MDF-e (futuro, dec. 216) e CT-e (futuro, dec. 213) | Não têm |
| Consulta de tributação por NCM (dec. 117) | Não tem; quem calcula e envia os impostos de cada item é o App (CSOSN, CFOP, ICMS, PIS, COFINS, DIFAL, IBS/CBS) |
| Consulta da IE na SEFAZ (dec. 499, se a API oferecer) | Não tem |
| Reforma tributária (CBS/IBS) | Sim: campos por item da NT 2025.002 |
| Ambiente de testes gratuito | Sim: sandbox igual à produção (plano Desenvolvedor, gratuito) |
| Documentação | Boa: contrato OpenAPI, documentação em Markdown e rejeições explicadas em português |
| Custo por nota | Sem tabela pública: proposta por volume de notas e de empresas, sem taxa de implantação |
| Suporte em português | Sim: especialista fiscal pelo WhatsApp, do sandbox à produção |
| Guarda do XML | Baixa XML e PDF; o prazo de guarda não aparece (o App guarda as próprias cópias por 5 anos, `07_fiscal.md`) |

## Outros pontos a favor
- **Várias empresas numa integração:** cada CNPJ com o seu certificado A1, séries, numeração e chave de API; um webhook para todas.
- **Avisos por webhook assinado** (autorizada, rejeitada, cancelada, nota recebida), com consulta de situação como reserva.
- **Contingência:** NF-e em SVC sem ação do App; NFC-e sem internet, ligada por empresa (bom para o balcão).
- **Sem duplicar:** o mesmo `integrationId` atualiza a nota em vez de criar outra (chave de idempotência do App).
- **Finalidades:** normal, complementar, ajuste, devolução (com a nota referenciada), entrada e saída.

## Como entra no nosso desenho
- O App continua dono das regras: o grupo tributário calcula os impostos de cada item e manda a nota completa; a Spedy assina,
  transmite, devolve o XML e o PDF e avisa por webhook. Os módulos de vendas, clientes e produtos da Spedy não são usados.
- Chave da API e certificado de cada empresa guardados criptografados, como as credenciais do Inter.
- Os links de XML e PDF da Spedy abrem sem a chave; o App envia o documento pelos próprios meios e não depende desses links.
- O "faturar carga emite as notas em lote" segue pelo Celery, uma chamada por nota (a Spedy não tem envio em lote).
- **A conferir no sandbox (tarefa 4.10):** NF-e de venda pelo Simples na Bahia, NFC-e com contingência, devolução, bonificação e
  transferência, cancelamento, carta de correção, inutilização, manifestação e os limites de requisição.

## Candidatas para a tarefa 4.10 (pesquisa de 2026-11-23, pelas páginas públicas)
| Fornecedor | Emite NF-e e NFC-e | Tributação pelo NCM | MDF-e | Notas recebidas e manifestação | Preço publicado |
| --- | --- | --- | --- | --- | --- |
| Spedy | Sim | Não | Não | Sim (NF-e) | Não: proposta por volume |
| NFE.io | Sim | Sim: motor de cálculo (CFOP, CST/CSOSN, ICMS, ST, DIFAL, FCP, PIS, COFINS, IPI), cobrado por uso; IBS/CBS fora do cálculo | Não encontrado | Sim (NF-e e CT-e) | Sim: R$ 190/mês até 250 NF-e a R$ 375/mês até 1.000; consulta de IE nos planos maiores |
| Focus NFe | Sim | Não encontrado | Sim | Recebimento de NF-e e CT-e | Sim: R$ 572/mês com 4.000 documentos e CNPJs ilimitados |
| PlugNotas (TecnoSpeed) | Sim | Só os tributos aproximados (IBPT) | Sim | Notas destinadas | Não verificado |
| Buscador NCM (só consulta) | — | Sim: pré-nota por item, com IBS/CBS e Simples em parte; em piloto, sem SLA | — | — | Avaliação grátis (100 consultas por dia) |
| LegisWeb (só consulta) | — | ST, MVA, IPI, PIS/COFINS e benefícios; não cita Simples | — | — | Cotação |

Pela preferência da dec. 520, a NFE.io é a única encontrada que emite e consulta a tributação pelo NCM; a comparação confere no
sandbox e com a proposta de preço para as 6 empresas.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 519 | API fiscal | Spedy é a preferida do dono; confirmação na tarefa 4.10 | `07_fiscal.md`, `arquitetura.md` |
| 520 | Escolha da API fiscal | Mantida a comparação de ao menos três na tarefa 4.10, de preferência com uma API que também consulte a tributação pelo NCM | `07_fiscal.md`, `arquitetura.md`, `plano_construcao.md` |
| 521 | Consultar tributação (dec. 117) | Mantido; nos testes da tarefa 4.10, procurar outra API que dê a indicação de tributação pelo NCM | `07_fiscal.md`, `02_produtos.md`, `arquitetura.md` |

## Respostas (2026-11-23)
- **521:** deixa; nos testes podemos procurar outra API que tenha essa indicação.
- **520:** pode deixar e procurar uma API que traga também a consulta de tributação pelo NCM.

## Perguntas feitas (520 e 521)

**520.** **Confirmação da Spedy:** a tarefa 4.10 pede comparar ao menos três fornecedores. Proposta: trocar a comparação por
**teste completo no sandbox** (lista acima) e **proposta de preço** para as 6 empresas; só se a Spedy falhar em algum dos dois,
comparar outras. MDF-e e CT-e (futuros) ficam para a etapa 11, com outra API só para eles se a Spedy ainda não tiver. Recomendo.

**521.** **"Consultar tributação" no produto (dec. 117):** a Spedy não sugere a tributação pelo NCM. Proposta: retirar o botão; a
tributação vem do grupo tributário validado com o contador, como já é na emissão. A alternativa é contratar à parte um serviço de
tributação, com custo próprio. Recomendo retirar.

## Atualização (2026-11-29)
- O MDF-e é exigido nas entregas com a frota própria (dec. 536): a Spedy não emite; na tarefa 4.10, analisar outra API que inclua o MDF-e.
