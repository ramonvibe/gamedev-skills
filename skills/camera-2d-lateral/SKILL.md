---
name: camera-2d-lateral
description: >-
  Projeta câmeras 2D laterais e 2.5D pelo gênero e pela sensação: plataforma de
  precisão, metroidvania, runner e co-op em tela compartilhada ou dividida. Cobre
  dead zone, look-ahead em tempo de reação, ajuste ao pousar, regiões e limites,
  revelação, salas de chefe, pixel art sem tremor e regras de grupo. Use ao criar a
  câmera de um jogo lateral, quando o jogador morre por "não ver", a câmera treme ao
  virar ou pular, o grupo sai da tela ou a fase precisa revelar e esconder áreas. Use
  junto com camera-base. Serve para Roblox e outras engines. Não use para câmera 3D
  livre, top-down, física do pulo ou cutscenes.
---

# Câmera 2D lateral

Em 2D, a câmera é ferramenta de **tempo de reação** e de **revelação**, e nasce junto
com o level design. Para suavização, conforto e diagnóstico, use `camera-base`. As
técnicas detalhadas estão em `references/tecnicas-laterais.md`.

## Limites e caminho rápido

- **Calcule o look-ahead em tempo, não em pixels:**
  `tempo_de_reacao = distancia_visivel_a_frente / velocidade`.
- **A regra de grupo é regra de jogo.** Quem a câmera segue em co-op decide o ritmo
  social. Informe o efeito. A decisão é da pessoa.

## Sensação → técnicas

| Gênero e sensação | Técnica central | O que quebra | Como testar |
|---|---|---|---|
| **Precisão:** "eu errei" | Mostre o desafio inteiro antes do primeiro input, com sala fixa ou região travada. Não mova a câmera durante um salto difícil | Look-ahead e suavização que mexem no salto; respawn com câmera longa | Tempo entre respawn e primeiro input; mortes por "não vi" |
| **Metroidvania:** descoberta | Seguir com regiões que travam bordas para esconder segredos ou mostrar portas trancadas; leve zoom out ao entrar em áreas grandes; trava ou zoom em salas de chefe | Borda que esconde uma ameaça imprevisível | Segredos achados, ameaças "invisíveis" e mortes ao entrar |
| **Runner:** velocidade | Personagem na borda de trás e espaço à frente; tempo de reação acima do alvo; parallax lento no fundo | Zoom out que deixa tudo mais lento | Mortes por obstáculo novo e "não deu tempo" |
| **Co-op:** cooperação | Regra clara de quem manda: média, líder, mais avançado, bolha, teleporte ou divisão | Média que salta quando alguém morre; favorecer um jogador sem aviso | Quem fica de fora, mortes fora da tela e reclamações de justiça |

**Evidência de desenvolvedores:**
- **Runner:** em *Canabalt*, Adam Saltsman usou uma tela de 480×160, com o corredor no
  extremo esquerdo. A 800 px/s, isso dá cerca de 0,6 s para reagir, acima dos 0,3 s que
  ele estima para reflexos a eventos inesperados. Afastar a câmera mostra mais mundo, mas
  faz tudo parecer mais lento. A queda máxima entre telhados era a altura da tela, e o
  parallax usava fatores pequenos para os prédios não passarem rápido demais. São números
  de um jogo, não metas.
- **Co-op:** em *It Takes Two*, com tela dividida, a Hazelight também dividiu o áudio em
  duas metades, e tudo é renderizado duas vezes. A Nintendo preferiu uma tela única ao
  split em *Super Mario 3D World* e vetou certas câmeras por causa do multiplayer.
- **Composição:** em *Inside*, saber onde a câmera estaria a cada momento permitiu
  ajustar a luz com precisão.
- **Base fraca:** não há fontes primárias sobre a câmera de *Celeste*, *Hollow Knight* ou
  *Ori*. As regras de precisão e metroidvania são inferências.

## Fluxo

1. **Escolha o gênero** e escreva a sensação e o que a quebraria.
2. **Defina o orçamento de reação** pela velocidade máxima de cada trecho.
3. **Monte dead zone, look-ahead, ajuste ao pousar e regiões** com
   `references/tecnicas-laterais.md`.
4. **Desenhe as regiões junto com a fase:** o que revelar, o que esconder e onde travar.
5. **Teste:** velocidade máxima, inversão, queda longa, elevadores, respawn e, em co-op,
   separar, matar e teleportar jogadores.

## Plataforma

Em **Roblox**, leia `references/roblox.md` antes de escrever código: o movimento padrão
segue a câmera, e a projeção ortográfica não funciona em jogos publicados. Em outra
engine, confira pixel snapping, projeção e como prender personagens ao plano.

## Armadilhas

- **A câmera treme ao virar.** O look-ahead troca de lado sem histerese. Use limites
  diferentes para entrar e sair.
- **A câmera sobe e desce a cada pulo.** Falta o ajuste ao pousar.
- **Pixel art tremula.** A câmera foi arredondada, mas os sprites não. Arredonde a saída
  final, não a simulação.
- **O jogador morre ao entrar em uma sala.** A região trava a borda antes de mostrar a
  ameaça. Mostre a ameaça ou dê tempo.

## Conclusão

- [ ] Gênero, sensação e orçamento de reação estão escritos.
- [ ] Look-ahead e dead zone têm histerese e foram testados na velocidade máxima.
- [ ] Regiões têm entrada, saída, prioridade e restauração após respawn.
- [ ] A regra de grupo está escrita e foi aprovada.
- [ ] A sensação foi testada com pessoas, ou o teste ficou pendente.
