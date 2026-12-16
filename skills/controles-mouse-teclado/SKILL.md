---
name: controles-mouse-teclado
description: >-
  Ajusta mouse e teclado pela sensação: sensibilidade em cm/360 e graus por count,
  raw input, por que não multiplicar o mouse por delta time, smoothing, aceleração,
  conversão de sensibilidade no zoom e ADS, teclas opostas (SOCD), diagonais WASD,
  rollover e bindings de teclado. Use quando a mira mudar com o FPS, parecer
  escorregadia, atrasada ou imprecisa, quando o zoom mudar demais a sensibilidade,
  quando strafes opostos se anularem de um jeito estranho ou ao criar as opções de
  mouse. Use junto com game-controls. Serve para Roblox e outras engines. Não use
  para gamepad, toque, gyro ou aim assist.
---

# Mouse e teclado

Mouse relativo já entrega **deslocamento**. Some todos os counts e converta direto em
ângulo, **sem multiplicar por `dt`**: com `counts × k × dt`, a mesma passada gira cerca
de 4 vezes mais a 30 fps do que a 120 fps. Guarde a sensibilidade em graus por count e
mostre cm/360.

## Limites e caminho rápido

- Fórmulas de sensibilidade, zoom, smoothing e aceleração estão em
  `references/mouse.md`.
- Gamepad → `controles-gamepad`; ajuda de mira → `aim-assist`; mapeamento, latência e
  reset → `game-controls`.
- **Exceção importante:** algumas APIs entregam o mouse como **velocidade** (px/s), não
  deslocamento. Aí multiplique por `dt` **uma vez**. No Roblox, o IAS faz isso; leia
  `references/roblox.md`.

## Sensação → técnicas

| Contexto e sensação | O que cria | O que quebra | Como testar |
|---|---|---|---|
| **FPS competitivo: preciso e honesto** | Raw input, ganho constante, cm/360 visível, valores finos digitáveis, smoothing desligado por padrão | Aceleração do sistema na câmera, `dt` no delta, smoothing escondido, só o último evento do frame | Replay da mesma trajetória a 30/60/120/240 fps: mesmo total de graus |
| **Mira com zoom: continuidade** | Regra de conversão escolhida e documentada (360°, 0% ou match de tela), recalculada pelo FOV **atual** durante a transição | Trocar a sensibilidade no primeiro frame e o FOV ao longo da animação | Medir cm/360 e distância da mão até um ponto, durante e depois da transição |
| **Exploração e 3ª pessoa: conforto** | Sensibilidade moderada, inversão por eixo, smoothing opcional e curto | Sensibilidade que muda com o FPS | Percurso com curvas; queixas de enjoo |
| **Estratégia, UI e cursor: velocidade de cursor** | Cursor do sistema (com a aceleração do usuário) para UI absoluta | Ler o mesmo movimento pelo cursor **e** pelo raw input | Mover o cursor e girar a câmera em sequência |
| **Horror: interação física lenta** | Arrastar portas e alavancas com o mouse (*Amnesia*) transforma ações comuns em tempo exposto | Mesma interação no gamepad sem ajuste | A ação leva tempo parecido nos dois dispositivos? |
| **Movimento WASD: justo** | Diagonal limitada a 1; política SOCD explícita e registrada | W+D mais rápido; duas camadas (teclado, remapper, jogo) com regras diferentes | Velocidade em 8 direções; D→A+D→A e A→A+D→D |

## Regras centrais

- **Some todos os eventos** do frame. Polling de 1000 Hz dá cerca de 16-17 amostras por
  frame a 60 fps; usar só a última perde o resto.
- **Acumule frações** em float ou guarde o resto; arredondar cada evento apaga
  movimentos lentos.
- **Smoothing troca ruído por atraso.** Média de `N` amostras atrasa `(N-1)/2`
  amostras. Use tempo, não frames, e ofereça desligar.
- **Aceleração** faz a mesma distância gerar ângulos diferentes. Se existir: tempo
  real dos eventos, opção de desligar, curva informada e ganho limitado. Não há estudo
  em FPS que a apoie; o ganho de 3,3% de Casiez (2008) é de pointing 2D.
- **Sensibilidade:** não há valor universal. Em 15 jogadores experientes de FPS
  (Boudaoud e colegas, 2022), o tempo não diferiu entre 80 e 20 cm/360, muitos
  preferiram ~30 cm/360 e muitos foram melhores num ajuste testado do que no próprio.
  Ofereça faixa larga e passos finos.
- **Zoom:** nenhuma conversão preserva 360°, tracking no centro e todos os flicks ao
  mesmo tempo. Escolha, documente e deixe ajustar por zoom.
- **Teclado:** limite a diagonal a 1 só se passar de 1; escolha SOCD por justiça e
  regras competitivas; mostre a letra do **layout** do jogador; ofereça remapping.
- Prender e soltar o cursor gera um delta artificial de recentralização: descarte só
  esse.

## Plataforma

Em **Roblox**, leia `references/roblox.md`: `MouseDelta` no IAS é **velocidade**, e
`GetMouseDelta` é deslocamento que já inclui a sensibilidade do jogador.

## Armadilhas

- **Mira muda com o FPS.** `dt` aplicado a deslocamento, smoothing por frame ou
  aceleração por frame.
- **Movimento lento perde precisão.** Arredondamento por evento ou só o último evento.
- **Zoom "rápido demais".** Sensibilidade sem regra de conversão, ou FOV de eixos
  diferentes.
- **Strafe trava.** SOCD neutral sem o jogador saber, ou teclado sem rollover para a
  combinação.
- **Câmera pula ao clicar na janela.** Delta de recentralização aplicado.

## Conclusão

- [ ] Delta somado, convertido em graus sem `dt` (ou com `dt` uma vez, se a API der
      velocidade).
- [ ] Mesmo gesto gira o mesmo ângulo a 30, 60, 120 e 240 fps.
- [ ] cm/360 visível; valores finos digitáveis; inversão por eixo.
- [ ] Regra de zoom escolhida e aplicada durante a transição.
- [ ] Diagonal e SOCD testadas; letras do layout corretas.
