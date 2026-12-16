# Pulo, gravidade, dash e outras ações aéreas

As equações usam `g` positivo e "para cima" positivo. Elas valem para aceleração
constante, sem colisão nem arrasto. As extensões são deduções. Em 01/12/2026, foram
refeitas as contas de queda com `k = 2`, hang e erro por passo. A fórmula do corte foi
comparada com uma integração fina em três casos. As outras não foram testadas. **Nenhuma foi testada em uma engine.**

**Sumário:** ordem de projeto · equações · hang · altura variável · controle no ar ·
pulo duplo · wall jump · dash · testes

## Ordem de projeto

1. Defina a altura útil, o vão normal e o máximo e a altura dos obstáculos.
2. Escolha os tempos de subida e descida. Calcule a gravidade e o impulso.
3. Simule no **tick real**, primeiro sem movimento horizontal. Depois inclua arranque,
   controle no ar e pulo parado.
4. Adicione altura variável, hang e velocidade terminal **um por vez**. Registre do
   menor ao maior pulo possível.
5. Crie vãos para os usos reais, não só para o máximo. Deixe margem para habilidade,
   latência e câmera, **sem contar com o coyote time**.
6. Dê uma versão às métricas e simule as fases de novo após cada mudança.

Faça um mapa dos pontos alcançáveis com direção, hold, velocidade de entrada e
plataforma. Marque também quantos **jogadores** acertam: um ponto possível na
simulação pode ser difícil demais para ser obrigatório.

Na versão lançada de *Psychonauts 2*, havia cerca de 80 assets de pulo, alguns deles
de inimigos. A equipe usou um arco de debug com cor por fase e simulações que não
moviam o personagem. Mudar altura ou alcance depois exigia cuidado com as fases
prontas. Um visualizador do arco pode ajudar mesmo em um projeto pequeno.

## Equações

```text
v0 = 2h / t_up                g = 2h / t_up²
t_up = x_up / vx              v0 = 2h·vx / x_up      g = 2h·vx² / x_up²

queda com gravidade diferente (g_down = k·g_up):
  t_down = t_up / √k          T = t_up·(1 + 1/√k)    X = vx·T
  velocidade no pouso = √(2·g_down·h)
  para escolher o tempo de queda: g_down = 2h / t_down²

pouso a Δy da origem, com Δy ≤ h:
  T = t_up + √(2·(h − Δy) / g_down)      # sem chegar à velocidade terminal

velocidade terminal v_T, partindo do ápice:
  D = v_T² / (2·g_down)
  se a queda H > D: t = v_T/g_down + (H − D)/v_T
```

- `x_up` é a distância horizontal **até o topo**, com `vx` constante.
- `Δy` positivo significa pousar mais alto, e negativo, mais baixo.
- Com `k = 2`, a queda leva 71% do tempo da subida. O tempo e o alcance totais caem
  14,6%, mas a **altura não muda**. A velocidade de impacto aumenta.
- A velocidade terminal limita o impacto e facilita prever o pouso, mas alonga quedas
  grandes. Se ela só aparece em fases raras, pode parecer estranha.
- **Gravidade maior na queda é opcional.** *Psychonauts 2* muda a gravidade por fase.
  *Celeste* usa a mesma na subida e na queda, fora do hang e dos limites de queda.

Arcos diferentes podem ser unidos mantendo posição e velocidade. No pulo duplo, a
velocidade muda com o novo impulso, então só a posição continua igual naquele instante.

## Hang perto do topo

Com gravidade `m·g` enquanto `|vy| < v_a`, com `0 < m < 1` e `v_a ≤ v0`:

```text
altura extra = v_a²/(2g) × (1/m − 1)
tempo extra  = 2·v_a/g × (1/m − 1)       # subida e descida até a altura inicial
para manter h: h = (v0² − v_a²)/(2g) + v_a²/(2mg)
```

**O hang aumenta altura e tempo.** Se a altura importa, recalcule `v0` ou `g`. Um
limite de velocidade funciona diferente de um timer: se `vy` pular toda a faixa em um
passo, o hang pode nem acontecer. Se isso importar, divida o passo ou crie uma regra
para entrar e sair do efeito. Em *Celeste*, o hang exige o botão pressionado ou um
auto-jump e funciona dos dois lados do topo.

## Altura variável

| Método | Altura, se o botão for solto em `t_c` | Efeito |
|---|---|---|
| **Cortar a velocidade**, `vy = c·vy` | `h = y_c + (c·v_c)²/(2g)` | Resposta forte; pode parecer brusco |
| **Aumentar a gravidade ao soltar**, `m_r·g` | `h = y_c + v_c²/(2·m_r·g)` | Arco mais suave, resposta menor |
| **Manter a velocidade** por `T_h` | `h = v0·T_h + v0²/(2g)` | Subida constante; não use só `v0²/(2g)` |
| **Reduzir a gravidade ou aplicar força** enquanto segura | Calcule cada fase | Pode aceitar várias alturas |

`y_c = v0·t_c − ½g·t_c²` e `v_c = v0 − g·t_c`.

- Faça o corte **uma vez**, só na subida. Repetir a cada tick muda a altura com o FPS.
- **Altura mínima, com corte:** se `y_c < h_min`, limite a nova velocidade a pelo menos
  `√(2g·(h_min − y_c))` e nunca acima de `v_c`. Se `y_c ≥ h_min`, já não há como parar
  em `h_min`: o corte precisa acontecer antes.
- Um hold mínimo evita toques quase sem efeito, mas reduz a precisão do menor pulo. Na
  medição de *Super Meat Boy*, o corte é imediato após 0,1 s. Os autores ligam o corte
  brusco aos perigos no teto.
- A **ordem do update** também muda o resultado. Em uma simulação simplificada com os
  números de *Celeste*, a 60 Hz, o menor pulo chegou a 5,25 px sem nenhum tick de hold e
  a 7 px com um. Não é uma medição do jogo.

## Controle no ar

Controle no ar define **quanto o jogador corrige durante o pulo**. Compare o
deslocamento horizontal em pulos mínimos e máximos, partindo parado, a favor e contra a
direção. Defina também se o impulso soma velocidade horizontal, se existe limite e o que
acontece acima dele.

Pouco controle pode ser intencional **se** houver outra forma de recuperação. Em
*Plague of Shadows*, o burst forte quase não aceita correção, mas bombas arremessadas no
ar reduzem a velocidade. O pulo menor e o pulo duplo também ajudam a ajustar o pouso.

Em *Psychonauts 2*, parar na borda e inclinar todo o stick faz o pulo começar com cerca
de 80% da velocidade máxima, sem depender da aceleração normal. Considere um **pulo
parado** próprio se os jogadores costumam parar antes de um vão.

## Pulo duplo

| Regra | Ganho até o novo topo | Custo |
|---|---|---|
| **Substituir** `vy` por `v2` | `v2²/(2g)`, mesmo caindo | Consistente, mas pode apagar a subida. `max(vy, v2)` evita perder velocidade |
| **Somar** `Δv` | `(vy + Δv)²/(2g)`, se a soma for positiva | Depende muito do momento: alto na subida e fraco ou nulo na queda |

- Decida se gravidade, hold e corte recomeçam e se é preciso soltar o botão entre pulos.
- Sair andando da borda gasta o pulo do chão ou o do ar?
- Para o alcance máximo, **não presuma que o topo seja o melhor momento**. Simule todos
  os momentos com as fases, o controle no ar e os limites reais.
- Somar impulso em rampas pode aumentar demais a altura. *Action Henk* reduziu a força
  de forma quadrática, sem remover todo o efeito, porque a técnica era interessante.

## Wall jump

Ajuste três partes: **janela de contato**, **direção de saída** e **controle depois da
saída**.

- Sem um bloqueio curto, quem ainda segura para a parede pode anular o pulo. Longo
  demais, ele tira o controle. Devolva o controle aos poucos ou permita sair dele com um
  input claro, se isso combinar com o gênero.
- Para evitar subir a mesma parede sem fim, compare a altura ganha com o tempo de
  retorno. Você também pode limitar usos, gastar um recurso ou mudar a regra.
- Em *Super Meat Boy*, a equipe atrasou a saída da parede em cerca de 1/20 s ao ver
  jogadores empurrarem para fora antes de pular.
- No wall-run de *Titanfall*, jogadores pulavam cedo por não confiar no movimento. A
  equipe inclinou a câmera **antes** do contato e ensinou a ação pela fase. Antes de
  aumentar a força, veja se o problema é de confiança ou leitura.

## Dash

Com velocidade constante, `s = v·T`. Se ela muda, calcule a área da curva `v(t)`. Um
dash com saída rápida **anda mais que `v·T`**: meça até o controle normal voltar.

Defina separadamente: quando a direção é lida, gravidade, velocidade de entrada e de
saída, colisão, invencibilidade, cooldown, cargas, recarga, cancels e se a velocidade
anterior pode ser mantida. Trate invencibilidade e alcance como **equilíbrio de
combate**. Em um passo, o dash pode andar mais que a espessura de uma parede: use
colisão contínua.

Em *Celeste*, o dash vai a 240 px/s por 0,15 s, ou seja, **36 px nominais**, sem contar
freeze, colisão, discretização e velocidade de saída.

## Testes

- Solte o botão em cada tick relevante e registre altura, tempo e fase.
- Simule os pulos mínimo, máximo, parado e correndo, a favor e contra o input.
- Teste pulo duplo em cada momento, inclusive logo antes do chão e depois de uma borda.
- Teste teto, parede, rampa, plataforma móvel, dash e cada cancelamento.
- Compare o ápice **contínuo** e o maior ponto mostrado, porque o topo real pode ficar
  entre dois ticks. A duração também pode mudar se o pouso só for visto no passo
  seguinte.
