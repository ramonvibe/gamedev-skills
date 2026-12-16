# Top-down e isométrica: técnicas

Recomendações de design, com as fontes citadas no texto. Confirme com playtests.

**Sumário:** custos · top-down · isométrica · testes

## Custos

| Vista | Fase e arte | Combate e UI |
|---|---|---|
| **Top-down** | Remova tetos e deixe a planta clara | Ameaças ao redor são claras, mas alturas não. Use sinais no chão, marcadores e áreas de seleção |
| **Isométrica** | Paredes e alturas escondem; uma vista fixa limita os ângulos da arte | Deixe clara a altura ou célula escolhida. Use contorno e marcador |

## Top-down

- Use zoom em direção ao cursor só se ajudar. Guarde o ponto no chão sob o cursor e
  mantenha-o no lugar.
- Ajuste a velocidade ao zoom e limite a câmera à fase. Ofereça uma alternativa a mover
  pela borda da tela, com opção de desligar. Salve as posições úteis.
- Em jogos com andares, seleção e mira precisam definir andar, altura e objeto oculto.
- A pesquisa encontrou poucas fontes fortes para RTS, ARPG e andares. Confirme com
  playtests.

## Isométrica

Em uma vista oblíqua ortográfica, com pitch `p` abaixo do horizonte, distâncias no chão
na direção da profundidade são multiplicadas por `sin(p)`, e as alturas, por `cos(p)`.

- A isométrica verdadeira usa `atan(1/√2)`, cerca de 35,264°.
- A grade 2:1, com 45° de yaw, usa 30° e é **dimétrica**. Na perspectiva, o tamanho muda
  com a profundidade.
- **Esconda só o que cobre algo importante.** Um experimento de *Hellenica* agrupa tiles
  e esconde os que cobrem personagens ou tiles interativos. O custo cresce com os grupos,
  e o autor não mediu o resultado.
- Em outro protótipo, um furo circular que apagava a parede deixou difícil entender onde
  ela estava. Transparência, contorno ou paredes inclinadas são opções.
- O contorno mostra a unidade, mas pode esconder distância, altura e área de movimento.
  Se a altura dificulta a mira, teste mira automática, marcadores ou fases mais planas.

## Testes

- Teste altura, cursor e cobertura na isométrica; andar e seleção na top-down.
- Teste o zoom máximo e mínimo na menor tela, com a maior multidão.
- Gire a câmera, se houver rotação, e confira se o jogador ainda sabe onde está o norte
  do grid.
