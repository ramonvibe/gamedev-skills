---
name: aim-assist
description: >-
  Projeta e ajusta ajudas de mira e de alvo: fricção (menos sensibilidade perto do
  alvo), arrasto da mira junto com o alvo, desvio do tiro (bullet magnetism), escolha
  de alvo, snap e lunge de ataque corpo a corpo, força por dispositivo e por modo, e
  justiça em PvP e crossplay. Use quando a mira no controle ou no celular parecer
  difícil demais, "grudenta", injusta, roubar o controle ou escolher o alvo errado,
  ou ao decidir quanta ajuda dar a cada dispositivo. Use junto com game-controls.
  Serve para Roblox e outras engines. Não use para dead zones e curvas do stick nem
  para atração do corpo em pulos e bordas (player-movement).
---

# Aim assist

"Aim assist" e "magnetismo" misturam mecanismos diferentes: escolher o alvo, frear a
mira, arrastar a mira, mover o corpo ou desviar o tiro. **Nomeie o efeito exato,
limite-o e deixe o jogador recusá-lo.** Ajuste a mira **sem** ajuda primeiro: a
assistência pode esconder uma curva ruim ou uma dead zone grande.

## Limites e caminho rápido

- Técnicas, escolha de alvo, execução segura e testes: `references/tecnicas.md`.
- Curvas, dead zone e velocidade do stick → `controles-gamepad`. Atração do corpo em
  pulos, bordas e interação → `player-movement`.
- Força da ajuda muda o equilíbrio entre dispositivos. **Em PvP, a decisão é da
  pessoa**; informe o efeito e registre qual ajuda estava ativa.
- Não há magnitudes públicas validadas (cone, força, duração). Os números são do seu
  playtest.

## Sensação → técnicas

| Contexto e sensação | O que cria | O que quebra | Como testar |
|---|---|---|---|
| **PvP com gamepad: justo** | Fricção leve perto do alvo; sem desvio do tiro; força igual por dispositivo dentro do modo; opção de desligar | Desvio de tiro invisível; ajuda maior que o necessário contra mouse em crossplay | Acerto por dispositivo com e sem ajuda; queixas de justiça dos dois lados |
| **PvE e campanha: poder** | Fricção + arrasto moderado; tolerância maior em inimigos fracos | Ajuda que puxa para o alvo errado em grupos | Alvos sobrepostos e aliados entre inimigos |
| **Celular: acessível** | Ajuda mais forte que no gamepad, auto-fire opcional, alvo grande | Ajuda que briga com o arrasto do dedo | Arrastar contra a ajuda: o jogador consegue sair? |
| **Melee e ação: impacto certo** | Escolha de alvo pela intenção (input e câmera), lunge curto com alcance total declarado | Lunge que aumenta o alcance escondido; trocar de alvo no meio do combo | Medir alcance real × alcance de balanceamento |
| **Acessibilidade: inclusão** | Força ajustável por tipo de ajuda (fricção, arrasto, seleção) | "Mais ajuda" como uma escala única | Jogadores com dificuldade motora escolhem combinações diferentes? |

Contexto de evidência:
- Num estudo de FPS com latência (Ivkovic, 2017), aim assist compensou parte da perda
  no targeting e toda no tracking da tarefa testada.
- Um estudo da CHI 2014 achou que técnicas boas no estande de tiro perderam
  desempenho com elementos reais de jogo; desvio do tiro e cursor de área funcionaram
  em mais situações, e algumas técnicas ficaram perceptíveis demais. **Bom resultado
  no laboratório não garante o level.**
- Em crossplay, comunidades comparam técnicas exclusivas de mouse e teclado ao aim
  assist do controle. Paridade de input é questão de justiça, não só de sensação.

## Fluxo

1. Ajuste câmera, curva e aceleração **sem ajuda** (ordem da Insomniac em
   *Resistance 3*: câmera → aceleração → aim assist).
2. Escolha o **efeito** mínimo: fricção primeiro, depois arrasto, por último desvio.
3. Defina **escolha de alvo**: filtros, pontuação, hysteresis e quebra por input forte.
4. **Limite** tudo: distância, ângulo, velocidade, duração; nunca através de parede.
5. **Por dispositivo e modo**, de forma transparente.
6. **Teste** os quatro estados: sem ajuda, só seleção, só movimento, tudo.

## Regras centrais

- **Fricção antes de puxar.** Reduzir a sensibilidade perto do alvo mantém o jogador
  no comando; puxar a câmera tira o controle.
- **Ceda à resistência.** Se o jogador empurra para longe, a ajuda diminui.
- **Linha de visão e caminho:** alvo visível pode ser inalcançável. Nunca puxe através
  de parede.
- **Alvos ambíguos:** se o melhor e o segundo estão próximos e em lados opostos, ajude
  menos.
- **Alcance honesto:** em melee, `alcance do movimento + alcance da hitbox` é o alcance
  real; pare na distância de contato, não no centro do alvo.
- **Autoridade:** em rede, a ajuda afeta input e apresentação; o servidor valida
  distância, oclusão e tempo do acerto.
- **Mouse:** normalmente sem ajuda. Gyro: o especialista em gyro prefere não combinar;
  se combinar, teste se puxa contra a mão.

## Plataforma

Em **Roblox**, leia `references/roblox.md`: não há aim assist nativo documentado;
a ajuda é sua, no cliente, com validação no servidor.

## Armadilhas

- **"A mira gruda em quem passa na frente."** Fricção sem hysteresis ou sem filtro de
  prioridade.
- **"Errei, mas acertou."** Desvio de tiro forte: resultado difícil de explicar.
- **"O jogo puxou para o lado errado."** Escolha de alvo pela câmera quando a intenção
  estava no stick, ou alvos ambíguos.
- **"Não consigo trocar de alvo."** Hysteresis forte demais, sem quebra por input.
- **Mira ruim só aparece sem ajuda.** A ajuda escondeu dead zone ou curva ruins.

## Conclusão

- [ ] Cada ajuda tem nome, efeito, limites e opção de força.
- [ ] Mira testada sem ajuda antes de ligá-la.
- [ ] Nenhuma ajuda atravessa paredes ou aumenta alcance sem declarar.
- [ ] Alvos sobrepostos, móveis e ambíguos testados.
- [ ] Em PvP, ajuda por dispositivo decidida pela pessoa e registrada.
