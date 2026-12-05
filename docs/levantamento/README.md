# Levantamento por análise de telas (sistemas atuais)

Objetivo: entender **o que** os sistemas usados hoje fazem (campos, regras, fluxos) e transformar isso em
especificações do nosso App. Usamos o conceito, não a cópia: layout, textos e marca dos sistemas originais não são reproduzidos.

## Passo a passo

1. **Inventário:** preencher a tabela de sistemas abaixo.
2. **Capturar telas** (Win+Shift+S), uma pasta por sistema e módulo:
   `docs/levantamento/<sistema>/<modulo>/01_listagem.png`, `02_cadastro_aba_dados.png`, …
   - Capturar o fluxo completo: listagem → inclusão → cada aba → mensagens de erro → relatórios/impressões.
   - **Usar dados fictícios ou borrar** CPF, CNPJ, nomes e valores reais (LGPD).
3. **Analisar:** para cada tela ou grupo de telas, criar um arquivo a partir de `MODELO_analise.md`
   (`<sistema>/<modulo>/analise.md`). A análise pode ser feita no chat do Claude (enviando as imagens)
   ou no Claude Code (com as imagens na pasta), usando o prompt abaixo.
4. **Decidir:** o dono marca, campo a campo, o que entra, o que sai e o que muda.
5. **Consolidar:** as decisões viram (ou atualizam) a especificação do módulo em `docs/especificacoes/`.
   Só a especificação é usada para implementar.

## Prompt para o Claude Code

> Analise as imagens em docs/levantamento/<sistema>/<modulo>/ e preencha docs/levantamento/<sistema>/<modulo>/analise.md
> seguindo docs/levantamento/MODELO_analise.md. Liste todos os campos visíveis, tipos prováveis, obrigatoriedade,
> regras de negócio aparentes e o fluxo entre telas. Compare com docs/especificacoes/<spec do módulo>.md e aponte
> o que falta ou diverge. Não altere a especificação nem código; só a análise.

Depois de revisar a análise:

> Com base nas decisões marcadas em docs/levantamento/<sistema>/<modulo>/analise.md, atualize
> docs/especificacoes/<spec do módulo>.md. Mostre o plano antes de alterar.

## Inventário de sistemas

| Sistema | Fornecedor | Usado por (empresas) | Módulos usados | Banco de dados | Status da análise |
| --- | --- | --- | --- | --- | --- |
| (sistema do Cadastro de Agentes) | | | Cadastros | | Cadastro de pessoas analisado |
| (mapa de módulos de distribuidora) | — | Todas | Todos | — | Analisado: `01_mapa_modulos_e_decisoes.md` |
| (planilha Mapa de Cotação) | — | Todas | Licitações | — | Analisado: `02_mapa_de_cotacao.md` |
| (mapeamento dos módulos 2 a 7) | — | Todas | Compras, Estoque, Vendas, Fiscal, Financeiro, Controladoria | — | Analisado: `03_mapeamento_modulos_2_a_7.md` |
| (manual de requisitos e telas, App B2B) | — | Todas | Clientes, CRM, Produtos, Logística, Financeiro | — | Analisado: `04_manual_requisitos_e_telas.md` |
| (conversa com o Gemini: sistema de posto + SuasVendas) | — | Todas | Todos | — | Analisado: `05_conversa_gemini.md` |
| (revisão como analista: logística) | — | Todas | Logística, Vendas, Financeiro | — | Analisado: `06_analise_requisitos_logistica.md` |
| (revisão gerencial: requisitos, desenvolvimento e negócio) | — | Todas | Todos | — | Analisado: `07_revisao_gerencial.md` |
| (revisão da solução e da construção) | — | Todas | Todos | — | Analisado: `08_revisao_solucao_construcao.md` |
| (revisão geral: caminho e melhorias) | — | Todas | Todos | — | Analisado: `09_revisao_geral.md` |
| (integração com o Claude) | — | Todas | Controladoria, Financeiro, Licitações | — | Adiado (futuro): `10_integracao_claude.md` |
| (alinhamento antes de iniciar) | — | Todas | Todos | — | Analisado: `11_alinhamento_inicio.md` |
| (tarefas, workflow e comunicação interna) | — | Todas | Todos | — | Analisado: `12_tarefas_e_comunicacao.md` |
| (plano de contas da empresa, 5 imagens) | — | Todas | Financeiro, Controladoria | — | Analisado: `13_plano_de_contas.md` |
| (plano de contas do sistema atual, planilha) | — | Todas | Contabilidade, Financeiro, Controladoria | — | Analisado: `14_plano_de_contas_contabil.md` |
| (telas do sistema atual b2click e melhorias M01 a M123, planilha de outra conversa) | — | Todas | Todos | — | Analisado: `15_sistema_atual_b2click.md` |
| (revisão da linguagem para o desenvolvimento e melhorias) | — | Todas | Todos | — | Analisado: `16_revisao_para_desenvolvimento.md` |
| (Manto App e App Litos, concorrente, site público) | Manto Sistemas | — | Todos | — | Analisado: `17_analise_manto.md` |
| (Manto App, telas no teste de 7 dias) | Manto Sistemas | — | Todos | — | Analisado: `18_telas_manto.md` |
| (revisão da conversa: organização e melhorias) | — | Todas | Todos | — | Analisado: `19_revisao_conversa.md` |
| (logo e manual de identidade visual da Mandey) | — | Mandey | Telas e impressos | — | Analisado: `20_identidade_visual.md` |
| (API fiscal: Spedy, página e contrato OpenAPI públicos) | Spedy | — | Fiscal | — | Analisado: `21_api_fiscal_spedy.md` |
| (servidor: VPS com data center no Brasil) | Hostinger e outros | — | Infraestrutura | — | Analisado: `22_servidor_vps.md` |
| (assinatura digital de documentos) | — | Todas | Cadastros, Licitações, Vendas | — | Analisado: `23_assinatura_digital.md` |
| (natureza de operação e cópia de pedido) | — | Todas | Vendas, Fiscal | — | Analisado: `24_natureza_operacao.md` |
| (entrada de notas: XML pelo manifesto e nota digitada) | — | Todas | Compras, Fiscal | — | Analisado: `25_entrada_de_notas.md` |
| (grupo tributário por NCM e natureza de operação) | — | Todas | Fiscal, Produtos, Vendas | — | Analisado: `26_grupo_tributario.md` |
| (margem com a alíquota do mês e sócios em comum no limite do Simples) | — | Todas | Vendas, Fiscal | — | Analisado: `27_margem_e_limite_simples.md` |
| (revisão de todas as regras fiscais: melhorias e usabilidade) | — | Todas | Fiscal, Vendas, Compras | — | Analisado: `28_revisao_fiscal.md` |
| (revisão da solução e pendências para iniciar) | — | Todas | Todos | — | Analisado: `29_revisao_para_iniciar.md` |
| (menos tempo de desenvolvimento) | — | Todas | Todos | — | Analisado: `30_tempo_de_desenvolvimento.md` |
| (protótipo ampliado e encontro de contas) | — | Todas | Financeiro, Vendas, Estoque | — | Analisado: `31_prototipo_ampliado.md` |
| (tela de orçamento e frete) | — | Todas | Vendas | — | Analisado: `32_orcamento_e_frete.md` |
| (preparação do servidor) | — | Todas | Infraestrutura | — | Analisado: `33_preparacao_do_servidor.md` |
| | | | | | |
