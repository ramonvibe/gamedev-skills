# Simulação, integração e FPS

**Sumário:** passo fixo · integração · erro do pulo · código que depende do FPS ·
arredondamento · picos de frame · testes

## Passo fixo

Prefira uma simulação em passos iguais e interpole **só a imagem**. Um modelo comum:

```text
acumulador = acumulador + min(tempo_do_frame, limite)
passos = 0
enquanto acumulador >= passo e passos < maximo_de_passos:
    anterior = atual
    atual = simular(atual, inputs_do_tick, passo)
    acumulador = acumulador - passo
    passos = passos + 1
se acumulador >= passo:
    aplicar_politica_de_atraso()   # descartar tempo ou deixar o jogo mais lento
fracao = limitar(acumulador / passo, 0, 1)
mostrar(misturar(anterior, atual, fracao))
```

- Simular mais devagar que o tempo real causa uma *spiral of death*: cada frame fica
  mais atrasado. Deixe folga, limite os passos e **escolha o que fazer com o atraso**:
  descartar tempo ou deixar o jogo mais lento. Meça quando isso acontece.
- Dividir passos variáveis ajuda, mas os restos e o arredondamento ainda mudam o
  resultado. Passos iguais ajudam a repetir um teste, mas não garantem o mesmo resultado
  em todas as plataformas.
- Depois de um teleporte, não interpole entre as duas posições.
- Se o jogo usa passo variável, defina o maior `dt` aceito e divida ou recuse valores
  maiores.

## Integração

Para **aceleração constante durante todo o passo**:

```text
pos = pos + v·dt + ½·a·dt²
v   = v + a·dt
```

Fora o arredondamento, isso é exato nos instantes calculados. Divida o passo ou use
outro método se a aceleração depende da posição ou velocidade, se muda no meio ou se há
colisão. O slide de Pittman traz uma expressão de erro acumulado para aceleração
variável, sem dizer a grandeza nem mostrar a dedução. **Não use essa expressão como
limite de erro.**

Um método aproximado em **passo fixo** pode ser uma boa escolha. Ajuste e meça o pulo no
tick real e mantenha esse tick: trocar 60 por 120 Hz muda a altura. Com passo variável,
ela muda durante o jogo.

## Erro do pulo

Contas refeitas com `h = 3`, `t_up = 0,4 s`, `v0 = 15/s`, `g = 37,5/s²`, impulso já
aplicado e maior altura em um passo:

| Integrador | 30 Hz | 60 Hz | 120 Hz | 240 Hz |
|---|---:|---:|---:|---:|
| Semi-implícito (velocidade antes da posição) | 2,750 | 2,875 | 2,938 | 2,969 |
| Explícito (posição antes da velocidade) | 3,250 | 3,125 | 3,062 | 3,031 |
| Exato para aceleração constante | 3,000 | 3,000 | 3,000 | 3,000 |

Quando o topo cai em um passo, o erro é cerca de `v0·dt/2`, para baixo no semi-implícito
e para cima no explícito. O método exato também pode **mostrar** menos altura se o topo
ficar entre passos; nesse caso, calcule o ápice contínuo.

## Código que depende do FPS

| Código ou regra | O que acontece | Correção |
|---|---|---|
| `vy += impulso·dt` em um pulo instantâneo | Menos impulso em FPS alto | Impulso já é mudança de velocidade: aplique **uma vez** |
| `v *= 0,9` por frame | Freia mais rápido em FPS alto | Se foi ajustado a 60 FPS: `v *= 0,9^(dt·60)`; ou use `exp(−k·dt)` |
| `lerp(atual, alvo, 0,1)` por frame | Após 0,5 s, falta 20,6% a 30 FPS, 4,24% a 60 e 0,18% a 120 | Use uma exponencial no tempo. A 60 FPS, 0,1 equivale a uma meia-vida de cerca de 0,110 s |
| Cortar o pulo a cada passo com o botão solto | O corte fica mais forte em FPS alto | Corte uma vez, ao soltar, ou use uma força calculada no tempo |
| Trocar de fase só no fim do passo | O efeito começa cedo ou tarde, ou nem acontece | Divida no instante da troca ou use tick fixo; teste o limite |
| Trocar a ordem de aceleração, limite e drag | Mudam a velocidade máxima e a parada | Documente a ordem e compare com uma referência |
| Timer de `0,1 s` com `>` ou `≥` | Pode aceitar 5 ou 6 ticks a 60 Hz | Use ticks inteiros com início, fim e ordem definidos |
| Ler o input só na simulação | Perde um toque curto ou o repete em vários passos | Use uma fila com horário e ID. O **hold** continua; o **toque** não se repete |
| Ler o input só ao desenhar, com física mais rápida | Atrasa ou perde toques | Receba eventos fora do render e atribua-os ao tick. Sem horário, registre a imprecisão |
| Colidir só no destino | Atravessa paredes e erra o pouso | Use sweep, momento do impacto ou subpassos, com repetições limitadas |
| Resolver contatos em ordem diferente | Desliza, perde o chão ou dobra velocidade | Plataforma → personagem → novos contatos; teste a ordem |
| Processar muitos passos atrasados | Input acelera, timers acabam ou o jogo trava | Limite, orçamento, política de atraso e telemetria |
| Usar a interpolação na física | Colisão e estado atrasam | Interpole só a imagem |
| Um evento de animação no render move o personagem | O impulso atrasa ou se repete | Crie o evento uma vez no tick da simulação; a animação reage a ele |

A suavização exponencial só mantém o mesmo resultado em FPS diferentes se o alvo ficar
**constante durante cada intervalo**.

## Arredondamento

Mesmo uma conta exata pode depender do passo se o estado for arredondado depois.
*Quake III* usa a média das velocidades na gravidade, mas arredonda a velocidade no fim
de cada comando para economizar rede. Ele divide comandos longos em partes de até 66 ms.
O modo de passo fixo, com 8 ms por padrão, vem **desligado**.

Uma simulação simplificada com `v0 = 270` e `g = 800`, arredondando `vy` a cada passo,
deu alturas de 44,89 a 54,59 u, conforme o passo. Sem arredondar, foi de 45,56 u. **Não
são alturas oficiais** do jogo, e o erro não cresce em uma só direção.

## Picos de frame

Em um estudo de 2026 com 31 pessoas, em um platformer 2D, picos nominais de 75 ms
causados pelas ações do jogador não reduziram o sucesso de forma significativa, mas os
de 150 ms ou mais reduziram. O pico de 75 ms mediu 91,5 ms. A suavidade percebida caiu
conforme o tamanho, e tarefas mais precisas sofreram mais. Dash, wall jump e planar não
foram testados. **Isso não torna 75 ms aceitável.**

## Testes

- Use 30, 60, 120 e 240 FPS, 59,94 Hz, frames irregulares, pausas e atraso acumulado.
  Mantenha o mesmo tick.
- Compare o **estado em cada tick**, antes da interpolação. A imagem pode aparecer em
  momentos diferentes.
- Grave input por **tempo ou tick**, nunca pelo número do frame. Inclua um toque inteiro
  entre dois frames, apertar e soltar no mesmo frame e várias ações no mesmo tick.
- Meça ápice contínuo e visível, tempo, distância, pouso, velocidade, parada, janelas e
  fases. Inclua movimentos mais curtos que um frame.
- Se usa passo variável, teste todo o intervalo aceito e confirme que o resto é dividido
  ou recusado.
