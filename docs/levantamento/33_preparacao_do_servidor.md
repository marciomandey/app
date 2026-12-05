# Levantamento 33 — Preparação do servidor (2026-12-05)

Na tarefa 0.1, com o VPS da Hostinger contratado (Brasil, Ubuntu 24.04 LTS, acesso de root pela senha), o dono pediu: "atualize os
usuários somente para admin e dev".
Situação: **571 e 573 registradas**; 572 aguardando resposta.

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 571 | Usuários que entram no servidor | Só o `admin` e o `dev`: o root entra uma única vez, pela senha, para criar o `admin`, e na 0.2 fica travado (sem senha, sem chave e sem login pelo SSH); as chaves SSH são só as do `admin` e do `dev`, e as chaves do hPanel, que vão para o root, não são usadas | `arquitetura.md`, `plano_construcao.md` |
| 573 | Nome do sistema e nomes técnicos | De "ERP" para **App** em tudo: todos os documentos, inclusive o histórico do levantamento e das decisões, e os nomes técnicos — repositório `app`, pasta `~/projetos/app`, sessão do tmux e do Remote Control, comentários das chaves SSH, atalhos `app-dev` e `app-admin`, pilhas `app-homolog` e `app-prod`; o módulo do Django passa a ser "app Django" | `arquitetura.md`, `plano_construcao.md`, `CLAUDE.md` |

## Respostas (2026-12-05)
- **571:** pedido do dono (acima).
- **573:** "gostaria de atualizar tudo: nome do sistema e tudo que se refere a erp muda para app".

## Feito sem objeção
- **Chaves SSH já criadas:** o comentário muda com `ssh-keygen -c` no Windows e no `authorized_keys` do servidor; o termo genérico
  "ERPs" (outros sistemas) e endereços de sites de terceiros ficam como estão.
- **Guia do servidor** (`guia_servidor_etapa0.md`), ajustado na execução:
  - a pasta `.ssh` do Windows é criada antes das chaves;
  - o admin é criado na 0.1, no primeiro acesso, e recebe a chave pelo PowerShell; da 0.2 em diante, tudo é feito como admin;
  - emergência: o Terminal do navegador do hPanel passa para o console serial quando o SSH ou o firewall travam, e lá entra o admin
    com a senha dele;
  - telas do `full-upgrade` (manter a configuração instalada), reinício no fim da 0.2 e snapshot no hPanel;
  - usuário de pessoa que tenha vindo na imagem do provedor é travado, não apagado;
  - a imagem da Hostinger já traz o grupo `admin` (o `adduser admin` falha): o usuário admin é criado dentro dele, depois de
    conferir que o grupo não tem outros membros;
  - o primeiro login pela chave só aceita a chave (`PreferredAuthentications=publickey`), para não entrar pela senha sem perceber;
    se o SSH já estiver só por chave e a chave do admin faltar, ela é colada no `authorized_keys` pela sessão aberta ou pelo
    Terminal do navegador do hPanel.
  - a chave pública do dev vai do Windows para o servidor pelo próprio SSH do admin, sem copiar e colar no `nano`.

## Pergunta (572)
**572.** **Usuário `deploy`.** A arquitetura (6.2 e 6.8) prevê o `deploy`, usado só pelo GitHub Actions para publicar na homologação
depois de cada merge e, com a aprovação do dono, na produção (tarefa 0.7). Ninguém entra com ele: não tem senha nem shell, e a chave
dele só roda o comando de publicação. Ele continua? Recomendado: sim; sem ele, cada publicação seria feita pelo dono, como admin, no
servidor.
