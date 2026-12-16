---
name: controles-toque
description: >-
  Projeta e ajusta controles de tela de toque pela sensação: stick virtual fixo,
  flutuante ou que segue o dedo, câmera por arrasto, tamanho e posição de botões em
  milímetros, safe areas, oclusão pelos polegares, posse de cada dedo no multitouch,
  tap, hold, swipe, drag e pinch, cancelamento, falta de tato, menos botões
  simultâneos, automação como auto-fire e conforto em sessões longas. Use quando o
  jogo no celular parecer apertado, impreciso, cansativo ou "não obedecer", quando o
  stick ou um botão prender, quando o jogador apertar o botão errado ou ao adaptar um
  jogo de controle para toque. Use junto com game-controls. Serve para Roblox e outras
  engines. Não use para gamepad, mouse, gyro ou aim assist.
---

# Controles de toque

Copiar o gamepad na tela junta três problemas: **o polegar cobre o jogo, não há borda
para sentir e os dois polegares já estão ocupados**. Primeiro reduza e redesenhe as
ações; depois use áreas grandes, posse por ID do dedo, medidas físicas e cancelamento
explícito. Guias de plataforma são ponto de partida; faltam testes de jogos em
landscape.

## Limites e caminho rápido

- Layout, tamanhos, posse multitouch, gestos e testes estão em
  `references/toque-tecnico.md`.
- Ajuda de mira no toque → `aim-assist`; giroscópio → `controles-gyro`; mapeamento,
  latência e reset → `game-controls`.
- Auto-fire e outras automações mudam quem decide e o equilíbrio. Informe; a decisão é
  da pessoa.

## Sensação → técnicas

| Contexto e sensação | O que cria | O que quebra | Como testar |
|---|---|---|---|
| **Casual e plataforma: fluxo** | Menos eixos (*Mikey Shorts* reduziu ao horizontal), fases mais tolerantes, botões grandes e estáveis | Precisão de console num stick virtual | Mortes por fase e olhadas para os polegares |
| **Obby e plataforma 3D: confiança no pulo** | Botão de pulo grande, fixo, ao alcance do polegar direito; resposta no toque com som e vibração | Pulo pequeno no canto; botão que se move; câmera disputando o mesmo polegar | Erros "apertei e não pulou" × "errei o pulo" |
| **Shooter mobile: controle sob pressão** | Câmera por arrasto direto; botão de tiro que também arrasta a mira; auto-fire **opcional**; HUD movível e redimensionável (*Modern Combat 5*) | Stick de câmera com velocidade; terceiro botão contínuo exigindo outro dedo | Linha do tempo da pior luta: quais dedos estão livres? |
| **Top-down e estratégia: direto** | Toque direto no mundo, tap-to-move, pinch para zoom, pan com inércia **só no mapa** | Inércia na mira; tap da UI atravessando para o mundo | Seleção errada e toques que "vazaram" |
| **Simulator e tycoon: confortável** | Hold, auto-repeat ou toggle no lugar de tap rápido constante; pausas | Mash infinito; trocar tap por hold longo (só troca a carga) | Sessão do tamanho real com registro de desconforto |
| **Horror mobile: tensão sem frustração** | Poucos controles visíveis, ação contextual grande, feedback ao redor do dedo | Medo vindo de errar botões pequenos | Queixas de "não consegui" × "fiquei com medo" |

## Regras centrais

- **Reduza ações simultâneas** antes do número de botões. Dois polegares dão dois
  contatos contínuos naturais; uma terceira ação contínua exige gesto, automação,
  gyro ou outro dedo.
- **Stick de movimento:** maior área possível na metade esquerda e base nascendo onde
  o polegar toca (Apple HIG). Diga sempre quando a base nasce, se ela segue o dedo e o
  que acontece na borda.
- **Câmera por arrasto = deslocamento:** `Δgraus = Δmm × graus_por_mm`, **sem dt**,
  parando quando o dedo para. Sem inércia na mira.
- **Medidas físicas:** comece testando uma faixa que inclua **9-10 mm e maiores** para
  ações urgentes (Parhi e colegas: 9,2-9,6 mm com o polegar). Google: pelo menos 48×48
  dp e 8 dp entre alvos; Apple: 44×44 pt para controles frequentes. dp e pt **não**
  garantem milímetros.
- **Posse do dedo:** quem recebeu o down fica com o dedo até o up ou o cancel. Não
  passe do movimento para a câmera no meio do gesto. Cancel nunca dispara ação.
- **Compense a falta de tato:** área de toque maior que o ícone, posição estável,
  pressão visual **ao redor** do dedo, som discreto e vibração diferente para press e
  limites. Permita reduzir ou desligar cada canal.
- **Safe area** afeta posição visual **e** área de toque. Botões críticos longe das
  bordas de gestos do sistema.
- **Personalização:** mover, escalar e mudar opacidade, guardando âncora e distância
  física à borda. Nunca mova um controle durante o gesto.
- **Toda ação por gesto** (swipe, pinch, long press) tem um botão visível equivalente.

## Plataforma

Em **Roblox**, leia `references/roblox.md`: o stick padrão, o botão de pulo, a ligação
de botões ao IAS, as unidades do arrasto e a falta de API de tamanho físico.

## Armadilhas

- **Stick prende ou some.** Posse por índice em vez de ID, ou CANCEL ignorado.
- **Câmera "pula" no começo do arrasto.** O movimento acumulado no slop foi aplicado de
  uma vez.
- **Tap vira drag.** Slop em pixels, que muda com a densidade da tela.
- **Botão errado.** Áreas sobrepostas sem regra, ou oclusão pelo polegar.
- **Swipe do sistema rouba o controle.** Controle crítico na borda.
- **Dor no polegar.** Repetição, alcance extremo ou hold longo. Um teste curto não
  prova segurança.

## Conclusão

- [ ] A pior situação do jogo cabe em dois polegares, ou há automação ou gesto
      explícito para o resto.
- [ ] Stick e câmera têm posse por ID, do down ao up ou cancel.
- [ ] Tamanhos testados em aparelhos pequenos e grandes, em milímetros reais.
- [ ] Safe area, notch, rotação e gestos do sistema testados.
- [ ] Layout ajustável e opções de feedback por canal.
- [ ] Sessão de duração real testada ou listada como pendente.
