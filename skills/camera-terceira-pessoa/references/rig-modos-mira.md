# Terceira pessoa, ombro, transições e mira

As contas de erro de convergência foram refeitas em 01/12/2026. O restante sem fonte é
uma recomendação de design.

**Sumário:** custos · rig · pitch e distância · recentralização · modos · espaços
apertados · cortes e blends · parallax e tiro · testes

## Custos

- **Livre:** precisa de espaço para o ponto de giro e o braço da câmera. O corpo aparece
  de todos os ângulos. Crie regras para ameaças fora da tela e livre o centro do HUD.
- **No ombro:** use coberturas e cantos que funcionem dos dois lados. Pés, pose da arma,
  IK e transições precisam combinar. Mostre quando algo bloqueia o cano.
- A terceira pessoa média ajuda a ver os pés e julgar pulos. Saltos automáticos reduzem
  essa necessidade.
- Portas e salas em escala real podem parecer pequenas na tela. Ex-desenvolvedores
  citam a câmera e as cápsulas como causas. Em um projeto individual, um corredor passou
  de 5 para 12 módulos, aparentemente metros, também por grandiosidade e stealth. **Não
  copie esse número:** teste as passagens com a câmera do jogo.

## Rig

Guarde **yaw, pitch, roll, distância, dois offsets e FOV** ao redor de um ponto, em vez
de suavizar a posição final no mundo. Cada parâmetro precisa de um dono.

```text
camera = pivot + direita·ombro + cima·altura − frente·distancia
```

Nessa forma, todos os offsets giram com a câmera. Se o ombro deve seguir só o yaw ou o
pitch tem outro centro, calcule a hierarquia separadamente. Use uma **âncora estável da
cápsula**, não um osso animado. Teste também o caminho **personagem → ombro → câmera**,
porque o próprio ombro pode estar dentro da parede.

Uma hierarquia possível é origem para yaw → ombro para pitch → mão com altura própria →
câmera atrás. A altura da mão muda a posição do personagem na tela conforme o pitch. Os
offsets mostrados na documentação da Cinemachine são exemplos, não padrões.

**Tamanho na tela**, perto do centro:

```text
altura_na_tela ∝ altura_real / (distancia·tan(v/2))
```

Mantenha `distancia·tan(v/2)` para o personagem ficar do mesmo tamanho durante uma
mudança de distância e FOV. O fundo ainda muda, então isso **não garante conforto**.

## Pitch e distância

- Ao olhar para cima, uma câmera baixa tende a bater no chão. Aproxime **antes** do
  contato. Ao olhar para baixo, ela pode se afastar e mostrar mais chão.
- Defina distância e FOV em função do pitch e combine os modificadores. Se dois sistemas
  mudarem o tamanho, a imagem pode "respirar".
- Martel usa uma curva para pitch e distância. *Uncharted 3* usa duas: uma para o alvo e
  outra para a posição da câmera.
- Reduza a velocidade perto do limite de pitch. **Não ignore o input na direção
  contrária.** Perto de ±90°, evite ambiguidades de Euler.
- Para usar a regra dos terços, desloque o quadro sem girar a câmera sobre si mesma.
  Teste a direção do stick. Em *Journey*, o deslocamento atrapalhava o stick e só aparecia
  parado. A montaria em *Shadow of the Colossus* é um exemplo contrário, porque o
  stick tem outra função.

## Recentralização

```text
se houver input de olhar:
    aplicar deslocamento do mouse OU velocidade do stick * dt
    cancelar ou reduzir a ajuda; reiniciar a espera
senao se ajuda permitida, espera terminada e personagem andando:
    alvo = direcao efetiva, ignorando velocidade pequena
    mover yaw pelo menor arco, com limite de velocidade e aceleracao
```

- **Mouse é deslocamento; stick é velocidade.** Não multiplique o mouse por `dt` de novo.
- Siga a **velocidade efetiva**, e não só o input. Correr contra uma parede não deve
  virar a câmera para ela.
- Separe espera, tempo de retorno, velocidade e opção de desligar. Ao andar em direção à
  câmera, reduza ou bloqueie a ajuda para evitar círculos.
- Não comece uma dica assim que o jogador soltar o stick. Pare dicas já cumpridas para
  não atrapalhar a exploração.
- *Uncharted 3* gira a câmera sozinha ao explorar, mas não no combate. Isso combina com
  a **mira manual** dele; melee com alvo pode precisar de outra regra.

## Modos

Use uma base para exploração e adicione só o necessário para melee, lock-on, mira,
escalada, sprint ou área. Cada modo precisa de dono, prioridade, condição de entrada,
saída e histerese.

- **Sprint:** mostre mais espaço na direção efetiva antes de mudar distância ou FOV.
  Não se afaste em corredores ou quando inimigos ficarem pequenos demais.
- **Subidas e bordas:** olhe para o terreno à frente. A normal sob os pés oscila. Perto
  da borda, suba e incline a câmera antes da queda. Em *Journey*, a câmera mostra
  primeiro o destino e depois o pouso. Saltos curtos não precisam dessa mudança.
- **Combate:** priorize o ataque que exige resposta, o personagem e o chão próximo. Antes
  de mover a câmera, tente som, indicadores ou coordenação da IA.
- *Uncharted 3* tinha 31 tipos de câmera. A de acompanhamento ficava ativa mais da
  metade do tempo e era a mais difícil. **Isso mostra o custo, não quantas usar.**

## Espaços apertados

Reduza distância e deslocamento do ombro, teste o outro ombro com histerese e ajuste a
altura ou o pitch. Se o corpo tapar a visão, use fade parcial ou uma câmera planejada.

Trocar de ombro sozinho muda a mira e o que o jogador vê na cobertura. Durante a mira,
bloqueie a troca ou peça input, salvo em uma emergência bem sinalizada.

## Cortes e blends

- Misture orientação, alvo no mundo e alvo no espaço da câmera. Misturar só as posições
  finais pode atravessar o personagem. Martel também interpola posição, rotação e FOV em
  casos comuns, usando o menor tempo de entrada ou saída. **Teste todo o caminho** com a
  colisão final.
- Copie o estado anterior ao ativar outra câmera. Para interromper um blend, comece pela
  **pose atual**, não pela origem antiga.
- Martel considera corte, e não blend, acima de **90°** de diferença. Nesky usa uma regra
  de cinema com **30°** para evitar cortes parecidos demais. São decisões diferentes.
- **Nunca inverta de repente a direção do controle.** Mantenha a anterior enquanto o
  stick estiver pressionado, até nova direção ou um tempo definido. Se preferir, faça
  uma transição. Teste áreas sobrepostas: elas podem levar a câmera e o jogador de volta.
  Martel não viu o mesmo problema em blends contínuos, pois os jogadores se adaptavam.
- Para a mira, *Uncharted 3* resolve a colisão **sem mudar o ângulo** e mantém o centro
  da tela durante o blend.

## Parallax e tiro

Câmera e arma saem de lugares diferentes. Quase em paralelo, com distância lateral `s` e
convergência em `D`, o erro no plano `d` é:

```text
erro = s·|1 − d/D|
```

Com `s = 0,5 m` e `D = 50 m`, o erro é 0,40 m a 10 m e 0,45 m a 5 m. Com `D = 10 m`, ele
é 0,25 m a 5 m. **Mirar sempre em um ponto distante não acaba com o parallax.**

Método para adaptar às regras do jogo:

```text
C, F = posicao e direcao da camera usada; M = cano; H = mao ou ponto seguro
inicio = C + F·max(0, dot(ponto_do_personagem − C, F))   # ignora o que esta atras
desejado = primeiro impacto desde inicio, ou C + F·alcance

se H→M estiver bloqueado: aplicar a regra de cano bloqueado e avisar
senao se desejado nao estiver em um cone valido do cano:
    usar a regra de alvo proximo; nunca girar a arma para tras
senao: testar M→desejado e aplicar a regra do obstaculo
```

- Esse início evita objetos atrás do personagem, mas pode pular algo muito próximo em
  ângulos extremos. Teste a proximidade separadamente.
- *Monday Night Combat* verifica **mão → cano**, **câmera → mundo** e **cano → alvo**.
  Mover a retícula para o impacto real confundiu os jogadores. Prefira uma retícula
  principal estável e, se útil, um **segundo marcador** no bloqueio.
- Naquele jogo, o terceiro teste ia até cerca de 7 m para evitar bloqueios injustos
  perto do alvo, mas ainda falhava com geometria baixa ou tiros de cima. **Não copie o
  valor nem essa regra em jogos competitivos sem testes.**
- Projéteis lentos precisam de trajetória própria. Dispersão e armas que atravessam
  objetos precisam de regras claras. Aim IK melhora a pose, mas **não decide o acerto**.
- **Online:** o servidor confirma origem, direção, tempo e obstáculos. Não aceite só o
  ponto de impacto enviado pelo cliente.

## Testes

- Portas, cantos, tetos, escadas, quedas e o outro ombro com câmera livre e parada.
- Limite de pitch, yaw perto de ±180°, andar para a câmera e correr contra uma parede.
- Troque de modo durante movimento, blend, queda, morte e teleporte, segurando o stick.
- Compare câmera, cano, cobertura e impacto, de perto e de longe, em todos os FOVs.
