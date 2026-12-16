---
name: camera-base
description: >-
  Fundamentos comuns a toda câmera de gameplay: escolher a vista, separar camadas,
  dar um dono a cada parâmetro, enquadrar vários alvos, suavizar sem depender do FPS,
  ordenar o frame, corrigir jitter, oferecer opções de conforto e diagnosticar com
  métricas e playtest. Use para escolher o tipo de câmera, para tremidas, atraso,
  giros automáticos, enjoo ou cortes que invertem o controle, e junto de uma skill de
  câmera especializada (primeira pessoa, terceira pessoa, lock-on, 2D lateral,
  top-down ou isométrica, fixa ou em trilho). Serve para Roblox e outras engines. Não
  use para cutscenes, screen shake de impacto, deadzone e aim assist, física do
  movimento ou VR.
---

# Camera Base

A câmera mostra o que o jogador precisa **antes** da decisão. Ela também define a
direção dos controles, o espaço das fases, o combate, a animação e a **sensação** do
jogo. Esta skill traz o que vale para qualquer câmera. Para técnicas e sensações de cada
vista, use também a skill especializada.

## Limites e caminho rápido

- **Ajuste pequeno:** grave o problema, desligue uma camada por vez, corrija a causa e
  repita o pior caso. Não refaça a câmera inteira.
- **Antes de suavizar, ache a causa.** Mais suavização pode esconder jitter, piorar a
  mira e levar a câmera para dentro de uma parede.
- **Prioridade padrão:** câmera segura e intenção do jogador → informação para agir →
  alvo secundário → composição → efeito. Se a pose pedida for impossível, preserve a
  **rotação** e ajuste a posição.
- **Mudar a vista, a distância, o FOV, o lock-on ou o dono da câmera pode mudar a
  dificuldade, a fase e o PvP.** Informe o efeito. A decisão é da pessoa.
- **Não existe FOV, distância, suavização ou câmera confortável para todos.** Todo número
  precisa de unidade, contexto e teste. Não prometa evitar enjoo.

## Fluxo

### 1. Entenda a tarefa e a sensação

Veja o jogo rodando, se puder. Liste:

- cada decisão e o que o jogador precisa ver **antes** dela;
- a **sensação** pedida, como tensão, liberdade, velocidade ou escala, e o que a
  quebraria;
- vista, telas, distância até a tela, dispositivos e multiplayer;
- menor espaço, maior velocidade, queda, maior inimigo e cercos;
- controles relativos à câmera e o que acontece quando a direção muda;
- tick, interpolação, streaming, rede e outros scripts que movem a câmera.

### 2. Escolha a vista e a skill especializada

| Vista | Boa para | Problema principal | Skill |
|---|---|---|---|
| **Primeira pessoa** | Mira, presença e interações próximas | Pouca visão dos lados e do corpo | `camera-primeira-pessoa` |
| **Terceira livre ou no ombro** | Corpo, exploração, melee e mira com personagem visível | Paredes, oclusão e parallax | `camera-terceira-pessoa` |
| **Lock-on** | Duelos, chefes e alvo principal | Alvo muito perto, grupos e saída | `camera-lock-on` |
| **2D lateral** | Saltos e tempo em um plano | Pouca profundidade | `camera-2d-lateral` |
| **Top-down ou isométrica** | Rotas, ameaças ao redor e tática | Pouca leitura de altura e oclusão | `camera-top-down-isometrica` |
| **Fixa ou em trilho** | Composição, terror, puzzles e rotas planejadas | Cortes e exploração livre | `camera-fixa-trilho` |

A terceira pessoa livre herda problemas da primeira pessoa e da câmera distante.
**Compare antes duas opções simples** em uma fase com o pior espaço, altura,
velocidade, inimigo e número de jogadores.

### 3. Separe as camadas

```text
input → vista desejada → âncora e rig → alvo e composição
      → colisão e plano B → efeitos → verificação da pose FINAL → mira, UI e imagem
```

- **Um dono por parâmetro:** yaw, pitch, distância, ombro, FOV e foco. Combine pedidos
  com prioridades e pesos claros.
- **O input manual vence a automação.** Espere antes de ajudar e permita desligar.
- Suavize foco, composição e volta. Em geral, **não suavize o input de olhar**.
- Efeitos mudam a pose depois da colisão. **Verifique a pose final** e use-a para mira e
  marcadores. Se a mira deve ignorar um efeito, deixe isso explícito.
- Todo caso impossível precisa de um **plano B explícito**: ponto seguro, câmera
  planejada, fade ou corte. Nunca aceite uma pose inválida sem aviso.

### 4. Faça e teste uma parte

Comece simples. Só adicione um comportamento para resolver uma falha observada. Leia só o
necessário:

| Se envolver | Leia |
|---|---|
| Vários alvos, zonas na tela, pontos de interesse ou **tirar o controle** | `references/enquadramento.md` |
| Suavização, mola, ângulos, ordem do frame, jitter ou atraso | `references/suavizacao.md` |
| **FOV, movimento automático ou efeito de câmera**, novos ou alterados | `references/conforto.md` |
| Problema sem causa clara, métricas, testes ou playtest | `references/diagnostico.md` |

### 5. Teste o conjunto

Teste a fase real com todas as camadas: paredes, portas, mortes, teleporte, cortes,
cenas cheias, telas diferentes e FPS irregular. Depois, desligue cada efeito opcional. A
câmera e a informação essencial precisam continuar funcionando.

## Plataforma

Identifique engine, versão, telas, rede e quem controla a câmera. Em **Roblox**, leia
`references/roblox.md` antes de escrever código ou citar limites. Em outra engine,
confira projeção, near plane, sweeps, ordem do frame e interpolação na documentação
oficial. O pseudocódigo não foi testado em uma engine.

## Armadilhas

- **A suavização é exponencial, mas a câmera ainda treme.** A fórmula comum supõe um
  alvo parado no passo. Confira horários e movimento do alvo.
- **A câmera vibra ao sair de um limite.** O limite parou a posição, mas manteve a
  velocidade para fora. Remova só a velocidade que aumenta o erro.
- **O zoom "respira".** Distância, FOV e grupo disputam o tamanho na tela. Dê um dono a
  esse tamanho.
- **O grupo salta quando alguém morre.** Um peso sumiu em um frame. Reduza-o aos poucos.
- **O personagem muda de direção depois de um corte.** A referência do input mudou.
  Mantenha a anterior enquanto o input continuar ou faça a transição.
- **"Ninguém reclamou de enjoo".** Muita gente não conta. Pergunte, com consentimento.

## Conclusão

Verifique o que se aplica e mostre a evidência:

- [ ] O jogador vê o que precisa **antes** de agir no menor espaço e na maior
      velocidade.
- [ ] A **sensação** pedida foi descrita e testada com pessoas, ou isso ficou pendente.
- [ ] A pose **final** é válida depois de blends e efeitos. Casos impossíveis usam o
      plano B.
- [ ] O input manual vence as ajudas, e nenhum corte inverte a direção sem querer.
- [ ] Yaw perto de ±180°, limites de pitch, teleporte e FPS irregular foram testados.
- [ ] FOV, retícula, mira e HUD funcionam em cada proporção e viewport.
- [ ] Os efeitos desligam separadamente, e **0% inclui efeitos dentro de animações**.
- [ ] O pior caso foi medido no aparelho mais fraco, com mediana, p95 e falhas raras.
- [ ] Mudanças que afetam fase, combate ou competição foram listadas e aprovadas.

Separe: **funciona**, **faz o previsto**, **é clara e responde bem** e **causa a
sensação pretendida**. Só jogadores confirmam a última. Se não puder ver a câmera em
movimento, diga o que falta. Se duas mudanças não resolverem, volte à última versão boa
e investigue a causa.
