# Deformação, movimento, flashes, trails e partículas

**Sumário:** squash and stretch · easing ou mola · recoil e knockback · scale pop,
flash, cor e trail · polish e resposta · partículas · qualidade e desempenho

## Squash and stretch

A deformação mostra força, direção e material. Para parecer o mesmo objeto, preserve
o volume: se um eixo cresce, os outros diminuem. Alinhe a deformação ao movimento.
Sem motion blur, o stretch também pode aproximar as posições de frames vizinhos e
reduzir o *strobing*.

Se a escala no eixo `d`, com tamanho 1, é `s`, nos outros eixos ela é:

- **2D:** `k = 1 / s`, que preserva a área;
- **3D:** `k = 1 / sqrt(s)`, que preserva o volume;
- **em qualquer direção, com `D` dimensões:** `k = s^(-1/(D-1))` e
  `S = k*I + (s-k)*(d * transposta(d))`. O determinante é 1.

Com `s = 0,7`, `k` é cerca de 1,429 em 2D e 1,195 em 3D. Anime `u` e use
`s = exp(u)`: a escala nunca fica negativa, e `+u` e `-u` são opostos. Limite `u`.

- **Preservar volume é uma escolha de material, não uma lei de estilo.** Fumaça, UI,
  magia e cartoon podem mudar de volume. Metal rígido pode pedir rotação, vibração ou
  dano no ponto do contato.
- Use `corpo do jogo (colisor) → pivô visual → malha` e deforme só o pivô visual.
  Confirme que a física e a animação não usam essa escala.
- No pouso, use um pivô nos pés. No impacto, use o ponto de contato. Com o pivô no
  centro, o corpo pode atravessar o chão. Se não puder movê-lo, compense a posição.
- Uma escala no objeto pai pode afetar sockets, partículas, sombras, ragdolls e
  normais. Teste cada ligação. Se mudar o colisor for uma **mecânica**, deixe isso
  claro para o jogador e teste os limites.

## Easing ou mola

| Use | Quando | Cuidado |
|---|---|---|
| **Curva com duração fixa** | O começo, o fim e o tempo são conhecidos | *Ease-in* logo após o input pode parecer atraso. *Ease-out* responde rápido e desacelera |
| **Mola** | O alvo muda ou chegam novos impulsos | Preserva a velocidade, mas precisa de uma tolerância para terminar |

Partindo parada até um alvo fixo, com `0 < zeta < 1`, a mola passa do alvo em
`exp(-zeta * pi / sqrt(1 - zeta^2))`: **37,2%** com `zeta = 0,3`, **16,3%** com
`0,5` e **4,6%** com `0,7`. Velocidade inicial ou alvo móvel mudam o resultado.
Passar do alvo combina com algo leve ou elástico, mas pode parecer erro em mira,
ameaça, UI precisa ou objeto rígido. Números, hitboxes e áreas clicáveis não devem
passar do valor real. Ao interromper uma curva, continue da posição **e da velocidade
atuais**.

## Recoil e knockback

| Tipo | O que muda | Regra |
|---|---|---|
| Recoil visual | Arma, mãos, pose ou câmera | Não altera o tiro nem a colisão |
| Recoil da mira | Direção real do próximo tiro | Previsível e balanceado |
| Reação no lugar | Pose ou osso; a raiz fica parada | Útil quando a posição é importante |
| Knockback | Posição e velocidade reais | É mecânica: teste paredes, bordas, massa, combo e rede |
| Knockback visual | A malha se afasta e volta ao corpo real | Limite a distância e não mostre uma posição falsa para atacar ou defender |

- Direção, contato e reação precisam contar a mesma história. Se o alvo se move
  contra o golpe, mostre a causa, como um gancho ou explosão.
- Sem reação, o ataque pode parecer vazio. Um alvo pesado pode se mover pouco, com
  som grave, poeira ou marca no chão. Um chefe pode mostrar que **recebeu** o golpe
  sem ser interrompido.
- Não empurre o jogador só por efeito. Ele pode perder precisão ou cair.
- **O impacto também vem da decisão antes do golpe.** Tokuda, de *Monster Hunter*,
  diz que a tensão de uma arma lenta precisa virar satisfação ao acertar. Para isso,
  o jogador precisa de movimentos que permitam se posicionar.

## Scale pop, flash, cor e trail

- **Scale pop:** destaca uma mudança, mas não mostra causa ou direção. Reduza-o em
  ações repetidas. Mantenha a área clicável e confira se o texto ainda cabe.
- **Flash:** é rápido de ver, mas pode esconder a pose, a cor e o time. Compare flash
  no contorno, no corpo e no ponto do contato. Não use a tela inteira em golpes
  comuns. Um flash invertido também conta como mudança de luz. Leia `conforto.md`.
- **Cor:** combine com forma, ícone, som, posição ou texto. Dê um significado a cada
  cor e teste em fundos claros e escuros.
- **Trail:** siga a trajetória **real** da parte certa da arma. Se preciso, use pontos
  entre os frames. Não ligue posições antes e depois de um teleporte. O trail pode
  durar mais que o golpe para mostrar o caminho, mas não deve sugerir que a hitbox
  continua ativa. Se a área real for maior que a arma, mostre a **área**, não uma
  trajetória falsa.

## Polish e resposta

- O jogador precisa notar na hora que o input foi aceito. Coloque a expressão depois
  do contato ou em partes do corpo que não controlam a ação.
- Na animação, objetos pesados demoram mais para ganhar e perder velocidade. Em jogos,
  isso precisa ser equilibrado com a resposta. Um golpe pesado pode ser mais rápido
  que o real se a câmera, o arco, o som e a reação mostrarem peso.
- Se a ação precisa ser lenta por equilíbrio, mostre progresso e compromisso. Se deve
  ser instantânea, não invente preparação. Permita cancelar a recuperação se isso
  couber no design.
- **Cartoon** pode usar deformação ampla, *smear* e movimento que passa do alvo.
  **Realista** tende a pedir deformação local, transferência de peso, atrito e reação
  do cenário. Em **terror ou narrativa**, uma reação mínima pode comunicar mais. São
  orientações de design, não regras testadas.

## Partículas

Monte em três camadas:

1. **Essencial:** uma forma clara no contato mostra lugar, resultado e, se for útil,
   direção.
2. **Material:** faísca, poeira, gota ou lasca mostra o que foi atingido.
3. **Depois:** fumaça, marca ou detrito mostra a consequência e é cortado primeiro.

Veja só a camada 1 em **um frame em tons de cinza**. Se acerto e bloqueio parecem
iguais, mais fumaça não resolve.

| Aspecto | Use para | Cuidado |
|---|---|---|
| Silhueta | Diferenciar acerto, bloqueio, erro e crítico | Não dependa só de cor |
| Direção | Mostrar força, superfície ou saída | Use uma regra para cada evento |
| Tempo | Forma clara no contato e dispersão depois | Começar com alpha zero pode parecer atraso |
| Duração | Curta para confirmar, longa para a consequência | Compare com o tempo até o próximo evento |
| Densidade | Mostrar energia ou material | Mais densidade não significa mais importância |
| Contraste | Separar do fundo **atual** | Bloom e HDR podem apagar a forma |
| Profundidade | Mostrar o contato sem cobrir o alvo | Sorting e soft particles podem esconder o efeito |

- Em ricochetes, com velocidade `v` e normal `n` de tamanho 1, use
  `r = v - 2 * (v · n) * n`. Isso não serve sempre para sangue, poeira ou penetração.
  Trate velocidade quase zero, normal ausente e contato por dentro. Se faltar dado,
  use um efeito **sem direção** em vez de inventar uma.
- O VFX deve combinar com a hitbox e não esconder a silhueta, a ação principal ou a
  direção do personagem. Um visual maior que a área real engana quem desvia.
- Marcas no cenário podem guardar a história da luta sem cobrir a ação atual.
- Em puzzles, ligue a peça movida ao resultado. No terror, poucas partículas podem
  manter o mistério, mas não esconder o estado essencial. Em cenas calmas, uma marca
  ou um pouco de poeira pode bastar.

## Qualidade e desempenho

O número de partículas **não mede sozinho** o custo. Com `r` emissões por segundo e
vida média `L`, espere cerca de `r * L` ativas. Por exemplo, 20 acertos por segundo ×
12 partículas × 0,5 s dão cerca de **120**. Porém, algumas partículas grandes e
transparentes podem custar mais que muitas faíscas. Meça também
`área total desenhada, com sobreposições / área da tela` e o tempo da GPU.

```text
ao_pedir_efeito(e):
    se e.essencial: usar a reserva essencial
    senão se area_coberta + e.area_estimada > limite:
        usar um efeito menor; senão, agrupar; senão, descartar
    reiniciar_todos_os_dados(efeito, e)
```

- Reserve vagas para avisos essenciais. Sem isso, uma explosão decorativa pode
  impedir que um deles apareça.
- Corte nesta ordem: depois → detalhe do material → quantidade e tamanho → efeitos
  distantes. Um **perigo distante** pode continuar essencial.
- Com o pool cheio, descartar uma **partícula** nova costuma ser pouco percebido. Um
  som pode precisar de outra regra. Escolha a perda menos visível ou audível.
- Pooling reduz criação de objetos e picos de memória, mas **não reduz overdraw, custo
  do shader ou simulação**. Reinicie todos os dados e solte referências ao devolver um
  objeto. Se a plataforma precisar, prepare shaders e materiais antes do uso.
- Para reduzir overdraw em GPUs PowerVR, o fabricante sugere menos partículas e malhas
  próximas da parte opaca. Em outras GPUs, meça antes de aplicar.
- Em grupos, use um efeito de área e marcas simples por alvo. Pode juntar o visual,
  mas mantenha os resultados que mudam decisões.
- Teste o maior número plausível de jogadores e acertos, câmera próxima, maior
  resolução, menor qualidade, fundos diferentes, daltonismo, menos flashes e 30 e
  60 FPS.
