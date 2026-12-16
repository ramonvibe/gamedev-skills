---
name: game-camera
description: >-
  Projeta, implementa, ajusta e diagnostica a câmera durante o jogo: primeira e
  terceira pessoa, ombro, lateral, top-down, isométrica, fixa, em grupo e tela
  dividida. Cobre seguimento, colisão com paredes, oclusão, FOV, enquadramento,
  mira da câmera, lock-on, transições, suavização, jitter e conforto. Use quando
  a câmera atravessar paredes, tremer sem querer, girar sozinha, esconder
  inimigos ou plataformas, causar enjoo, perder o alvo ou mudar a direção do
  controle em um corte. Serve para Roblox e outras engines. Não use para cutscenes
  e storyboards, criar screen shake de impacto, deadzone, sensibilidade e aim
  assist, física do movimento, netcode, nem projetos de VR, exceto para evitar
  que esta câmera piore o conforto.
---

# Game Camera

A câmera mostra o que o jogador precisa **antes** da decisão. Ela também define a
direção dos controles, o espaço das fases, o combate e a animação. Por isso, escolha e
teste a câmera cedo, com o pior caso do jogo, e não só em uma sala vazia.

## Limites e caminho rápido

- **Ajuste pequeno:** grave o problema, desligue uma camada por vez, corrija a causa e
  repita o pior caso. Não refaça toda a câmera.
- **Antes de suavizar, encontre a causa.** Mais suavização pode esconder jitter, piorar
  a mira e recolocar a câmera em uma parede.
- **Prioridade padrão:** câmera segura e intenção do jogador → informação para agir →
  alvo secundário → composição → efeito. Se a posição pedida for impossível, preserve
  a **rotação** e ajuste a posição.
- **Mudar perspectiva, distância, FOV, lock-on ou quem controla a câmera pode mudar a
  dificuldade, a fase e o PvP.** Informe o efeito. A decisão é da pessoa.
- Use a câmera mais simples que mostre o necessário. A terceira pessoa livre herda
  problemas da primeira pessoa e da câmera distante. Compare antes duas opções simples.
- **Não existe FOV, distância, suavização ou câmera confortável para todos.** Todo
  número precisa de unidade, contexto e teste. Não prometa evitar enjoo.

## Fluxo

### 1. Entenda o que o jogador precisa ver

Veja o jogo rodando, se puder. Liste:

- cada decisão e a informação necessária **antes** dela: chão, destino, ataque, alvo;
- perspectiva, telas, distância até elas, dispositivos e multiplayer;
- menor passagem, maior velocidade, queda, maior inimigo e cercos;
- combate, mira, escalada, veículos, grupo e trechos em que a câmera muda;
- controles relativos à câmera e o que acontece ao mudar sua direção;
- tick, interpolação, streaming, rede e outros scripts que movem a câmera.

### 2. Escolha a vista

| Vista | Boa para | Problema principal |
|---|---|---|
| **Primeira pessoa** | Mira, presença e interações próximas | Pouca visão dos lados e do próprio corpo |
| **Terceira livre** | Corpo, exploração, escalada e melee | Paredes, oclusão e ameaças fora da tela |
| **Terceira no ombro** | Mira com o personagem visível | Parallax, cobertura e troca de ombro |
| **Lateral** | Saltos e tempos em um plano | Pouca profundidade |
| **Top-down** | Rotas e ameaças ao redor | Pouca leitura de altura |
| **Isométrica** | Espaço tático com volume | Oclusão e dúvida sobre altura ou célula |
| **Fixa ou em trilho** | Composição, puzzles, terror e rotas planejadas | Cortes, alvos que saem da tela e exploração livre |
| **Grupo ou tela dividida** | Cooperação e competição local | Legibilidade, distância e justiça |

Veja os custos de fase, combate, arte e UI na referência da vista escolhida. Faça uma
fase simples com o pior espaço, altura, velocidade, inimigo e número de jogadores.

### 3. Separe as camadas

```text
input → vista desejada → âncora e rig → alvo e composição
      → colisão e plano B → efeitos → verificação da pose FINAL → mira, UI e imagem
```

- **Um dono por parâmetro:** yaw, pitch, distância, ombro, FOV e foco. Combine pedidos
  com prioridades e pesos claros. Não deixe cada sistema mover o resultado do outro.
- **O input manual vence a automação.** Espere antes de recentralizar e deixe o jogador
  desligar essa função.
- Suavize foco, composição e retorno. Em geral, **não suavize o input de olhar**.
- **Colisão e oclusão são problemas diferentes:** a primeira pergunta se a câmera cabe;
  a segunda, se o jogador consegue ver. Resolver uma não garante a outra.
- A pose mostrada muda depois de suavização, blend, shake e FOV. **Verifique a colisão
  da pose final** e use essa pose na mira e nos marcadores. Se a mira deve ignorar um
  efeito visual, defina essa regra e ajuste a retícula.
- Todo caso impossível precisa de um **plano B explícito**, como um ponto seguro,
  câmera planejada, fade ou corte. Nunca aceite uma pose inválida sem aviso.

### 4. Faça e teste uma parte

Comece pela câmera mais simples. Só adicione um comportamento para resolver uma falha
que apareceu no teste. Leia só o necessário:

| Se envolver | Leia |
|---|---|
| Primeira pessoa, FOV, proporção da tela, view model ou head bob | `references/primeira-pessoa.md` |
| Terceira pessoa, rig, recentralização, troca de modos, ombro ou mira | `references/terceira-pessoa.md` |
| Lateral, top-down, isométrica, fixa, grupo ou tela dividida | `references/outras-vistas.md` |
| Parede, câmera presa, oclusão, fade ou objeto fino | `references/colisao-oclusao.md` |
| Composição, dead zone, vários alvos ou **tirar o controle do jogador** | `references/enquadramento.md` |
| Lock-on, soft lock, troca de alvo, chefe ou alvo voador | `references/lock-on.md` |
| Suavização, mola, ângulos, ordem do frame, jitter ou atraso | `references/suavizacao.md` |
| **FOV, movimento automático ou efeito de câmera**, novos ou alterados | `references/conforto.md` |
| Problema sem causa clara, métricas ou playtest | `references/diagnostico.md` |
| Números documentados, estudos ou fontes em conflito | `references/evidencias.md` |

### 5. Teste o conjunto

Teste a fase real com todas as camadas: paredes, portas, mortes, teleporte, trocas de
câmera, cenas cheias, telas diferentes e FPS irregular. Depois, desligue cada efeito
opcional. A câmera e a informação essencial precisam continuar funcionando.

## Plataforma

Identifique a engine, a versão, as telas, a rede e quem controla a câmera. Em
**Roblox**, leia `references/roblox.md` antes de escrever código ou citar limites. Em
outra engine, use este núcleo e confira projeção, near plane, sweeps, ordem do frame e
interpolação na documentação oficial. O pseudocódigo não foi testado em uma engine.

## Armadilhas

- **A colisão funciona, mas a parede ainda aparece.** Um blend, filtro, shake ou FOV
  mudou a pose depois do teste. Mostre as poses de cada etapa e verifique a final.
- **A câmera alterna entre perto e longe.** Um único raio passa por frestas, ou a
  colisão e o zoom disputam a distância. Use volume, um dono e regras separadas para
  entrar e voltar.
- **A câmera gira ao andar em direção a ela.** A recentralização muda a direção do
  controle e pode causar círculos. Bloqueie ou reduza a ajuda nesse sentido.
- **O personagem vira depois de um corte.** A referência do input mudou. Mantenha a
  anterior enquanto o input continuar ou faça uma transição dela.
- **O smoothing é exponencial, mas o jitter continua.** A fórmula comum supõe um alvo
  parado em cada passo. Confira os horários e o movimento do alvo.
- **O lock-on gira muito perto do alvo.** A direção muda rápido quando a distância se
  aproxima de zero. Reduza a influência do yaw em uma zona próxima.
- **O tiro bate em uma cobertura que não aparece.** Câmera e cano estão em lugares
  diferentes. Teste os caminhos entre câmera, mão, cano e alvo e mostre o bloqueio.

## Conclusão

Verifique o que se aplica e mostre a evidência:

- [ ] O jogador vê o que precisa **antes** de agir no menor espaço e na maior
      velocidade.
- [ ] A pose **final** não atravessa geometria em cantos, portas, sobreposições
      iniciais, blends e efeitos. Casos impossíveis usam o plano B.
- [ ] Personagem, alvo, ataque e área de pouso não somem por mais tempo que o definido.
- [ ] O input manual vence a ajuda, e nenhum corte inverte a direção sem querer.
- [ ] Yaw perto de ±180°, limite de pitch, teleporte e FPS irregular foram testados.
- [ ] FOV, retícula, mira e HUD funcionam em cada proporção de tela e viewport.
- [ ] Lock-on e grupos têm regras para oclusão, saída, morte e alvos inválidos.
- [ ] Os efeitos desligam separadamente, e **0% inclui efeitos dentro de animações**.
- [ ] O pior caso foi medido no aparelho mais fraco, com mediana, p95 e falhas raras.
- [ ] Mudanças que afetam fase, combate ou competição foram listadas e aprovadas.

Separe: **funciona**, **faz o previsto**, **é clara e responde bem** e **causa a
experiência pretendida**. Só jogadores confirmam a última. Se não puder ver a câmera em
movimento, diga o que falta. Se duas mudanças não resolverem o problema, volte à última
versão boa e investigue a causa.
