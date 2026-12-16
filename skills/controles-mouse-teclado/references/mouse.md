# Mouse: fórmulas, zoom, smoothing e testes

Use ao implementar a câmera por mouse, definir sensibilidade, converter zoom ou
diagnosticar mira que muda com FPS.

**Sumário:** raw input · equação · por que não usar dt · perdas comuns · smoothing e
aceleração · conversão de zoom · sintomas · testes

## Raw input

- No Windows, `WM_MOUSEMOVE` inclui a aceleração do sistema e depende da resolução:
  serve para cursor, não para câmera em primeira pessoa. `WM_INPUT` (raw input) lê o
  HID sem essa aceleração. O movimento pode ser relativo ou absoluto: confira as flags.
- Raw input não remove filtros do sensor, do firmware, do driver ou do jogo, nem o
  atraso do loop.

## Equação

- `Δyaw = Σcounts_x × graus_por_count × multiplicador_contextual`; pitch com escala e
  sinal próprios.
- `cm/360 = (360 / graus_por_count) / CPI × 2,54`. Exemplo: 800 CPI e 0,04°/count →
  28,6 cm/360. Confira o CPI movendo o mouse por uma distância conhecida.
- `°/mm = 36 / (cm/360)`.
- eDPI (CPI × sensibilidade) só compara configurações no **mesmo jogo**; cm/360
  compara distância física, mas não FOV nem tracking percebido.

## Por que não usar dt

| Dado | Natureza | Conversão |
|---|---|---|
| Delta do mouse | Deslocamento (counts) | × °/count, **sem dt** |
| Stick | Fração que comanda velocidade | × °/s × dt |
| Gyro | Velocidade angular | × sensibilidade × dt da amostra |
| Toque relativo | Pixels deslocados | → mm → graus, sem dt |
| Mouse entregue como **px/s** pela API | Velocidade | × dt **uma vez**, para voltar a deslocamento |

Um multiplicador como "× 60" só esconde o erro a 60 fps. Pode-se converter
`counts/dt` em velocidade para calcular aceleração; depois, `velocidade × dt` volta a
ser deslocamento. O erro é aplicar o segundo `dt` sem a divisão.

## Perdas comuns

- Usar só o último evento do frame.
- Arredondar cada evento.
- Ler o mesmo movimento por raw input e pela API de cursor.
- Aplicar o delta de recentralização ao prender ou soltar o cursor.
- Limite de velocidade descarta movimento e altera cm/360: só se for intencional.

## Smoothing e aceleração

- Média móvel de `N` amostras: atraso de `(N-1)/2` amostras. Exponencial de primeira
  ordem: atraso de cerca de `tau` em velocidade constante. Use tempo, preserve o
  deslocamento total e ofereça desligar.
- Aceleração muda o ganho com a velocidade da mão. Calcule com timestamps reais e teste
  vários polling rates; dividir por timestamps quantizados cria picos. Aceleração por
  frame muda com FPS.

## Conversão de zoom

Para FOV de hip-fire `H` e de zoom `Z` no **mesmo eixo**, `s = sens_zoom / sens_hip`:

| Objetivo | Razão `s` | Preserva | Perde |
|---|---|---|---|
| Mesma distância para girar | `1` | cm/360 | Velocidade aparente no zoom |
| Focal length / 0% | `tan(Z/2)/tan(H/2)` | Velocidade **perto do centro** | cm/360 e flicks longe |
| Match em fração `d` da meia-tela | `atan(d·tan(Z/2))/atan(d·tan(H/2))` | Distância da mão até o ponto escolhido | Outros pontos e 360° |
| Borda (`d=1`) | `Z/H` | Distância até a borda | Centro |
| Multiplicador livre | Valor do jogador | Preferência | Sem garantia geométrica |

| FOV horizontal, hip → zoom | 360° | 0% | 50% | 100% |
|---|---|---|---|---|
| 90° → 60° | 1 | 0,577 | 0,606 | 0,667 |
| 90° → 30° | 1 | 0,268 | 0,287 | 0,333 |
| 90° → 15° | 1 | 0,132 | 0,142 | 0,167 |

- Supõe perspectiva retilínea, mesmo eixo e mesma unidade. FOV vertical e horizontal
  não são intercambiáveis: `tan(FOVh/2) = A·tan(FOVv/2)`, com aspect ratio `A`. A
  conversão 0% dá o mesmo resultado nos dois eixos; com `d>0`, depende do eixo.
- Recalcule a partir do **FOV renderizado atual** durante a transição. Se a arma
  amplia só parte da tela, escolha entre FOV principal e da mira e explique.
- Exemplo histórico (*Rainbow Six Siege*, 2019): FOV da mira e modificador de
  sensibilidade eram valores diferentes; hip-fire usava delta × unidade × slider, sem
  `dt`. Não representa a versão atual.
- Não há comparação revisada por pares dos métodos de zoom.

## Sintomas

| Sintoma | Causa provável | Teste |
|---|---|---|
| Mouse muda com FPS | `dt` duplicado, smoothing por frame, eventos perdidos | Mesma sequência temporal de counts a 30/60/120/240 fps |
| Mouse lento perde precisão | Arredondamento, limiar, só o último evento | Enviar poucos counts por vez; conferir total e resto |
| Zoom muda demais | Objetivo indefinido, eixos diferentes, transição | Medir cm/360 e distância até um ponto, fixando eixo e FOV |

Trocar CPI **deve** mudar os counts; isso não prova bug.

## Testes

- Sem smoothing, o total de graus coincide nos vários FPS dentro da tolerância
  numérica. Com smoothing, compare depois que o buffer termina.
- Mudar polling muda a amostragem: compare uma **trajetória física idêntica**, não a
  mesma lista de counts.
- Jogadores: tarefa de targeting e de tracking, preferência separada de desempenho.
  Boudaoud e colegas não avaliaram giros de 180°, iniciantes nem pouco espaço de mesa.
