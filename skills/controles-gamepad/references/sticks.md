# Sticks: equações, curvas e calibração

Use ao implementar ou ajustar dead zones, curvas, velocidade de giro e calibração.

**Sumário:** valores de plataforma · pipeline · formas de dead zone · checagem ·
curvas · diagonais · rate control e aceleração · anti-dead zone · drift e calibração ·
gatilhos · testes

## Valores de plataforma e hardware

- Constantes opcionais do XInput: stick esquerdo 7849, direito 8689, gatilho 30 (~24,0%,
  ~26,5% e ~11,8% nas escalas da API). O exemplo da Microsoft usa dead zone **circular
  com rescale**. São constantes de API, não medidas de controles atuais.
- Relatos de desenvolvedores: ruído de repouso de 0,05-0,15 em bons controles; dead
  zones de exemplo de 0,25 e 0,3 são **escolhas de design**.
- DiGRA 2016, três controles: módulo máximo lido de 1,10 a 1,28; dead zones históricas
  de 0,358 (*Limbo*) e 0,5 (*Super Meat Boy*); ao soltar, o stick passou do centro até
  0,777 (*blowback*) e quatro jogos viraram o personagem ao parar. **Uma dead zone de
  0,777 destruiria a faixa útil.**

## Pipeline

**bruto → centro e alcance por eixo → dead zone radial → curva → limite → velocidade →
aceleração**. Descubra antes o que firmware, driver, sistema ou engine já fizeram.

## Formas de dead zone

Para `v=(x,y)`, `m=|v|`, raio interno `i` e externo `o`, com `0 <= i < o <= 1`:

| Forma | Equação | Bom uso | Problema |
|---|---|---|---|
| Axial sem rescale | `a' = 0 se abs(a)<i; senão a` | Tiles, eixos independentes | Cruz nos eixos e salto em `i` |
| Axial com rescale | `a' = sign(a)·clamp((abs(a)-i)/(o-i),0,1)` | Volante, acelerador, yaw/pitch separados | Distorce diagonais perto do eixo |
| Radial simples | `v' = 0 se m<i; senão v` | Só direção | Salta de 0 para ~`i` |
| **Scaled radial** | `t=clamp((m-i)/(o-i),0,1)`; `v'=(v/m)·f(t)` | Movimento e mira 2D | Exige centro e alcance razoáveis |
| Bowtie | Dead zone de um eixo cresce com o outro | Manter linha reta | Apaga correções diagonais pequenas |

```text
stick_radial(x, y, inner, outer, f):
  m = hypot(x, y)
  se m <= inner: retornar (0, 0)
  t = limitar((m - inner) / (outer - inner), 0, 1)
  ganho = f(t)                # f(0)=0, f(1)=1, crescente
  retornar (x/m * ganho, y/m * ganho)
```

Valide `outer > inner`. A primeira condição evita divisão por zero.

**Checagem:** com `inner=0,24` e `outer=0,95`: entrada 0,24 → 0; 0,25 → ~0,014; 0,95 →
1; (0,7; 0,7) → (0,707; 0,707). Só testam a fórmula.

- Interna grande ignora intenções pequenas e atrasa o início; pequena deixa passar
  ruído. A **externa** não reduz ruído: ela deixa chegar a 1 quando o stick não alcança
  o máximo. Escolha pelo **menor alcance confiável ao redor do círculo**.

## Curvas

Aplique `f` à magnitude depois da dead zone. Confirme `f(0)=0`, `f(1)=1`, saída
crescente e contínua. Olhe também a **inclinação**: uma quebra nela é sentida mesmo com
saída contínua.

| Curva | Forma em 0-1 | Sensação e custo |
|---|---|---|
| Linear | `f=t` | Previsível; controle fino só pela sensibilidade |
| Power | `f=t^p` | `p>1` dá precisão no centro e menos na borda; `p<1` amplia o ruído do centro |
| Blend | `f=(1-a)t+a·t^p` | Mantém resposta linear no centro se `a<1` |
| S-curve | `f=t²(3-2t)` | Suave nas pontas; pode dificultar velocidades médias |
| Dual zone | `f=k·t/q` até `q`; depois `k+(1-k)(t-q)/(1-q)` | Precisão no início e giro rápido no fim; a quebra de inclinação pode ser sentida |

- Jogos comerciais não publicam fórmulas oficiais (Overwatch, Call of Duty, Apex);
  guias descrevem curvas power, linear e S invertida, sem fórmula confirmada.
- Curvas diferentes para hip-fire e ADS: faça **blend da velocidade** em tempo real em
  vez de trocar com o stick parado.

## Diagonais

- Digital: normalize **só se o tamanho passar de 1**.
- Analógico: limite a 1, mas não normalize sempre.
- Gate circular não garante valores circulares. Veja o bruto antes de remapear a borda.
- Velocidades diferentes de yaw e pitch podem ser intencionais. Se a diagonal deve ter
  a mesma velocidade angular total, limite o vetor **antes** de escalar os eixos.

## Rate control e aceleração

- `Δyaw = velocidade_yaw(t) · dt`, em °/s.
- Aceleração constante `a` até `Vmax`: um giro `θ` leva `θ/Vmax + Vmax/(2a)` se
  `θ >= Vmax²/(2a)`; senão `√(2θ/a)`. Exemplo: 180° a 360°/s com 1800°/s² leva 0,6 s,
  contra 0,5 s sem rampa. É cálculo, não recomendação.
- Rampas facilitam movimentos pequenos, mas o mesmo ângulo passa a depender do
  histórico: atrapalham reversão e memória motora. Defina separadamente aceleração,
  desaceleração, reversão, atraso, extra yaw e quando zeram. Parar logo ao voltar à
  dead zone reduz overshoot.
- Exemplo de twin-stick: 12° por frame a 60 fps = 720°/s.
- A Insomniac ajustou *Resistance 3* nesta ordem: câmera, aceleração/desaceleração,
  aim assist. Cenários: trocar alvo, alvo fora da tela, tracking, tracking em
  movimento, interferência do aim assist.

## Anti-dead zone

O Steam Input pode elevar a saída mínima para compensar a dead zone do jogo. Se
cancelar tudo, qualquer posição gera input e o buffer do Steam vira a dead zone. Forma
e raio precisam corresponder (radial não cancela axial). Se você controla o jogo,
corrija a dead zone na origem.

## Drift e calibração

- Um valor fixo mistura ruído, centro deslocado, erro de retorno e desgaste.
- Diagnóstico: várias **solturas naturais** por direção e pausas sem tocar; mediana e
  dispersão por eixo; círculos lentos nos dois sentidos. Nunca uma leitura só ao ligar.
- Calibração: centro robusto e alcance por eixo ou direção, com limites; depois a
  menor dead zone que cubra o resíduo. Guarde por dispositivo, permita reset e teste ao
  vivo.
- **Não autocalibre** com alguém possivelmente segurando o stick. Prefira calibração
  explícita ou atualização cautelosa após várias solturas, com opção de desligar.
- Hall ou TMR não garantem centro perfeito. Mostre ao jogador quando o problema
  parecer físico.
- Defesa contra blowback: ignore inversões curtas **só logo após soltar**; custa tempo
  em reversões reais.

## Gatilhos

Gatilho analógico como botão: limiar de press acima do de release (hysteresis), para
não repetir quando o dedo para na borda. Como eixo (acelerador): dead zone axial com
rescale e curva própria.

## Testes

- Gere pontos por toda a área: nada de NaN, centro zero, saída entre 0 e 1,
  continuidade, crescimento radial e direção preservada. Repita com centro deslocado,
  ruído, borda incompleta e dead zones duplas.
- Hardware real: vários controles e modelos, novos e usados.
- Jogadores: tracking, flick, reversão, 180°, diagonais e ADS **sem** aim assist
  primeiro. Meça erro, overshoot, tempo e correções, além da preferência.
