# Colisão e oclusão

O cálculo do raio do near plane foi refeito em 01/12/2026. O que não cita uma fonte é
uma recomendação de engenharia. O pseudocódigo não foi testado em uma engine.

**Sumário:** dois problemas · detectar paredes · raio do near plane · algoritmo mínimo ·
antecipar · oclusão · objetos finos · fade e cutaway · personagens e objetos móveis ·
onde as fontes discordam · testes

## Dois problemas

- **Colisão:** a câmera cabe naquele lugar?
- **Oclusão:** o jogador consegue ver o que importa?

Use regras separadas. Por exemplo, um poste pode não mover a câmera, e folhas podem
esconder o personagem sem bloquear a câmera.

## Detectar paredes

| Método | Vantagem | Problema |
|---|---|---|
| Um raio | Simples e barato | Passa por frestas e alterna entre bater e não bater |
| Vários raios | Cobrem melhor a imagem | Ainda deixam espaços entre eles |
| Esfera | Dá volume à câmera | Pode aproximar demais |
| Caixa orientada ou pontos extras | Cabem melhor no near plane | São mais complexos |
| Malha só para a câmera | Simplifica o cenário | Precisa acompanhar cada mudança da fase |

**Objetos visíveis fora da colisão ainda aparecem por dentro.** Depois, avalie histórico,
filtro por material e testes espalhados entre frames, se puder aceitar o atraso. Um
cilindro pode bastar sem risco no piso ou no teto.

## Raio do near plane

A esfera precisa alcançar os **quatro cantos** do near plane. Com projeção simétrica,
distância `n`, FOV vertical `v` e proporção `a`:

```text
r = n·√(1 + tan²(v/2)·(1 + a²)) + margem
```

Sem a margem, em 16:9, o raio é **1,522·n** com `v = 58,7°`, **1,744·n** com 70° e
**2,272·n** com 90°. Recalcule na mira, no sprint, na tela dividida e em outras
projeções.

Aumentar a distância do near plane pode ser mais simples, mas corta mãos, rostos e
objetos próximos. Martel concluiu que isso seria mais simples que dar volume à câmera
**no jogo dele**.

## Algoritmo mínimo

```text
ideal = calcular_rig()
pivot = mover_pivot_com_volume(ponto_seguro_do_personagem, pivot_desejado)
se nao houver pivot seguro: usar plano B

direcao, comprimento = direcao e tamanho de (ideal − pivot)
# trate direcao nula e volume ja sobreposto no inicio
L = sweep(pivot, direcao, raio, comprimento, mascara_da_camera)
L = reduzir se houver sobreposicao; se ainda houver, usar plano B

se L < atual: atual = L; tempo_livre = 0          # seguranca na hora
senao:
    tempo_livre += dt
    se tempo_livre >= espera: atual = aproximar(atual, L, taxa_de_volta, dt)
candidata = pivot + direcao·min(atual, L)

# depois de TODO filtro, blend e efeito que muda a pose ou a projecao:
final = validar_caminho_e_volume(pivot, candidata, camera_anterior)
se final ainda for invalida: plano B              # nunca aceite em silencio
```

- **Aproximar é imediato; voltar é suave.** Uma espera e uma taxa separada evitam idas e
  vindas.
- **O pivot também pode estar na parede.** Parta de um ponto seguro do personagem e use
  volume até o ombro.
- O resultado de um sweep que já começa sobreposto muda com a engine. Faça uma consulta
  de sobreposição.
- Use uma margem pequena e estável. Uma margem grande pode fazer a câmera pulsar.
- **Um blend entre duas câmeras seguras pode atravessar uma parede.** *Uncharted 3* tinha
  esse problema, e a equipe propunha uma verificação final. O shake vinha depois da
  colisão e, se fosse grande, podia causar o problema de novo.
- *Uncharted 3* usa uma mola crítica depois da colisão, mais firme no combate.

**Plano B:** escolha antes entre ponto seguro, pose anterior se ainda válida, câmera
planejada, fade do personagem ou corte. Registre cada uso.

## Antecipar

A correção imediata causa um salto. **Reduza a distância antes do contato:**

- **Leques:** *Uncharted 3* usa dois leques de esferas, um horizontal e um vertical, para
  mover ou virar a câmera para o espaço livre.
- **Whiskers:** sondas laterais percebem um obstáculo antes que ele esconda o
  personagem. Dê mais peso às sondas próximas do centro e aos obstáculos que chegarão
  antes. Limite o yaw e use histerese no **lado escolhido**. Se os dois lados estiverem
  bloqueados, aproxime ou use fade.
- **Cada obstáculo deve aproximar a câmera ou fazê-la contornar, não os dois.** Um
  protótipo da Daedalic usa essa regra.
- Se o **jogador gira para a parede**, mantenha a rotação e aproxime a câmera. Só use o
  desvio automático quando não houver input contrário.
- Em **colinas**, mova na vertical, não para o lado. Identifique-as pela normal. Com uma
  parede **atrás** da câmera, use uma sonda para trás e aproxime.
- Em **portas**, campos de atração podem ajudar, mas forças opostas oscilam em
  corredores. Use-os só na direção certa e com suavização.

Você pode espalhar sondas de antecipação entre frames. **A verificação final precisa
rodar em todo frame.**

## Oclusão

Teste cabeça, tronco, pés ou a **silhueta que importa**. Combine porcentagem visível,
duração e importância do personagem, mira, atacante e plataforma. **Testar só o centro
não basta.**

- Use um tempo mínimo para ignorar passagens curtas e outro para evitar trocar entre
  obstáculos. Separe a suavização de entrada e de saída.
- O jogador pode esconder o personagem de propósito? Martel não corrige esse caso;
  Haigh-Hutchinson não permite. Escolha entre **autonomia** e **visão garantida**.
- Em cenas que cobrem toda a tela, como uma cascata de areia, Nesky usa um corte.
- Há pesquisa com GPU que prevê oclusões e move a câmera. É uma opção avançada. A
  pesquisa desta skill leu só o resumo.

## Objetos finos

- Deixe colunas finas passarem por um instante na frente, sem contorná-las. **Mesmo
  assim, a câmera não pode entrar nelas.** "Fino" não significa "ignorar".
- Avalie a área na tela, as amostras bloqueadas e a duração. Para objetos pequenos que
  podem chegar ao near plane, use fade individual ou collider próprio.
- Agrupe grades e folhagens para evitar centenas de fades.

## Fade e cutaway

- Use histerese por objeto, transições contínuas e uma volta suave.
- Mantenha visíveis o chão de apoio, paredes úteis e interações. **Nunca esconda uma
  cobertura se isso enganar o jogador sobre a colisão.**
- Dither pode cintilar, e transparência pode ser desenhada na ordem errada. Teste no
  aparelho mais fraco.
- Contornos mostram o personagem, mas nem sempre a distância, a altura ou o chão livre.
- **Em PvP, fade e contorno podem revelar inimigos.** O servidor não deve enviar
  informações que o jogador não pode ter.

## Personagens e objetos móveis

- Bater em cada personagem pode fazer a câmera tremer. Para os pequenos, comece com fade
  ou espaço pessoal. Para os grandes, use um collider simples.
- Para portas e plataformas, teste a colisão na posição **mostrada na tela**. Uma porta
  que fecha pode separar a câmera do jogador: volte ao lado do jogador.
- Depois de teleporte ou streaming, valide a pose e reinicie o histórico.

## Onde as fontes discordam

| Questão | Posições |
|---|---|
| Colidir ou evitar | Vários projetos usam volume. *God of War* clássico evitava colisão por causa dos trancos e usava câmeras planejadas, o que **não serve direto para câmera livre** |
| Aproximar ou usar fade | Um desenvolvedor critica aproximar, porque distrai e cobre a visão, e prefere distância fixa e contornos. *A Hat in Time* usa fade e silhueta |
| Volume ou near plane | Haigh-Hutchinson recomenda volume. Martel achou depois que mudar o near plane seria mais simples no jogo dele |

Não foi encontrada uma comparação controlada entre aproximação, fade e whiskers. As
fontes também não dão um raio, número de sondas, espera, taxa ou custo que sirva a
todos os jogos.

## Testes

- Canto, porta que fecha, corredor, coluna, teto, colina, água, objeto fino, parede
  móvel e volume já sobreposto.
- Pivot na parede, jogador encostado, giro rápido contra a parede e parede atrás.
- Blend, shake, sprint e mira encostados em uma parede, em cada proporção de tela.
- Teleporte, respawn, streaming, hordas e chefes grandes.
- Registre frames com near plane inválido, maior entrada na parede, usos do plano B,
  saltos, trocas de lado e tempo escondido. **Veja cada cenário, não só a média.**
