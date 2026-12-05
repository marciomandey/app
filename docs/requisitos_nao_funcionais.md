# Requisitos não funcionais

Metas medidas com o **seed de volume** (comando `seed_volume`: dados fictícios em quantidade real — 20 mil clientes, 10 mil produtos,
100 mil pedidos, 500 mil movimentações de estoque e 300 mil títulos) antes de cada etapa ir para a produção.

| Assunto | Requisito |
| --- | --- |
| Telas e buscas | Telas em até **1 segundo**; busca e autocompletar de produto e cliente em até **0,3 segundo** (dec. 456) |
| Listagens | Paginadas no banco; até 1 segundo com o seed de volume |
| Relatórios pesados | Acima de 10 segundos rodam em segundo plano (Celery) e avisam quando o arquivo está pronto; notas e boletos em lote, busca na SEFAZ e e-mails também (dec. 454) |
| Faturamento | Faturar 30 pedidos (gerencial) em até 15 segundos; com NF-e, o envio é em segundo plano |
| Recálculo de custo | Um produto com 1 ano de movimento em até 30 segundos; todos os produtos em segundo plano |
| App do motorista | Abrir a viagem já baixada em até 2 segundos, mesmo sem sinal |
| Capacidade | 10 usuários simultâneos e 3 motoristas, somando as empresas (dec. 252) |
| Disponibilidade | Monitor externo a cada 5 minutos; publicações fora do horário de expediente |
| Internet na loja e no depósito | O App é web: sem internet não há venda nem separação (só o app do motorista segue sem sinal). Recomendação de infraestrutura: segundo link (ex.: 4G, com troca automática) no balcão e no depósito, testado antes da virada (levantamento 17) |
| Perda máxima de dados (RPO) | 15 minutos (backup contínuo, dec. 245) |
| Tempo para voltar ao ar (RTO) | 4 horas (script de reconstrução e restauração testados; mantido na dec. 435) |
| Navegadores | Chrome atual no Windows e no Android |
| Telas | Notebook e desktop; tablet Galaxy Tab S10; celular a partir de 360 px de largura (coletor e app do motorista) |
| Usabilidade | Atalhos de teclado padrão (arquitetura 3.1); formatos brasileiros de data, número e moeda |
| Segurança | HTTPS; bloqueio por tentativas; sessão expira após 30 minutos sem uso (`minutos_sessao_inativa`, dec. 378); teste de cobertura de telas |
| Auditoria | Histórico de alterações e `LogAcaoSensivel` permanentes; log de acesso por 90 dias; logs da aplicação por 90 dias |
| Qualidade do código | Regras de negócio com teste; testes de navegador (Playwright) nos fluxos principais; ruff sem erros; type hints; `manage.py check --deploy` no CI |
