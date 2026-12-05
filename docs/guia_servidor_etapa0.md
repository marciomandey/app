# Guia do servidor — etapa 0 (tarefas 0.1 a 0.6)

Passo a passo para o dono executar, copiando e colando os comandos (dec. 547). Os scripts das pilhas, do backup, da homologação, do
monitor e da reconstrução (tarefas 0.7 a 0.13) vêm depois, escritos pelo Claude Code já no servidor, cada um com o seu passo a passo.

**Tenha à mão:** o painel da Hostinger (hPanel), o acesso ao registro do domínio mandey.com.br (onde ele foi comprado, ex.:
Registro.br), a conta do GitHub e o computador com Windows (PowerShell e VS Code).

**Convenções:** troque `IP_DO_SERVIDOR` pelo IP do VPS (está no hPanel) e `SEU_USUARIO` pelo seu usuário do GitHub. Linhas que
começam com `#` são comentários. Rode um bloco de cada vez e confira a saída antes do próximo.

## 0.1 VPS, chaves SSH e endereço

### No Windows: criar as duas chaves (PowerShell)
```powershell
New-Item -ItemType Directory -Force $HOME\.ssh | Out-Null
ssh-keygen -t ed25519 -C "admin-app" -f $HOME\.ssh\id_ed25519_admin
ssh-keygen -t ed25519 -C "dev-app" -f $HOME\.ssh\id_ed25519_dev
Get-Content $HOME\.ssh\id_ed25519_admin.pub
```
Use uma frase-senha em cada chave e guarde no gerenciador de senhas. A parte privada (sem `.pub`) nunca sai do seu computador.

### No hPanel
1. Em **Visão geral**, confira o local do servidor (**Brasil**); em **SO e painel** (*OS & Panel*), o sistema **Ubuntu 24.04 LTS**
   sem painel de controle (trocar o sistema apaga o VPS; num VPS novo, não há o que perder).
2. Anote o **IP do servidor** e a **senha de root** (definida na contratação ou em **Configurações**). O root serve só para criar o
   `admin`, logo abaixo; na 0.2 ele é travado, e só o `admin` e o `dev` entram no servidor (dec. 571). Não use as **Chaves SSH** do
   hPanel: elas vão para o root.

### Endereços
- Produção: **app.mandey.com.br**. Homologação: **homologacao.mandey.com.br** (sugerido).
- No DNS atual do domínio (onde o mandey.com.br está hoje, ex.: Registro.br ou Hostinger), crie dois registros **A**, `app` e
  `homologacao`, com o IP do servidor. O Caddy obtém o HTTPS sozinho na tarefa 0.7.
- O **Cloudflare** entra no fim do desenvolvimento (tarefa 10.2, dec. 433 e 551).
- Use o **IP do servidor** no SSH: continua valendo quando o Cloudflare entrar, porque ele só repassa as telas.

### Primeiro acesso: criar o admin (como root, pela senha, uma única vez)
```powershell
ssh root@IP_DO_SERVIDOR
```
Responda `yes` à pergunta sobre a impressão digital do servidor e digite a senha de root (ou use o **Terminal do navegador** do
hPanel). No servidor:
```bash
getent group admin
if getent group admin > /dev/null; then adduser --ingroup admin admin; else adduser admin; fi
usermod -aG sudo admin
id admin
exit
```
Na imagem da Hostinger, o grupo `admin` já existe: o usuário entra nele. A primeira linha não pode mostrar nenhum nome depois do
último `:` (o grupo `admin` também dá `sudo`); se mostrar, pare e confira antes de seguir. O `id admin` mostra os grupos `admin` e `sudo`.
O `adduser` pede a senha do admin: forte e guardada no gerenciador. Ela é a senha do `sudo` e a da emergência: o **Terminal do
navegador** do hPanel passa para o console serial quando o SSH ou o firewall travam, e lá o login é por usuário e senha. Pelo SSH,
o admin entra só pela chave.

### Chave do admin e primeiro login pela chave (PowerShell)
```powershell
Get-Content $HOME\.ssh\id_ed25519_admin.pub
Get-Content $HOME\.ssh\id_ed25519_admin.pub | ssh admin@IP_DO_SERVIDOR "install -d -m 700 ~/.ssh && cat >> ~/.ssh/authorized_keys && chmod 600 ~/.ssh/authorized_keys"
ssh -o PreferredAuthentications=publickey -i $HOME\.ssh\id_ed25519_admin admin@IP_DO_SERVIDOR
```
A primeira linha precisa mostrar a chave (começa com `ssh-ed25519`); se der erro, as chaves não foram criadas neste Windows: volte
ao início da 0.1. O segundo comando pede a senha do admin (é a última vez que ela passa pelo SSH). O terceiro só aceita a chave e
pede só a frase-senha dela; se ele recusar, não siga para a 0.2. Já no servidor, confira o `sudo` e o plano (Ubuntu 24.04, 4 vCPU, 16 GB de memória e 200 GB de disco):
```bash
sudo -v && echo "sudo ok"; lsb_release -ds; nproc; free -h | head -2; df -h /
```
*Pronto (0.1):* você entra como admin pela chave, sem digitar a senha do servidor; o root não tem chave.

## 0.2 Preparar o servidor (como admin)

### Pacotes e fuso
```bash
sudo timedatectl set-timezone America/Sao_Paulo
sudo apt update && sudo apt -y full-upgrade
sudo apt -y install ufw fail2ban unattended-upgrades ca-certificates curl gnupg git tmux jq unzip uidmap dbus-user-session
```
Se o `full-upgrade` abrir uma tela sobre um arquivo de configuração, escolha manter a versão instalada (*keep the local version*);
na tela dos serviços a reiniciar, só Enter.

### SSH só por chave e root travado (dec. 571)
```bash
sudo tee /etc/ssh/sshd_config.d/00-app.conf > /dev/null <<'EOF'
PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
PubkeyAuthentication yes
EOF
sudo sshd -t && sudo systemctl restart ssh
sudo sshd -T | grep -E '^(permitrootlogin|passwordauthentication) '
```
O nome começa com `00` para valer antes dos outros arquivos da pasta (no SSH, vale o primeiro valor lido). A última linha precisa
mostrar `permitrootlogin no` e `passwordauthentication no`. Abra um novo login como admin antes de fechar a janela atual.

Depois, trave o root e confira quem entra no servidor:
```bash
sudo passwd -l root
sudo rm -f /root/.ssh/authorized_keys
sudo passwd -S root
awk -F: '$3 >= 1000 && $3 < 65534 {print $1}' /etc/passwd
```
O `passwd -S` precisa mostrar `L` (travado). A última linha lista os usuários de pessoas: só o `admin` (o `dev` entra na 0.3).
Outro nome veio na imagem do provedor: trave com `sudo usermod -L -e 1 -s /usr/sbin/nologin NOME`. Em emergência, entre como admin
pelo Terminal do navegador do hPanel.

### Firewall, fail2ban e atualizações automáticas
```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw enable
sudo ufw status verbose
sudo systemctl enable --now fail2ban
sudo fail2ban-client status sshd
sudo dpkg-reconfigure -plow unattended-upgrades
```
Na última, responda **Sim**. Atenção: porta publicada por container do Docker passa por fora do `ufw`; por isso o banco e o Redis
nunca publicam porta no servidor (`arquitetura.md`, 6.3).

### Docker do sistema (repositório oficial)
```bash
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt update
sudo apt -y install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin docker-ce-rootless-extras
sudo docker run --rm hello-world
```
O admin usa o Docker com `sudo`, sem entrar no grupo `docker` (que equivale a root).

### GitHub CLI (`gh`), para o Claude Code abrir os pull requests (dec. 552)
```bash
sudo curl -fsSLo /etc/apt/keyrings/githubcli-archive-keyring.gpg https://cli.github.com/packages/githubcli-archive-keyring.gpg
sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update && sudo apt -y install gh
gh --version
```
O Ubuntu 24.04 também tem o `gh`, numa versão antiga; o repositório oficial mantém o programa atualizado.

### Reiniciar e guardar um snapshot
```bash
sudo reboot
```
Um minuto depois, entre de novo como admin e confira que tudo voltou: `sudo ufw status`, `sudo fail2ban-client status sshd` e
`sudo docker run --rm hello-world`. Depois, no hPanel, em **Backups e monitoramento**, crie um **snapshot**: é o ponto de volta do
servidor preparado.

*Pronto (0.2):* `sshd -T` mostra root e senha desligados; o root está travado e só o `admin` aparece entre os usuários; `ufw status` mostra só 22, 80 e 443; o fail2ban está ativo; o `hello-world`
roda; o `gh --version` responde.

## 0.3 Usuário dev com Docker rootless

### Criar o usuário (como admin)
```bash
sudo adduser --disabled-password --gecos "" dev
sudo install -d -m 700 -o dev -g dev /home/dev/.ssh
```
No PowerShell do Windows, mande a chave pública do dev para o servidor (entrando como admin):
```powershell
Get-Content $HOME\.ssh\id_ed25519_dev.pub | ssh -i $HOME\.ssh\id_ed25519_admin admin@IP_DO_SERVIDOR "cat > /tmp/dev.pub"
```
De volta ao servidor, como admin:
```bash
sudo install -m 600 -o dev -g dev /tmp/dev.pub /home/dev/.ssh/authorized_keys && rm /tmp/dev.pub
sudo loginctl enable-linger dev
sudo cat /home/dev/.ssh/authorized_keys
id dev
grep ^dev: /etc/subuid /etc/subgid
```
O `authorized_keys` mostra uma linha só, terminando em `dev-app`. O `id dev` não pode mostrar `sudo` nem `docker`. As duas linhas do `grep` precisam existir (são as faixas de IDs do Docker rootless).

### Instalar o Docker rootless (entrando direto como dev, pelo SSH)
```powershell
ssh -i $HOME\.ssh\id_ed25519_dev dev@IP_DO_SERVIDOR
```
```bash
dockerd-rootless-setuptool.sh install
systemctl --user enable --now docker
docker context use rootless
docker info --format '{{.SecurityOptions}}'
docker run --rm hello-world
docker ps -a
ls /var/lib/docker
```
Entre como dev pelo SSH (não use `sudo su - dev`): o Docker rootless precisa da sessão do próprio usuário. No Ubuntu 24.04, o pacote
instalado na 0.2 já traz o perfil do AppArmor do rootless. O `docker info` deve mostrar `name=rootless`.

*Pronto (0.3):* como dev, `docker ps -a` mostra só o que o dev criou, nunca os containers do sistema, e o `ls /var/lib/docker` dá
"permissão negada".

## 0.4 Ambiente de desenvolvimento

### No Windows: VS Code e o atalho do SSH
Instale o VS Code e a extensão **Remote - SSH**. No PowerShell, grave os atalhos no arquivo `config` da pasta `.ssh` (em ASCII:
o OpenSSH do Windows não lê o UTF-16 que o PowerShell 5 usa por padrão):
```powershell
@"

Host app-dev
    HostName IP_DO_SERVIDOR
    User dev
    IdentityFile ~/.ssh/id_ed25519_dev

Host app-admin
    HostName IP_DO_SERVIDOR
    User admin
    IdentityFile ~/.ssh/id_ed25519_admin
"@ | Out-File -Encoding ascii -Append $HOME\.ssh\config
ssh app-dev
```
O `ssh app-dev` entra como dev (saia com `exit`). No VS Code: F1 → "Remote-SSH: Connect to Host" → `app-dev`. O `app-admin` é só para administrar o servidor, nunca para programar.

### No servidor, como dev: Git, tmux e Claude Code
```bash
git config --global user.name "Seu nome"
git config --global user.email "seu-email@mandey.com.br"
git config --global init.defaultBranch main
curl -fsSL https://claude.ai/install.sh | bash
exec bash -l
docker --version; git --version; gh --version | head -1; claude --version
claude doctor
```
Se o `claude` não for encontrado, feche e abra o terminal (o instalador põe o programa em `~/.local/bin`). No primeiro `claude`,
escolha entrar com a conta do Claude (o **Max** é o recomendado, dec. 553): ele mostra um link; abra no navegador do Windows,
autorize e cole no terminal o código que aparecer. Para sessões longas, use `tmux new -s app`; para voltar depois de a conexão
cair, `tmux attach -t app`.

*Pronto (0.4):* `docker --version`, `git --version`, `gh --version` e `claude --version` respondem na sessão do dev, e o VS Code
entra como `app-dev`.

## 0.5 Pasta do projeto
No Windows (PowerShell), envie a documentação para o servidor:
```powershell
scp $HOME\Downloads\app_docs.zip app-dev:~/
```
No servidor, como dev:
```bash
mkdir -p ~/projetos/app && cd ~/projetos/app
git init
unzip -q ~/app_docs.zip -d ~/projetos/app
chmod +x .claude/hooks/*.sh .githooks/pre-push
ls -a
claude
```
O `ls -a` mostra `CLAUDE.md`, `docs`, `prototipos`, `.claude` e `.githooks`. Dentro do Claude Code, digite `/memory` e confira que
o `CLAUDE.md` do projeto aparece; digite `/` e confira os comandos `/bloco`, `/executar-bloco`, `/tarefa` e `/conferir`.

### Remote Control: acompanhar e responder pelo celular (dec. 558)
Funciona no Pro e no Max. A conexão é só de saída: nenhuma porta nova no servidor nem no firewall. Saia do Claude Code (`/exit`) e
abra a sessão de trabalho no `tmux`:
```bash
tmux new -s app
cd ~/projetos/app
claude --remote-control "App"
```
1. Na primeira vez, confirme **Enable Remote Control**.
2. Dentro do Claude Code, digite `/config` e ligue **Push when actions required** (perguntas e pedidos de permissão) e **Push when
   Claude decides** (por exemplo, tarefa terminada).
3. No celular, instale o app **Claude**, entre com a mesma conta, permita as notificações e toque em **Code**: a sessão "App" aparece
   com um ponto verde. Para abrir pelo QR code, digite `/remote-control` no servidor.
4. Nas configurações da sua conta do Claude (página Account), ligue **Require trusted devices**: só aparelhos verificados veem e
   controlam a sessão, que roda comandos no servidor.

Para sair do `tmux` sem parar o Claude Code: Ctrl+B e depois D; para voltar: `tmux attach -t app`. Se o servidor reiniciar:
`tmux new -s app`, `cd ~/projetos/app` e `claude --continue`; se o Remote Control não voltar sozinho, digite `/remote-control App`.
Se os avisos não chegarem e o `/config` mostrar "No mobile registered", abra o app Claude no celular uma vez.

*Pronto (0.5):* o `/memory` mostra o `CLAUDE.md`, os quatro comandos aparecem e a sessão "App" aparece no app Claude do celular.

## 0.6 Repositório no GitHub
1. No GitHub, crie o repositório **privado** `app`, vazio (sem README).
2. Em **Settings → General → Pull Requests**, deixe marcado só **Allow merge commits** (desmarque squash e rebase) e marque
   **Automatically delete head branches**. Assim todo merge é "merge commit", e o pull request seguinte passa sozinho a apontar para a
   `main` (dec. 552).
3. No servidor, como dev, crie uma chave só para esse repositório:
```bash
ssh-keygen -t ed25519 -C "dev-app-github" -f ~/.ssh/id_ed25519_github
cat ~/.ssh/id_ed25519_github.pub
cat >> ~/.ssh/config <<'EOF'
Host github.com
    IdentityFile ~/.ssh/id_ed25519_github
    IdentitiesOnly yes
EOF
chmod 600 ~/.ssh/config
```
4. No repositório: Settings → Deploy keys → Add deploy key; cole a chave e marque **Allow write access**. Ela só alcança esse
   repositório, não a sua conta inteira.
5. Primeiro envio e trava de push na `main`:
```bash
cd ~/projetos/app
git remote add origin git@github.com:SEU_USUARIO/app.git
git add CLAUDE.md docs prototipos .claude .githooks
git commit -m "Documentação inicial do App"
git push -u origin main
git config core.hooksPath .githooks
git commit --allow-empty -m "teste da trava"
git push origin main
git reset --soft HEAD~1
```
   O segundo `git push` precisa ser recusado ("Push para a main recusado"); o `git reset` desfaz o commit de teste. Daqui em diante,
   tudo entra na `main` por pull request, inclusive os pacotes novos da documentação: peça ao Claude Code o branch e o pull request.
6. **Token do `gh`**, para o Claude Code abrir os pull requests: no GitHub, sua foto → **Settings → Developer settings → Personal
   access tokens → Fine-grained tokens → Generate new token**. Nome `app-dev`; validade de 1 ano (anote a data para renovar);
   **Only select repositories** → `app`; permissões **Pull requests: Read and write**, **Contents: Read-only**, **Actions:
   Read-only** e **Commit statuses: Read-only** (o Metadata vem junto). Copie o token e, no servidor, como dev:
```bash
gh auth login
gh pr list
```
   No `gh auth login`, escolha GitHub.com → SSH → não enviar chave (Skip) → **Paste an authentication token** e cole o token. Ele só
   abre e lê pull requests: o envio do código continua pela chave do passo 3, e o merge é sempre seu.

*Pronto (0.6):* a documentação aparece no GitHub; `gh pr list` responde sem erro; o push de teste na `main` foi recusado.

## Pasta `.claude/` e trava de push (dec. 545 e 552)
O pacote da documentação já traz, prontos:
- `.claude/settings.json`: os **hooks** (ruff a cada arquivo Python editado e testes rápidos ao encerrar a resposta) e as **regras de
  bloqueio**, que valem em qualquer modo do Claude Code: `sudo`, push na `main`, force push, `--no-verify`, `gh pr merge`, `gh api`,
  `gh repo` e mudança na pasta `.githooks/`.
- `.claude/hooks/`: os scripts dos dois hooks. Eles só agem com os containers no ar (a partir da tarefa 1.1); antes disso, saem sem
  fazer nada. Os testes de navegador levam a marca `navegador` no pytest, e o hook roda os demais. O código 2 devolve a falha ao
  Claude, que corrige e segue; se os testes rápidos ficarem lentos com o tempo, o hook passa a rodar só os dos apps alterados.
- `.claude/agents/`: os subagentes `implementador` (uma tarefa até o commit, numa conversa limpa) e `revisor` (confere a
  diferença contra o `CLAUDE.md` e só aponta), dec. 559 e 560.
- `.claude/commands/`: `/bloco`, `/executar-bloco`, `/tarefa` e `/conferir`. Como usar: `docs/plano_construcao.md`, "Como trabalhar com o Claude Code".
- `.githooks/pre-push`: recusa push na `main`; ligado no passo 5 da 0.6.

As regras de bloqueio e o hook são proteções a mais, não as únicas: o Claude Code segue o `CLAUDE.md` e, no modo automático, também
recusa force push e merge sem a aprovação de uma pessoa. Como a conta do GitHub é gratuita, a `main` não tem proteção no
próprio GitHub (dec. 564): por isso, além dessas travas, o CI só publica na homologação o merge de pull request, e o token do `gh`
não consegue fazer merge.

## Fontes
- Hostinger: [chaves SSH no VPS](https://www.hostinger.com/br/support/?p=2003), [Terminal do navegador](https://www.hostinger.com/br/support/?p=1622),
  [console serial do terminal](https://www.hostinger.com/blog/?p=11177) e [painel do VPS](https://www.hostinger.com/support/5726606-how-to-use-vps-dashboard-in-hostinger/)
- [Instalação do Claude Code](https://code.claude.com/docs/en/setup.md) e [Remote Control](https://code.claude.com/docs/en/remote-control.md)
- [Hooks do Claude Code](https://code.claude.com/docs/en/hooks-guide.md), [permissões](https://code.claude.com/docs/en/permissions.md)
  e [comandos personalizados](https://code.claude.com/docs/en/slash-commands)
- [Docker rootless](https://docs.docker.com/engine/security/rootless.md) e [solução de problemas](https://docs.docker.com/engine/security/rootless/troubleshoot.md)
- [GitHub CLI no Ubuntu](https://linuxcapable.com/how-to-install-github-cli-on-ubuntu-linux/) e
  [pull request redirecionado quando o branch de base é apagado](https://github.blog/changelog/2020-05-19-pull-request-retargeting)
