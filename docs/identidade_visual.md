# Identidade visual do sistema

O App usa as cores e o logo da **Mandey** (dec. 516), do manual de identidade visual da marca
(`docs/marca/originais/manual_identidade_visual_mandey.pdf`). O tema fica num arquivo só (`docs/marca/tema_mandey.css`), para a
comercialização trocar cores e logos por instalação (tarefa 11.7). Só o **tema claro** por ora.

## 1. Cores da marca (manual)
| Cor | Código | Uso no sistema |
| --- | --- | --- |
| Azul Mandey | `#222F5B` | Menu lateral, ação principal, títulos e links |
| Laranja Mandey | `#EC661C` | Destaque: item ativo do menu, contadores, linha selecionada, ação especial (ex.: Gerar Pix) e cor da Mandey no topo |
| Cinza da marca | `#9D968B` | Só decoração; os fundos e as bordas são tons dele (12% e 25%) |
| Cinza-escuro da marca | `#494949` | Botão neutro (ex.: Pedir liberação) |

Fontes da marca: MADE TOMMY Black (oficial) e Nexa Heavy (elementar), usadas no logo e no material da marca. Nas telas, a fonte é a
**Inter** (livre, feita para textos pequenos e números), hospedada no próprio servidor; para usar as fontes da marca nos títulos,
confirmar antes a licença de uso na web.

## 2. Tema (daisyUI 5)
| Papel | Cor | Texto sobre ela | Contraste |
| --- | --- | --- | --- |
| `base-100` (cartões, formulários, tabelas) | `#FFFFFF` | `#1D2333` | 15,7:1 |
| `base-200` (fundo das telas) | `#F3F2F1` | `#1D2333` | 14,1:1 |
| `base-300` (bordas e divisões) | `#E6E5E2` | — | — |
| `primary` | `#222F5B` | `#FFFFFF` | 12,9:1 |
| `secondary` | `#EC661C` | `#1D2333` | 4,8:1 |
| `accent` | `#9D968B` | `#1D2333` | 5,4:1 |
| `neutral` | `#494949` | `#FFFFFF` | 9,0:1 |
| `info` | `#0369A1` | `#FFFFFF` | 5,9:1 |
| `success` | `#15803D` | `#FFFFFF` | 5,0:1 |
| `warning` | `#FACC15` | `#422006` | 9,5:1 |
| `error` | `#C62828` | `#FFFFFF` | 5,6:1 |

Cantos discretos (0,375 a 0,5 rem), borda de 1 px, sem sombra nem textura. Contraste mínimo de 4,5:1 para texto (WCAG AA).

## 3. Regras de uso
1. **Laranja é destaque, nunca situação:** não marca erro, aviso nem situação; não vai em texto pequeno sobre branco (3,2:1) e
   não leva texto branco por cima (3,2:1); o texto sobre laranja é o escuro.
2. **Situações** (`docs/estados.md`) em badge sólido, pela cor do sentido, sempre com o nome escrito:
   | Sentido | Cor | Exemplos |
   | --- | --- | --- |
   | Início | cinza claro (`badge-ghost`) | Rascunho, Aberto |
   | Esperando alguém | `warning` | Aguardando aprovação, Aguardando estoque, Pendente, Parcial |
   | Em andamento | `info` | Aprovado, Em separação, Em rota, Enviando |
   | Concluído | `success` | Faturado, Quitado, Autorizada, Entregue |
   | Encerrado sem sucesso | `error` | Cancelado, Rejeitada, Vencido, Bloqueado |
3. **Alertas na tela** (bloqueio que explica, erro, informação): fundo claro da cor (20%), borda da cor e texto escuro; o
   **toast** de sucesso é verde sólido.
4. **Marcador do pedido** (dec. 512): etiqueta neutra com a bolinha da cor escolhida no cadastro, para não parecer situação.
5. **Texto secundário** com no mínimo 70% de opacidade (5,8:1); com 60% fica abaixo de 4,5:1.
6. **Números** com algarismos de largura igual (`tabular-nums`) e alinhados à direita; valores no formato R$ 1.234,56.
7. **Cor de cada empresa** (dec. 442): bolinha e faixa no topo; a da Mandey é o laranja da marca, e as outras têm cores diferentes
   entre si.

## 4. Logos e ícones (`docs/marca/`)
| Arquivo | Onde |
| --- | --- |
| `mandey_logo.png` | Login e fundos claros (colorido, fundo transparente, sem o nome "Distribuidora e Logística", dec. 518) |
| `mandey_logo_branco.png` | Menu lateral azul e fundos laranja (versão branca do manual, também sem o nome) |
| `mandey_simbolo.png`, `mandey_simbolo_branco.png` | Espaços pequenos (avião com rastro) |
| `favicon.ico`, `favicon-32.png` | Aba do navegador |
| `apple-touch-icon.png`, `icone-192.png`, `icone-512.png` | Ícone da página instalável no celular (PWA) |

Impressos (orçamento, pedido, documento gerencial, romaneio) levam o **logo da empresa do documento**, do cadastro da empresa
(`11_configuracoes.md`); sem logo, o nome fantasia. Os arquivos recebidos, com o nome abaixo da marca, ficam em
`docs/marca/originais/`.

## 5. Tela de exemplo (aprovada, dec. 517)
`docs/marca/exemplo_tela_pedido.html` (abre no navegador, sem internet) e `exemplo_tela_pedido.png`: pedido com menu, empresa ativa,
bloqueio que explica, itens com estoque e margem, painel do cliente, situações e rodapé fixo de totais e atalhos. É a referência do
protótipo (tarefa 0.15) e do layout base (tarefa 1.8); os dados são fictícios.
