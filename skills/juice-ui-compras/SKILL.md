---
name: juice-ui-compras
description: >-
  Ajusta o feedback de botões, menus, compras, erros e notificações para passar
  clareza e confiança. Cobre estados de botão, resposta imediata, confirmação de
  compra, preço visível, mensagens de erro, prioridade de notificações, animações de
  menu que não atrasam quem já sabe navegar e riscos de flash. Use quando a UI parece
  morta ou lenta, compras acidentais acontecem, o jogador não entende um erro,
  notificações atrapalham ou a loja pressiona o jogador. Use junto com game-juice.
  Serve para Roblox e outras engines. Não use para layout completo de UI, preços ou
  economia.
---

# Juice de UI e compras

Em UI, o juice é sobretudo **confirmação e estado claro**. A evidência mais dura vem do
lado negativo: em 2023, a FTC obrigou a Epic a pagar 245 milhões de dólares em reembolsos por uma
configuração de botões "contraintuitiva, inconsistente e confusa", que gerava cobranças
com um só botão, até ao sair do modo de espera ou em telas de carregamento. **Ações
pagas e irreversíveis precisam de atrito, não de fluidez.** Para técnicas gerais, use
`game-juice`.

## Limites e caminho rápido

- Preço, fluxo de compra e textos da loja são decisões da pessoa. Avise quando algo
  pode virar compra acidental ou pressão.
- Não há estudos de juice de UI em jogos. As técnicas abaixo são inferência, salvo onde
  há fonte.

## Sensação → técnicas

| Elemento e sensação | O que cria | O que quebra |
|---|---|---|
| **Botão:** controle | Estados distintos de foco, pressão e soltura; resposta no mesmo frame; clique curto; botão desabilitado explica o motivo | Botão cinza sem explicação; som alto repetido |
| **Compra:** confiança | Separar **escolher** de **confirmar**, com segundo passo ou segurar para confirmar; preço real visível; festa **só depois** da confirmação | Reaproveitar o botão de "continuar" para "comprar"; celebrar antes de confirmar |
| **Erro:** não culpar | Sinal no lugar certo, com texto dizendo o que fazer; som de erro suave e diferente | Som punitivo alto; erro sem explicação |
| **Notificação:** atenção sem interromper | Prioridade em camadas: aviso discreto, selo, janela que bloqueia só o essencial; agrupar sequências | Modal para tudo; ofertas com timer para crianças |
| **Menu:** calma | Transições que podem ser puladas ou aceleradas | Animação que bloqueia quem navega rápido |

**Tempos** (Nielsen, conhecimento anterior da pesquisa, não reconferido): cerca de 0,1 s
parece instantâneo; cerca de 1 s mantém o fluxo do pensamento. Acima disso, mostre
progresso.

**Regras de reguladores:** a ACM e as autoridades europeias de consumo pedem preço em
moeda real visível e criticam pacotes de moeda que nunca batem com os preços e deixam
saldo sobrando. A XAG 118 pede testar **todo** jogo contra flashes que possam causar
convulsões, mesmo sem flash intencional.

## Como testar

1. **Compra acidental:** jogadores apertando rápido em sequência, inclusive vindo de
   carregamento ou espera, conseguem comprar sem querer?
2. Tempo para tarefas frequentes de menu, com e sem animações.
3. **Erro:** o jogador entende o que fazer sem ajuda?
4. Flashes de UI avaliados na imagem final, com as regras de conforto da `game-juice`.

## Plataforma

Em **Roblox**, leia `references/roblox.md` antes de montar uma loja.

## Armadilhas

- **Compras sem querer.** O botão de comprar fica onde estava outro botão. Mude a
  posição e exija confirmação.
- **Menu lento para veteranos.** Animações sem atalho. Deixe pular.
- **Notificações ignoradas.** Tudo usa o mesmo nível. Reserve o modal.

## Conclusão

- [ ] Todo botão responde no mesmo frame e tem estados distintos.
- [ ] Compras exigem confirmação explícita, com preço visível, e a festa vem depois.
- [ ] Erros dizem o que fazer.
- [ ] Notificações têm prioridade e não pressionam crianças.
- [ ] O teste de compra acidental foi feito ou listado como pendente.
