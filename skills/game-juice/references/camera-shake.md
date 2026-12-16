# Screen shake, kick e mira

**Sumário:** escolher · trauma · ruído · distância · translação ou rotação · kick ·
mira · retorno · exemplos documentados · testes

## Escolher

- **Kick direcional** mostra de onde veio a força ou o recuo.
- **Ruído contínuo** mostra agitação. Misture pouco ruído com o kick para não
  esconder a direção.
- **Nenhum shake** pode ser melhor em ações frequentes, mira, VR, combate com muitos
  alvos e jogos calmos. Use pose, som e reação para manter o peso.

Escolha o significado do kick: força recebida, recuo do autor ou direção do golpe.
Os três podem funcionar, mas eventos iguais precisam seguir a mesma regra. Se o jogo
já tem um sistema de câmera, **some o efeito por ele**. Não crie outro sistema que
também escreva a pose.

## Trauma

Guarde um valor de 0 a 1, reduza-o com o tempo e use uma curva que cresça aos poucos:
`shake = trauma^p`. Assim, eventos pequenos quase não movem a câmera, mas uma
sequência pode ser percebida. Eiserloh propõe `p = 2` ou `3`, aumentos como 0,2 ou
0,5 e queda linear. É a recomendação de um desenvolvedor, não um teste com jogadores.

| Trauma | `p = 2` | `p = 3` |
|---|---|---|
| 0,30 | 9% | 3% |
| 0,60 | 36% | 22% |
| 0,90 | 81% | 73% |

Com queda linear, a **amplitude** chega à metade após 50% do tempo (`p = 1`), 29,3%
(`p = 2`) ou 20,6% (`p = 3`). A fórmula é `1 - 0,5^(1/p)`. Se mudar `p`, ajuste a
queda também. A duração total é `trauma_inicial / taxa`, por isso eventos fortes
duram mais. Para ter duração fixa, use um envelope por evento.

```text
ao_adicionar_shake(forca, origem, tipo):
    a = limitar01(forca * atenuar(distancia(referencia, origem)))
    # A soma nunca passa do limite. Com as adições do mesmo instante, a ordem não importa.
    trauma[tipo] = min(teto[tipo], 1 - (1 - trauma[tipo]) * (1 - a))

por_frame(dt_camera):
    soma = ZERO
    para tipo em tipos:
        trauma[tipo] = max(0, trauma[tipo] - queda[tipo] * dt_camera)
        s = trauma[tipo] ^ potencia[tipo]
        soma += amplitude[tipo] * s * ruido(semente[tipo], tempo_camera * frequencia)
    offset = limitar_suave(soma) * ajuste_usuario
    pose_final = combinar(pose_base, offset)     # nunca salve na pose_base
```

Crie tetos separados para que tiros comuns não usem todo o shake. Aplique o limite
**depois** de somar tudo e converter as unidades. Faça isso por jogador em tela
dividida. Com muitas fontes fracas, limite a soma ou use só as uma ou duas maiores.
O limite suave evita um tranco no máximo.

Confira também a colisão da **pose final**. Um deslocamento pode atravessar paredes
mesmo que a câmera base esteja em um lugar válido.

## Ruído

- Um valor aleatório por frame cria saltos e muda com o FPS: 120 FPS têm o dobro de
  posições por segundo de 60 FPS.
- Use ruído suave avaliado pelo **tempo**, com uma semente por eixo. Em FPS baixo, a
  curva é a mesma, mas há menos pontos. Deixe a frequência bem abaixo da metade do
  FPS mínimo para evitar aliasing.
- **Ruído Perlin comum vale zero nas coordenadas inteiras.** Se todas as amostras
  caírem nelas, o shake some. Use uma coordenada inicial fracionária e uma frequência
  que não fique presa à grade. Nem todo Perlin usa toda a faixa de −1 a 1, então
  normalize a saída.
- Saltos podem combinar com glitch, pane ou estilo retrô. Nesse caso, use
  *sample-and-hold* com taxa fixa em Hz.

## Distância

```text
u = limitar01((raio_max - distancia) / (raio_max - raio_min))  # raio_max > raio_min
atenuacao = u * u * (3 - 2 * u)                                # 1 perto, 0 longe
```

Isso evita cortes, mas não é uma simulação física. Decida se paredes e autoria mudam
o efeito. Em terceira pessoa, a distância até o **personagem** pode fazer mais
sentido que até a câmera. O som e o shake devem concordar sobre o que está perto.

## Translação ou rotação

- **Em 3D, a translação** move mais os objetos próximos e pode atravessar paredes.
  Já a **rotação em pitch ou yaw** desloca a mira. O **roll** preserva melhor o centro,
  mas inclina o horizonte e move as bordas. Menos erro na mira não garante conforto.
- Eiserloh prefere só rotação em 3D e as duas em 2D. Os desenvolvedores de
  *Uncharted 3* usaram ambas em 3D. **Escolha pela câmera, pela mira e pelo
  conforto.** Não foi encontrado um estudo que isole essa escolha fora de VR.
- Em pixel art, arredondar a posição pode causar tremor irregular. Escolha entre
  passos inteiros no estilo da arte e movimento menor que um pixel na imagem final.
- Deixe a HUD fora do shake, a menos que haja um motivo claro.

## Kick com mola

Esta solução exata da mola criticamente amortecida volta à base e dá o mesmo
resultado em qualquer FPS, nos mesmos instantes. `w` está em rad/s:

```text
ao_receber_kick(direcao, pico):
    v += direcao * (e * w * pico)       # e é aproximadamente 2,71828

atualizar_mola(dt):
    c = v + w * x
    k = exp(-w * dt)
    x, v = (x + c * dt) * k, (v - w * c * dt) * k
```

Partindo parada do zero, ela chega ao pico em `1/w` segundos. Com outro kick ativo, o
pico muda, então limite o total. O pico *visto* ainda depende do FPS, porque pode
cair entre dois frames. Com `w = 20` e pico de 6, o maior ponto mostrado foi 5,73 a
30 FPS e 6,00 a 60 FPS, mas as posições nos mesmos instantes foram iguais.

Para suavizar até um alvo **fixo**, use `fator = 1 - 2^(-dt / meia_vida)`. Um lerp
fixo por frame depende do FPS, e só multiplicar o fator por `dt` não resolve. Se o
alvo se move, é preciso tratar o movimento dele dentro do passo.

## Mira

Separe **a mira real**, **o recoil de jogo**, que muda a mira e precisa ser previsível
e balanceado, e **o shake visual**, que não muda o tiro. Em um yaw com FOV horizontal:

```text
erro_px = (largura / 2) * tan(shake) / tan(FOV_horizontal / 2)
```

Com 1.920 px de largura e 0,5° de shake, o erro é de cerca de **8,4 px** com FOV de
90° e **31,3 px** com 30°. Por isso, reduza o shake com zoom. Também é possível
projetar a mira real e mover a retícula, mover só a arma ou zerar o shake ao mirar.
Teste sempre alvo, retícula e tiro juntos. Se o shake mudar o tiro, isso precisa ser
uma regra intencional.

Em jogos competitivos, permita reduzir o shake sem alterar o recoil que faz parte do
equilíbrio. Desligar o efeito visual pode dar vantagem, então o modo com shake também
precisa ser justo.

## Retorno

- Some o efeito uma vez por frame, depois da câmera base. Se a engine obrigar a
  gravar a pose, tire o offset anterior antes que outro sistema a leia, mesmo após
  um erro.
- Decida o que acontece ao trocar de câmera, morrer, pausar ou carregar uma cena.
  Permita zerar `x`, `v` e trauma.
- Escolha entre tempo real, do jogo ou da câmera. Com o tempo do jogo, uma pausa
  global também congela o shake. Em replay ou modo foto, talvez ele precise parar.

## Exemplos documentados

São casos para entender a relação entre as camadas, **não valores para copiar**:

- *Nuclear Throne*, 30 FPS e 320×240, pistola: a câmera vai **6 px** para o lado
  oposto da mira e o shake aumenta em **4**. Esse valor é o máximo de pixels em cada
  direção e cai rápido. O projétil anda 16 px por frame, com desvio de 0–4°. O alvo é
  empurrado 3 px por frame, com 1 frame branco e 2 de reação. A arma recebe um
  `weapon kick` de 2. Os dados vêm de uma entrevista citada por terceiro.
- *Celeste* usa shake direcional no dash, com parâmetro `.2`. O arquivo consultado
  não define a unidade.
- Um desenvolvedor descreve golpes horizontais que movem a câmera para o lado e
  golpes para baixo que a movem para baixo por poucos frames. Isso dá peso sem deixar
  o golpe mais lento.
- *The Last of Us Part II* combina câmera próxima, shake, vibração e sangue. Em uma
  análise de outro estúdio, *God of War* (2018) usa menos shake para mostrar melhor os
  alvos, compensando com som, arcos, reações e hit stop.
- *Halo Infinite* ajusta shake, blur, efeitos de tela e speed lines de 0 a 100%,
  separadamente.

## Testes

Teste 30, 60, 120 e 144 FPS; um frame longo; 1, 10 e 50 explosões; câmera lenta,
pausa e hit stop; mira em vários FOVs; parede próxima; troca de câmera; tela dividida;
opção em 0%; 10 minutos de tiros; e retorno exato à pose base. Ao testar conforto,
deixe a pessoa parar quando quiser e não tente provocar mal-estar.
