# Levantamento 20 — Identidade visual da Mandey no sistema (2026-11-23)

Pedido do dono: manter o visual do sistema já pensando nas cores da marca da Mandey. Recebidos o logo e o símbolo em PNG (fundo
transparente) e o manual de identidade visual (18 páginas), guardados em `docs/marca/originais/`.
Situação: **respondido em 2026-11-23** — tema aprovado como está (517), logo sem o nome abaixo da marca (518) e menu lateral
recolhível (522).

## O que o manual traz
- **Versões do logo:** colorido, branco (sobre azul e sobre laranja), laranja, azul, versão alternativa sem o avião no "A", selo
  circular, símbolo (avião com rastro) colorido, laranja, azul e branco, e padronagens para fundo azul e laranja.
- **Cores:** azul `#222F5B`, laranja `#EC661C`, cinza `#9D968B` e cinza-escuro `#494949`.
- **Fontes:** MADE TOMMY Black (oficial) e Nexa Heavy (elementar).

## Feito
- **Tema do daisyUI** com as cores da marca (`docs/marca/tema_mandey.css`) e as regras de uso (`docs/identidade_visual.md`): azul
  no menu e na ação principal; laranja só para destaque; situações e avisos em cores próprias (verde, amarelo, vermelho e azul-claro),
  para não confundir com o laranja; contraste conferido (texto com no mínimo 4,5:1).
- **Logos para o sistema** (`docs/marca/`): recortados, versão branca (a do manual para fundo azul), favicon e ícones do celular.
- **Tela de exemplo** do pedido (`docs/marca/exemplo_tela_pedido.html` e `.png`), no formato dos protótipos (dec. 282).
- **Feito sem objeção:** fonte **Inter** nas telas (as da marca ficam no logo; nas telas, só com licença para web); só o **tema
  claro**; impressos com o logo da empresa do documento, como já previsto no cadastro da empresa (`11_configuracoes.md`).

## Decisões
| Nº | Assunto | Resposta | Onde ficou |
| --- | --- | --- | --- |
| 516 | Visual do sistema | Cores e logo da Mandey, pelo manual de identidade visual; tema num arquivo só, trocável na comercialização | `arquitetura.md`, `CLAUDE.md`, `plano_construcao.md` |
| 517 | Tema da tela de exemplo | Aprovado como está: menu azul com o logo branco, laranja só nos destaques, situações em cores próprias e fonte Inter | `identidade_visual.md`, `plano_construcao.md` |
| 522 | Formato do menu | Menu lateral recolhível como padrão, com ícone e texto; gaveta no tablet e no celular | `arquitetura.md`, `11_configuracoes.md`, `plano_construcao.md` |
| 518 | Nome abaixo da marca | No sistema, a marca sai sem "Distribuidora e Logística"; os arquivos recebidos ficam guardados como vieram | `identidade_visual.md`, `plano_construcao.md` |

## Respostas (2026-11-23)
- **517:** pode ficar como está.
- **522:** sim (menu lateral recolhível, com ícone e texto).
- **Pedido do dono (518):** na marca Mandey, retirar o nome abaixo, "Distribuidora e Logística". Logo colorido e branco refeitos
  sem o nome, e a tela de exemplo atualizada.

## Menu: lateral ou superior (pergunta do dono, 2026-11-23)
Pela usabilidade, o menu lateral é melhor num App: cabe muitos módulos e telas em lista vertical, preserva a altura da tela para
tabelas e formulários (nos monitores largos falta altura, não largura) e deixa espaço para favoritos, recentes, busca e contadores. O
menu superior serve para poucos itens; com muitos, vira menus suspensos de vários níveis. Ícone sozinho confunde módulos parecidos:
o texto fica sempre, e o modo só com ícones é o menu recolhido.

**522.** Menu lateral recolhível como padrão, com ícone e texto? Recomendado.

## Perguntas feitas (517)

**517.** **Tema da tela de exemplo:** menu lateral azul com o logo branco, fundo cinza-claro quente, ação principal em azul, laranja
só nos destaques e situações em cores próprias, com a fonte Inter (`docs/marca/exemplo_tela_pedido.png`). Aprova assim ou quer
ajustes (por exemplo, menu claro, mais laranja ou as fontes da marca nos títulos)?
