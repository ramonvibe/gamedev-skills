# Suavização, molas, ângulos e ordem do frame

As fórmulas e a tabela de alvo móvel foram conferidas em 01/12/2026 por uma simulação
com `dt` sorteado entre 1/120, 1/60 e 1/30 s. Isso confirma a matemática, **não** uma
câmera em uma engine.

**Sumário:** o que suavizar · exponencial · alvo em movimento · mola crítica · escolher ·
limite sem tranco · ângulos · ordem do frame · jitter · atraso

## O que suavizar

- **Em geral, não suavize o input de olhar.** Suavize foco, composição e volta.
- `x = lerp(x, alvo, 0.1)` **por frame** muda com o FPS. Após 0,5 s, resta 20,59% a 30
  FPS, 4,24% a 60 e 0,05% a 144.
- `lerp(x, alvo, taxa·dt)` ainda é aproximado e pode passar de 1.
- Os pesos 0,01, 0,1 e 0,5 de Eiserloh valem **a 60 FPS**. Não os use por frame com FPS
  variável. Multiplicar pela escala de tempo resolve pausa e câmera lenta, mas não iguala
  FPS diferentes.

## Exponencial

Com taxa `λ` em 1/s:

```text
x1 = g + (x0 − g)·exp(−λ·dt)
λ  = ln(2) / meia_vida
```

Depois de `τ = 1/λ`, resta cerca de 36,8%. Com meia-vida de 0,1 s e alvo parado, resta
**3,125% após 0,5 s em qualquer FPS**. Sem alvo móvel, dividir `dt` em passos menores
não muda o resultado.

## Alvo em movimento

**A fórmula acima só é igual em qualquer FPS se o alvo ficar parado durante o passo.** Se
ele andar em linha reta de `g0` a `g1`, use `u = (g1 − g0)/dt`:

```text
x1 = g1 − u/λ + (x0 − g0 + u/λ)·exp(−λ·dt)
```

O atraso com velocidade constante é `u/λ`. **Adicionar velocidade para zerar esse
atraso é previsão** e pode aumentar o ruído.

Teste com velocidade de 5 u/s, `dt` variando, `λ = 10/s` e `ω = 20/s`:

| Filtro | Atraso, em unidades |
|---|---:|
| Exponencial usando só a posição final do alvo | 0,42–0,46 |
| Exponencial com trajeto reto no passo | **0,500 constante** |
| Mola crítica usando só a posição final | 0,42–0,46 |
| Mola crítica com trajeto reto no passo | **0,500 constante** |

Vale só para movimento reto e constante dentro do passo, com `dt` certo. Curvas,
aceleração e horários errados ainda geram erro.

- Se `dt ≤ 0`, não divida nem avance.
- Em corte, respawn, mudança de origem ou salto inválido, **reinicie ou mova juntos**
  posição, velocidade e histórico.
- Uma trava contra frames longos deve usar o mesmo tempo no alvo e no filtro.

## Mola crítica

Com alvo parado: `x'' = ω²(g − x) − 2ω·x'`. Use `ω` em 1/s, não em Hz. Para
`d0 = x0 − g` e `j = v0 + ω·d0`:

```text
E  = exp(−ω·dt)
x1 = g + (d0 + j·dt)·E
v1 = (v0 − ω·j·dt)·E
```

Partindo do repouso, resta `(1 + ωt)·exp(−ωt)`: 50% em `ωt ≈ 1,678`, 10% em 3,890 e 1%
em 6,638. Com a conversão de Holden, `ω = 2·ln(2)/meia_vida`; o tempo real até a metade
fica cerca de **1,21 × meia_vida**.

Com alvo em linha reta, o atraso é `2u/ω`. Para integrar o trajeto, use
`e0 = x0 − (g0 − 2u/ω)`, `w0 = v0 − u` e `j = w0 + ω·e0`:

```text
E  = exp(−ω·dt)
x1 = g1 − 2u/ω + (e0 + j·dt)·E
v1 = u + (w0 − ω·j·dt)·E
```

*Uncharted 3* escolheu mola crítica para evitar oscilação. Mesmo assim, ela **pode
passar do alvo** se começar com velocidade suficiente.

## Escolher

- **Exponencial:** simples, mas a velocidade muda de repente quando o alvo salta.
- **Mola:** mantém a velocidade, mas atrasa mais. Para o mesmo atraso em rampa, use
  `ω = 2λ`.
- Ajuste pelo **movimento na tela**, por eixo. Separe horizontal, vertical, entrada e
  saída. Valores diferentes para entrar e sair criam histerese, de propósito ou não.

## Limite sem tranco

Se a câmera passar do erro máximo, coloque-a no limite e remova **só a velocidade que
aumenta o erro**. Se mantiver a velocidade para fora, ela vibra ao sair do limite.

## Ângulos

- Menor diferença: `delta = atan2(sin(alvo − atual), cos(alvo − atual))`.
- Mantenha o yaw contínuo na mola: `alvo_local = atual + delta`. Normalize só no fim, se
  a velocidade continuar igual. Perto de ±180°, mantenha o lado anterior com histerese.
- Para misturar yaws com pesos, some `peso·(cos, sin)` e use `atan2`. Se o vetor ficar
  curto, as direções se opõem: **não confie no resultado**. Mantenha a direção, escolha
  uma rota ou corte. *God of War* clássico usava vetores 2D e avisava esse caso.
- Com quaternions, troque `q` por `−q` se o produto for negativo e controle o roll.
  Nenhum método escolhe sozinho a rota de 180°.

## Ordem do frame

1. Leia o input com horário. Aplique yaw e pitch para o personagem já usar a nova
   direção.
2. Simule. Guarde o estado anterior e o atual dos passos fixos.
3. Gere a pose visual **no instante do desenho**, com a mesma interpolação para
   plataforma, corpo e âncora da câmera.
4. Avalie a animação básica e a plataforma. Use uma âncora **estável**, não um osso
   alterado por aim IK.
5. Calcule rig, alvo e composição. Depois, colisão, oclusão e limites.
6. Calcule a mira e aplique IK. Se o IK mexer na âncora da câmera, há um ciclo: remova
   a dependência ou defina um atraso. **O tiro não deve mudar se o IK visual falhar.**
7. Aplique efeitos, verifique de novo near plane e colisão e atualize a mira **se ela
   mudou**. Congele a câmera final. Retícula, marcadores, tiro e imagem usam os mesmos
   dados ou convertem os tempos de forma explícita.
8. Desenhe. Em um corte, reinicie motion blur, TAA e outros efeitos que usam frames
   anteriores.

Para a câmera manual, atualize **depois** de mover o alvo. Pôr a câmera no fim do frame
não resolve tudo: um dado da física ainda pode pertencer a outro instante.

## Jitter

Jitter aparece ao misturar posições de instantes diferentes ou ao atualizar câmera e
alvo em ritmos diferentes.

- Com passo fixo, desenhe a mistura do estado anterior e atual com
  `alpha = acumulador/passo`. Isso atrasa, mas o atraso é constante. Extrapolar reduz o
  atraso e erra em acelerações fortes.
- **Interpolação da física e filtro da câmera são coisas diferentes.** Evite filtros em
  sequência.
- Grave um gráfico com horários e teste FPS irregular. Teste câmera, alvo, física e
  animação separadamente. Comece por um marcador fixo na câmera, depois um objeto com
  velocidade constante, uma câmera simples, o personagem e a animação.

## Atraso

`1/λ` e `2/ω` medem o atraso do **seguimento em rampa**. Não medem o tempo entre input e
imagem. Meça separadamente dispositivo, espera, simulação, interpolação, filtro, desenho
e tela. **Não some os piores casos.** Só mantenha uma suavização mínima no olhar se ela
melhorar a tarefa com FPS irregular e comandos rápidos.

Dois estudos de mira em primeira pessoa mostram que latência menor melhora o desempenho:
um com 8 jogadores habilidosos e outro com 39 pessoas. **Nenhum mediu a suavização de
uma câmera em terceira pessoa.** A pesquisa não encontrou um limite universal de
damping, velocidade, aceleração ou atraso.
