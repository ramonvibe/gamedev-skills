# Amostragem: não perder, duplicar, reordenar nem prender input

Use ao ler input em fixed timestep, tratar foco e interrupções, resolver teclas opostas
(SOCD) ou aceitar vários dispositivos.

**Sumário:** estado × transições · escolha pelo dado · modelo para fixed timestep ·
SOCD · reset sem ação · vários dispositivos e prompts

## Estado × transições

Uma leitura do **estado** (o botão está pressionado?) não revela um press e release
ocorridos entre duas leituras. Guarde também as **transições** com timestamp.

- XInput devolve estado e recomenda leitura por frame. A Microsoft recomenda GameInput
  para código novo, com base de tempo comum e histórico de até 0,5 s.
- No Android, um MOVE pode agrupar várias amostras: processe as históricas antes da
  atual. Trate CANCEL e tolere um DOWN sem o UP anterior.

## Escolha pelo dado

| Dado | Use | Falha se usar só o outro |
|---|---|---|
| Stick contínuo | Última leitura válida | Processar estados antigos como comandos cria fila |
| Botão urgente, combo, tap curto | Eventos ou histórico com timestamp | Estado atual perde down+up entre leituras |
| Mouse relativo | Soma de **todos** os counts desde o último consumo | Guardar só o último delta perde movimento |
| Gestos e desenho | Todas as amostras com tempo e ID do dedo | Só o ponto final perde velocidade e caminho |

Callback não garante baixa latência se o evento só for lido um frame depois. Registre
quando a entrada ocorreu **e** quando o jogo a aplicou.

## Modelo para fixed timestep

Três falhas comuns quando render e ticks têm ritmos diferentes: input perdido num frame
sem tick, delta do mouse aplicado várias vezes e press/release repetidos em vários
ticks. Interpolação suaviza a imagem, **não o input**.

1. Receba eventos em ordem de timestamp.
2. Guarde estado mantido **e** lista ou contador de transições. Um boolean `pressed`
   perde dois presses no mesmo intervalo.
3. Associe cada transição a um tick e consuma-a **uma vez**. Down+up gera os dois
   eventos, mesmo se o botão terminar solto.
4. Some os counts do mouse. Câmera renderizada: aplique o total uma vez no frame. Se a
   simulação também precisar, separe as responsabilidades.
5. Num frame sem tick, guarde o que falta consumir. Com vários ticks, só o estado
   mantido se repete.
6. Limite os passos de recuperação (evita a *spiral of death*), mas **não apague input
   junto com o tempo descartado**.

```text
por frame:
  receber eventos -> fila_gameplay (timestamp, dispositivo, sequência)
  delta_camera += soma(delta_mouse)
  aplicar delta_camera uma vez; delta_camera = 0

por tick [inicio, fim):
  transicoes = retirar da fila eventos com t < fim
  aplicar em ordem; contar presses e releases
  simular com estado mantido + transições deste tick
  descartar só as transições consumidas
```

Um evento atrasado, anterior a um tick já simulado, vai para o próximo tick ou entra num
rollback explícito. Não o descarte. Defina a regra e mantenha-a no replay.

## SOCD (direções opostas ao mesmo tempo)

Aplique a regra **uma vez** e registre os estados brutos.

| Política | Segura esquerda e pressiona direita | Solta direita | Efeito |
|---|---|---|---|
| Neutral | 0 | Esquerda | Exige soltar a oposta para virar |
| Last input | Direita | Esquerda | Inverte rápido; facilita counter-strafe |
| First input | Esquerda | Esquerda | Parece ignorar a nova direção |
| Absolute | A escolhida pela regra | Depende | Assimétrica |

- A regra depende de **justiça, gênero e regras competitivas**. A Evo proíbe controles
  que enviem opostos simultâneos e sugere regras no jogo (L+R = neutral). Em 2024, o
  CS2 passou a expulsar de servidores oficiais quem usava counter-strafing assistido
  por hardware. Confirme as regras vigentes do evento ou da plataforma.
- Teste D→A+D→A, A→A+D→D, eventos simultâneos e eixos independentes.

## Reset sem ação

- Crie `reset_input(motivo)` para perda de foco, pausa, desconexão, troca de dono ou
  contexto, menu, morte e cancelamento. Limpe teclado, mouse, sticks, gatilhos, gyro,
  toque, holds e chords pendentes e o delta acumulado.
- O reset **encerra** holds como *cancelado*; nunca cria tap, tiro ou confirmação.
  Decida o que acontece com ações já iniciadas e com o buffer.
- Na volta, assuma o estado mantido **sem criar transição**, ou espere neutro. Para
  ações perigosas, exija novo press.
- A ordem dos eventos importa: o SDL passou (jan/2026) a soltar as teclas **antes** de
  avisar a perda de foco, porque na ordem inversa o release podia ser ignorado. No iOS,
  `touchesCancelled` exige limpar o toque; no Android, CANCEL encerra o gesto de
  **todos** os dedos.
- Em multiplayer local, desconectar um controle não apaga o input dos outros.

## Vários dispositivos e prompts

- A Valve: gamepad e mouse devem funcionar **ao mesmo tempo**; aceitar só um por vez é
  a principal causa de problemas com Steam Input. Some as rotações de câmera de mouse e
  stick. Mover o mouse não deve trocar prompts; só um **clique** troca.
- Some mouse, gyro e stick como **ângulos**, depois das regras de cada um. Não some
  counts, °/s e valores normalizados antes de converter.
- Troca de ícones: exija ação intencional (botão, clique ou movimento acima do ruído
  por algum tempo), use hysteresis, ignore mouse sintético quando identificável e
  ofereça bloqueio manual. Não há valor validado de hysteresis.
- Evite ler o mesmo aparelho por duas APIs.
- Rollover e ghosting de teclado não foram pesquisados: teste combinações de teclas no
  hardware, sem presumir N-key rollover.
