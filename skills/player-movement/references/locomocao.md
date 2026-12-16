# Locomoção: arranque, freio, inversão, giro e momentum

Modelos, razões e sensações são deduções de engenharia, não faixas comprovadas.
"Para cima" é positivo. `g` é sempre o valor positivo da gravidade.

**Sumário:** modelos · regra de velocidade · o que medir · sensações · giro ·
velocidade acima do limite · diagonais · testes

## Modelos

| Modelo | Até o alvo | Parada | Resultado típico |
|---|---|---|---|
| **Linear** | `t = v/a` | `t = v/d`; `s = v²/(2d)` | Tempo finito, fácil de prever e testar |
| **Exponencial**, `dv/dt = k(v_alvo − v)` | `t90 = ln(10)/k`; `t95 ≈ 3/k` | `s ≈ v/k` | Começa forte e demora a terminar; precisa de um limite para parar |
| **Aceleração + drag**, `dv/dt = a − kv` | `v_max = a/k` | Depende de `k` | Mudar `a` **ou** `k` também muda a velocidade máxima |
| **Por faixas de velocidade** | Soma dos `Δv/a` | Igual, por faixa | Separa o arranque do ganho final |

- **Inversão linear:** `t = v/a_inv + v/a`. Skid ideal: `v²/(2·a_inv)`. Comparada com
  um estudo, essa conta acertou bem os tempos, mas errou mais o skid. Use-a para
  diagnóstico, não no lugar da medição.
- **Cauda longa:** a fricção proporcional à velocidade quase nunca chega a zero. Use
  uma velocidade mínima no cálculo ou um limite para parar. O código publicado de
  *Quake III* usa uma velocidade mínima.
- **Aceleração por projeção:** em *Quake III*, o limite vale só para a velocidade **na
  direção desejada**. Por isso, mudar a direção permite passar da velocidade máxima
  (strafe jump). O código tem uma alternativa sem esse efeito, desligada com o
  comentário de que a sensação era ruim. Teste a física correta **e** a sensação.

## Regra de velocidade

```text
alvo = limitar_modulo(input, 1) * v_max
se |alvo| ≈ 0:                  taxa = desaceleracao
senao se v aponta contra alvo:  taxa = inversao
senao se |v| > |alvo|:          taxa = retorno_do_excesso
senao:                          taxa = aceleracao
se no_ar: taxa = taxa * autoridade_no_ar   # pode mudar para cada taxa
v = mover_ate(v, alvo, taxa * dt)          # nunca passa do alvo
```

Em 2D livre ou 3D, "contra o alvo" precisa de uma regra contínua, como o produto
escalar, ou de partes paralela e perpendicular separadas. Um limite rígido de ângulo
pode causar um salto perceptível.

Teste **soltar** e **inverter** separadamente. Em *Super Meat Boy*, soltar freia quase
na hora, mas inverter gera um skid longo. Quem mediu o jogo interpreta isso como
controle exato com punição para quem inverte em vez de soltar.

## O que medir

1. `t_parar / t_acelerar`: separa inércia de arranque lento.
2. `distância_de_parada / largura_da_plataforma`: mostra o risco real de escorregar.
3. `t_inverter / t_parar`: mostra se vale soltar antes de inverter.
4. `a_ar / a_chão` **e** o deslocamento em um pulo. Partindo do repouso, sem chegar à
   velocidade máxima, `Δx = ½·a_ar·T²`. Com o mesmo multiplicador, um pulo longo
   permite corrigir muito mais.
5. `distância_visível / v_max`: segundos para ler o que vem à frente. Em *Canabalt*,
   eram 480 px / 800 px/s = 0,6 s. O autor chegou a esse valor por tentativa.
6. Tempo e raio da curva. Com velocidade e giro constantes, `r = v/ω`.
7. `t_resposta / duração_da_ação`: atraso demais parece atraso, não peso.

## Sensações

São hipóteses iniciais. Os jogadores podem usar a mesma palavra para problemas
diferentes. Não há estudo que ligue faixas de tempo a essas palavras.

| Sensação | Sinais prováveis | Por que funciona | Quando falha |
|---|---|---|---|
| **Snappy** | Reação cedo, parada e inversão curtas | O resultado fica perto da intenção | Pode ficar brusca com stick ou câmera presa ao corpo; pés deslizam |
| **Heavy** | Resposta inicial rápida; momento, queda ou recuperação têm custo | A massa aparece no compromisso | Custo antes da reação parece atraso |
| **Floaty** | Muito tempo no ar, pouca mudança perto do topo ou pouso fraco | O jogador passa muito tempo sem apoio | Pode ser excelente se for intencional e tiver bom controle no ar |
| **Slippery** | Parada longa, inversão lenta e velocidade anterior com muito peso | A posição final é difícil de prever | Em gelo, corrida ou momentum, precisa ser legível e combinar com a fase |

Em *Celeste*, superfícies frias multiplicam as taxas do chão por 0,3 e mantêm a
velocidade máxima. Esse tipo de gelo reduz o controle, não aumenta a velocidade.

O **espaço** também faz parte do ajuste. Objetos próximos demais podem deixar um bom
movimento desajeitado; objetos distantes demais tornam o ajuste sem importância. Um
resultado pode ser reproduzível e ainda parecer aleatório se houver muitos estados ou
se eles ficarem pouco visíveis.

## Giro

Controle **posição e rotação separadamente**. Girar o corpo rápido demais não dá mais
controle da posição e pode parecer irreal. Meça 45°, 90° e 180°, parado e correndo, com
stick parcial, a velocidade perdida e o raio. Com movimento relativo à câmera, teste
também a câmera girando. A pesquisa não encontrou uma curva completa de giro de um jogo
3D lançado.

## Velocidade acima do limite

Depois de um dash, rampa ou plataforma, escolha uma regra:

| Regra | Efeito |
|---|---|
| Cortar na hora | Apaga a recompensa e parece uma parede invisível |
| Manter | Pode crescer sem limite |
| Voltar aos poucos | Um meio-termo; teste se permite acumular velocidade |

*Celeste* usa 400 px/s² para voltar ao limite quando o input aponta na mesma direção, e
1.000 px/s² quando não há input ou ele é contrário (resolução de 320×180). Isso é um
exemplo da **relação**, não um padrão.

Para que uma opção de movimento seja usada, ela precisa valer a pena. *Titanfall* deu
velocidade ao wall-run porque correr na parede precisava ser melhor que correr no chão.

## Diagonais

Limite o vetor de input a 1, mas **não aumente valores menores**. Sempre normalizar
acaba com o controle analógico. Somar os eixos sem limite deixa a diagonal `√2` vez
mais rápida. No teclado, defina o resultado de teclas opostas: neutro, última tecla ou
prioridade fixa. Isso pode mudar a justiça em jogos competitivos.

## Testes

- Vá de 0 a 100% do input, e também de 25, 50 e 75% se for analógico. Registre `v(t)`,
  posição, t10, t50, t90, parada e inversão.
- Teste em cada superfície, partindo de velocidades abaixo, no limite e acima dele.
- Compare cápsula e modelo: se a cápsula para e o modelo não, o problema é visual.
- Meça a distância de parada na **menor plataforma real**, não só no plano de teste.
