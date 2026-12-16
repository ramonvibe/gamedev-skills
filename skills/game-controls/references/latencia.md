# Latência do input até a tela

Use ao investigar atraso, decidir o que mostrar no frame do input ou medir a
responsividade.

**Sumário:** cadeia · ordens de grandeza · estudos por tarefa · jitter · amostragem ·
o que reduzir primeiro · feedback que esconde e o que não esconde · protocolo de
medição · lacunas

Latência é uma **distribuição** ao longo de toda a cadeia. Perceber, preferir e jogar
pior são medidas diferentes, e não há limiar único.

## Cadeia

A NVIDIA (2020) separa periférico, jogo, render, display e sistema (end-to-end). As
etapas incluem debounce do botão, poll USB, amostragem pelo jogo, simulação, envio ao
render, **fila de render**, GPU, composição, scanout (V-sync pode segurar o flip),
processamento do display e resposta do pixel.

- Latência ≈ frames no pipeline × duração do frame. Passar de 60 para 30 fps amplia
  **todas** as etapas contadas em frames (Mick West, 2008).
- Custam cerca de um frame cada: renderizar antes da lógica, tratar eventos depois da
  física, atualizar posição antes da velocidade, impulso controlado pela animação.
  Correção: ler o input mais tarde, processá-lo no mesmo frame e pôr o impulso no
  **primeiro frame** da animação.
- Quando a GPU limita, a CPU se adianta e a fila cresce. FPS e latência não variam na
  mesma proporção.
- **Frame generation** suaviza a imagem, mas frames gerados não criam novas amostras de
  input nem simulação. Numa medição de Cyberpunk 2077 (RTX 5070, uma configuração), a
  PC latency foi 35,0 ms sem frame generation e 46,6 a 53,2 ms com ela. Compare
  latência, não só FPS exibido.

## Ordens de grandeza

Não some os máximos como um orçamento único: épocas e métodos diferem.

| Parte | Valor e contexto |
|---|---|
| Press de botão USB | **23-70 ms** estimados do contato ao buffer, conforme usuário, botão e contexto (Wimmer e colegas, 2019, 36 dispositivos). A maioria das distribuições tinha **mais de um pico** |
| Pipeline do jogo | 3 frames = 50 ms a 60 fps ou 100 ms a 30 fps |
| Seis sistemas típicos | Média 55,5 ms (SD 17,3) num jogo web de estudo |
| Sistemas variados até 2017 | 23-243 ms de latência local (amostra não representativa) |
| Medições de 2008 | Jogos a 60 fps: 3-4 frames de 1/60 s; a 30 fps: 6 a 10 (histórico) |

## Estudos por tarefa

| Estudo | Resultado | O que não mostra |
|---|---|---|
| Deber 2015, toque | Diferença notada: arrastar 11 ms direto / 55 ms indireto; tap 69 / 96 ms | Limite de desempenho |
| Jota 2013, arrasto direto | Throughput caiu com a latência; só 1 e 10 ms não diferiram | Equivalência |
| Raaen e colegas, botão → visual | Mediana de detecção 51-90 ms; os mais sensíveis, 26-40 ms | Jogo sob pressão |
| Liu 2021, CS:GO, 68 jogadores | Cortar 100 ms **locais** deu +6% de precisão; 100 ms de **rede**, +2% | Regra geral "local vale o dobro" |
| Liu e Claypool 2022, navegação | Sem compensação, local e rede não diferiram | Contradiz o "2×" universal |
| Seleção 2021 | Thumbstick levou cerca do **dobro** do tempo do mouse com o mesmo atraso | Sensação |
| Long e Gutwin 2019 | Toque resistiu em alvos parados e piorou muito em alvos móveis | Que toque seja "melhor" |
| Spjut 2021, 8 pessoas | Mediana do tempo caiu 182 ms com menos latência; só 3 de 8 melhoraram individualmente | Generalizar 182 ms |
| Ivkovic 2017, FPS | Piora substancial já com 41 ms; aim assist compensou parte | Limiar universal |

- **Não perceber um atraso não prova ausência de efeito no desempenho** (Eg e colegas,
  2018). Habilidade autodeclarada não previu o desempenho nesse estudo.
- **Por que não há limiar único:** arrasto direto mostra a distância dedo-objeto o
  tempo todo; tracking corrige com informação velha; alvos rápidos ampliam o erro
  (**erro ≈ velocidade relativa × latência**: um alvo a 60°/s anda 3° em 50 ms);
  dispositivo, habilidade e base mudam o resultado.
- Latência ou refresh rate? Os estudos discordam; trate como dependente da tarefa.

## Jitter

- FPS com 50 ou 150 ms e ±50 ms: a base prejudicou; a variação não teve efeito
  principal significativo (Schmid e colegas, 2023).
- 264 participantes: **trocar** o nível de latência prejudicou o flow. Os autores
  recomendam estabilidade, mesmo com algum atraso extra.
- Num platformer, atraso constante até 300 ms não afetou a experiência relatada, mas
  jitter em torno de 200 ms dificultou o aprendizado (Normoyle, 2014). Conflita com os
  estudos de FPS; tarefa e distribuição diferem.
- Registre amplitude, frequência e saltos de patamar. Reduzir a média e criar picos
  pode piorar. Teste as duas opções.

## Amostragem

Para input aleatório e leitura periódica de período `T`, a espera é uniforme: média
`T/2`, máximo `T`. 125 Hz: média 4 ms; 1000 Hz: 0,5 ms; leitura a 60 Hz: média 8,3 ms.
Passar de 125 para 1000 Hz tira 3,5 ms da média; com três frames de pipeline a 30 fps
(100 ms), o gargalo está em outro lugar.

## O que reduzir primeiro

1. **Esperas de gameplay:** ambiguidade, ação no release, animation lock, dependência
   do servidor.
2. **Mesmo frame:** input → decisão → movimento → pose/câmera → render. Leia o input de
   câmera o mais tarde possível, sem usar ângulos diferentes para câmera e tiro.
3. **Fila:** evite frames demais enfileirados; teste limite de FPS e modos de baixa
   latência (um limite pode evitar a fila ou só acrescentar espera).
4. **V-sync, VRR, janela e display** na plataforma atual.
5. **Picos** antes de ganhos pequenos de polling.

## Feedback: o que esconde e o que não esconde

| Situação | Pode vir já | Continua atrasado | Cuidado |
|---|---|---|---|
| Tap em botão | Estado pressionado, som, vibração | Efeito confirmado | Não sugerir sucesso antes da confirmação |
| Ataque ou salto local | Pose inicial, som, pequeno deslocamento | Impacto que depende da simulação | Pose sem deslocamento parece responsiva e continua pesada |
| Ação validada pela rede | Ação local prevista e reversível | Resultado autoritativo | Predição errada exige correção visível |
| Arrasto direto | Realce no contato | Distância dedo-objeto | Som e vibração não reduzem essa distância |
| Mira e tracking | Câmera local atualizada tarde | Alvo e acerto | Late warp muda a imagem, não cria estado do mundo |
| Ritmo previsível | Áudio agendado, julgamento com offset | Feedback que começa após o input | Calibração compensa, não volta no tempo |

- Separe **reconhecimento**, **início da ação** e **resultado**. Wind-up telegrafado é
  gameplay; ainda assim, reconheça o input cedo.
- Botões virtuais (tese de Kaaresoja, 2016): latências recomendadas para sincronia
  percebida, um canal: visual 30-85 ms, áudio 20-70 ms, tátil 5-50 ms. Não use em drag,
  mira ou orçamento de ação.
- Latência de rede só vira atraso local se o jogo **esperar** a rede para mostrar a
  ação. Com previsão local, o controle responde já e o resultado é corrigido depois.
- Late warp: com 9 jogadores experientes, removeu **até 80%** da perda causada por 80
  ms extras numa arena simplificada, com um oracle ideal. Não equivale a uma
  implementação comercial.

## Protocolo de medição

1. Defina início e fim: contato do switch ou evento recebido até simulação, primeiro
   pixel ou mudança **legível**. Não compare marcos diferentes.
2. Registre dispositivo, conexão, polling, sistema, janela, FPS e frame times,
   V-sync/VRR, modo de baixa latência, frame generation, display, build e cena.
3. Meça sem carga, na jogabilidade normal e no pior caso realista. Varie o momento do
   input em relação ao frame.
4. Use um **flash de debug** pelo mesmo caminho de render **e** a ação real. A
   diferença separa a cadeia geral da lógica e animação.
5. Relate N, mediana, p95/p99, mínimo, máximo e histograma. Com poucas amostras, p99
   não é confiável.
6. Câmera lenta: ~4 ms de resolução a 240 fps, ~1 ms a 1000 fps. Um medidor com
   contato elétrico e fotossensor (YALMD) teve erro máximo abaixo de 2,64 ms contra
   câmera de 240 fps, mas exclui o curso do botão.
7. Métricas de software não incluem periférico nem display. Medição end-to-end não
   aponta a etapa culpada. Use as duas.

## Lacunas

- Não há comparação atual e independente de consoles, controles sem fio ou celulares.
- Não há limiar geral de jitter.
- Compilação de shaders e carga em segundo plano como causas de picos são hipóteses.
