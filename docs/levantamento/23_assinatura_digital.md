# Levantamento 23 — Assinatura digital de documentos (2026-11-27)

Pedido do dono: anexar um documento no sistema e poder assiná-lo com o certificado digital.
Situação: **respondido em 2026-11-27** (524).

## Proposta
- Assinar PDF no padrão ICP-Brasil (PAdES), com validade jurídica plena (assinatura qualificada, Lei 14.063/2020); o sistema guarda
  o original e a versão assinada e registra quem assinou e quando.
- Certificado da empresa (e-CNPJ A1, o mesmo da NF-e) ou da pessoa (e-CPF A1, com a senha digitada na hora); token ou cartão (A3):
  a pessoa assina fora e anexa o PDF assinado.
- Conferência das assinaturas de documentos recebidos (contratos e atas).
- Biblioteca nova: pyHanko (livre, em Python); escopo da etapa 1 fechado (dec. 515), por isso na etapa 2, com as licitações.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 524 | Assinatura digital de PDF | Sim, na etapa 2, com a pyHanko; certificado da empresa e da pessoa (A1) e conferência de documentos assinados; nos contratos do cadastro da pessoa e nas propostas | `11_configuracoes.md`, `01_cadastro_pessoas.md`, `12_licitacoes.md`, `04_vendas.md`, `arquitetura.md` |

## Respostas (2026-11-27)
- **524:** sim; contratos que podemos inserir no agente (cadastro da pessoa) e propostas.

## Perguntas feitas (524)

**524.** Incluo a assinatura digital de PDF na etapa 2, com a pyHanko, o certificado da empresa e o da pessoa (A1), e a conferência
de documentos assinados? E quais documentos vocês mais precisam assinar hoje?
