# Valores documentados e conflitos

**São exemplos com contexto, nunca padrões.** Antes de comparar, converta distâncias para
alturas do personagem e tempos para segundos. Para janelas espaciais, use
`tempo = distância / velocidade`.

**Sumário:** tipos de evidência · locomoção · pulo · *Celeste* · coyote e buffer ·
outros valores · conflitos · não usar · fontes

## Tipos de evidência

**C**: código publicado ou texto do desenvolvedor. **M**: medição externa. **S**: fonte
secundária. **O**: opinião de profissional. **R**: só resumo ou trecho visto na busca.

A pesquisa, de 30/11 a 01/12/2026, leu **trechos relevantes**, nem sempre o documento
inteiro. Em **R**, só leu um resumo ou trecho da busca. As fontes não foram conferidas
de novo ao escrever a skill.

## Locomoção: três jogos

**M**, DiGRA/FDG 2016. `u` = altura do personagem. *Super Meat Boy* e *Limbo* foram
medidos em vídeo a 60 FPS. Os dados de Mario (*SMB1*) vêm da memória do jogo, coletados
por J. Aldrich. Os modelos têm erro informado e não são números oficiais.

| Medida | Super Meat Boy | Mario | Limbo |
|---|---:|---:|---:|
| Velocidade máxima (u/s) | 18 | 6 | 0,226–2,1 |
| Aceleração (u/s²) | 35 | 13,125 | transição de tempo fixo |
| Tempo até o máximo (s) | 0,516 | 0,457 | 0,06–0,2 |
| Tempo para parar (s) | **0,016** | 0,457 | 0,06–0,2 |
| Aceleração de inversão (u/s²) | 70 | 30 | – |
| Skid ao inverter (u) | **2,157** | 0,458 | 0,118 |
| Tempo de inversão (s) | 0,782 | 0,657 | 0,23 |
| Aceleração / inversão no ar (u/s²) | 35 / 70 | 13,125 / 30 | sem aceleração horizontal |

As fórmulas simples preveem inversões de 0,771 e 0,657 s e skids de 2,31 e 0,60 u para
*Super Meat Boy* e Mario. Só em *Limbo* a velocidade depende da inclinação do stick.

## Pulo: três jogos

**M**, mesmo estudo e escala:

| Medida | Super Meat Boy | Mario | Limbo |
|---|---:|---:|---:|
| Gravidade (u/s²) | 41 | 75 | 6 |
| Força para cima com o botão (u/s²) | – | 60, se `vy > 8` u/s | – |
| Velocidade terminal (u/s) | não identificada | 17,25 | não identificada |
| `vy` inicial (u/s) | 21 | 13,75–15,75, conforme a corrida | 1,78–2,47 |
| Altura máxima / mínima (u) | 5,554 / 2,211 | 5,287 / 1,475 | 0,529 / 0,392 |
| Duração máxima / mínima (s) | 1,05 / 0,467 | 0,967 / 0,4 | 0,85 / 0,65 |

## Celeste

**C**, código publicado do jogador e artigos de Maddy Thorson. A imagem lógica é
320×180, e os blocos têm 8 px. Velocidades em px/s e acelerações em px/s²:

| Parte | Valor e contexto |
|---|---|
| Corrida | 90; aceleração 1.000; taxas ×0,65 no ar, ×0,3 no chão frio; agachado, fricção de 500 |
| Acima do limite | 400 se o input aponta na direção da velocidade; senão, 1.000 |
| Pulo | 105; gravidade 900; sustentação até 0,2 s; +40 na direção do input |
| Hang | Gravidade pela metade com `|vy| < 40` e botão pressionado ou auto-jump |
| Queda | 160; com baixo pressionado, aproxima-se de 240 a 300 px/s² |
| Wall jump | 130 horizontal e 105 vertical; com input, saída forçada por 0,16 s |
| Wall slide | Limite de 20, que chega a 160 em 1,2 s |
| Dash | 240 por 0,15 s; nos horizontais e para cima, saída a 160 (componente vertical para cima ×0,75); cooldown 0,2 s; recarga bloqueada por 0,1 s; freeze de 0,05 s |
| Coyote | 0,1 s |

Contas para o tempo contínuo: 0–90 em 0,09 s no chão e cerca de 0,138 s no ar; inversão
em 0,18 e 0,277 s; parada em cerca de 4 px; hang adiciona cerca de 0,89 px. O dash
guarda a velocidade horizontal anterior se ela for maior e na mesma direção. A direção é
lida depois de uma espera da rotina, não no primeiro instante.

## Coyote e buffer

| Jogo | Coyote ou ajuda parecida | Tipo |
|---|---|---|
| *Celeste* | 0,1 s no código; uma wiki diz 5 frames | C / R |
| *Psychonauts 2*, chão | 0,20 s; gravidade a 25% nos primeiros 0,15 s | C |
| *Limbo* | Até 0,08 s; método não detalhado no trecho | M |
| *Canabalt* | 8 px extras nos prédios e hitbox deslocada. É **espaço**, não tempo | C |
| *Dead Cells* | Existe, sem duração informada | S |
| *Brawl*, técnica relacionada | Softhop até 4 frames depois da borda, sem jump squat; não é um parâmetro confirmado pelos desenvolvedores | S |

| Jogo | Buffer ou repetição | Tipo |
|---|---|---|
| *Braid* | 0,23 s antes do pouso; método e FPS não informados no trecho | M |
| *Super Mario Bros.* | 1–2 frames antes do pouso; FPS não informado | M |
| *Super Smash Bros. Brawl* | 10 frames, ou 1/6 s segundo a fonte; nem toda ação entra | S |
| *Super Smash Bros. Ultimate* | 9 frames (0,15 s a 60 por segundo), além de um buffer por hold | S |
| *Celeste* | Pressionar e segurar antes do pouso. **Duração não encontrada** | C |

Não foram confirmados valores para *Street Fighter 6*, *God of War* moderno, soulslikes,
*Hades*, *Hyper Light Drifter* ou *Enter the Gungeon*.

## Outros valores

- ***Psychonauts 2*** (**C**, valores aproximados; velocidades em cm/s, personagem com
  cerca de 125 cm). A gravidade é um multiplicador de um padrão **não informado**, então
  não dá para calcular a altura só com estes números:

| Fase | Início e gravidade | Fim normal | Ao soltar |
|---|---|---|---|
| Launch | 1.560 para cima, ×1,45 | `vy` de 175 para cima | 0,05 s |
| Float A | ×0,26 | 0,32 s | 0,09 s |
| Float B | ×0,26 | 0,08 s | – |
| Fall | ×1,50 | 0,08 s; depois, gravidade padrão | – |

- ***Canabalt***, versão Flash, 480×160 px (**C**): acelerações de 50, 30, 20 e 10, nas
  faixas 0–100, 100–250, 250–400 e 400–800 px/s. O texto escreve `pps`; aqui, foi
  interpretado como px/s². Tropeçar tira 30% da velocidade. O vão máximo é cerca de 2/3
  da velocidade horizontal. O pulo mantém 300 px/s por até 0,35 s, um tempo que cresce
  com a velocidade de corrida. Nos primeiros 0,08 s, usa 200 px/s para permitir pulos
  curtos.
- ***Quake III*** (**C**, unidades do jogo): velocidade 320, gravidade 800 e fricção
  `max(v, 100) × 6 × dt`. Os coeficientes de aceleração são 10 no chão e 1 no ar. O
  degrau vai até 18. Uma subida com mais de 10 na direção da normal sai do chão. A
  superfície é andável com `normal.z ≥ 0,7`, e o recorte da velocidade usa 1,001.
- ***Titanfall*** (**C**, entrevista editada): combinações chegam a 30 mph na escala do
  jogo, bem mais que o dobro do sprint. *Titanfall 2* também tratou quem começava o
  wall-run perto do topo e saía por cima da parede.
- **Latência antiga** (**M**, PS3/Xbox 360): no menu do PS3, 3/60 s em CRT e 5/60 s na
  plasma do autor. *Heavenly Sword* levou 7/60 s para atacar e 18/60 s para virar. *Halo
  3* levou 8/60 s para atirar e mover e 10/60 s para pular. *GTA IV* levou 12/60 s na
  plasma, ou 10/60 s após descontar 2/60 s da tela. *Genji* chegou a 6/60 s a 30 FPS.
  *Skate* parecia responsivo a 10/60 s, em parte porque agia antes do fim do gesto. O
  autor sugeria 4/60 s a 60 FPS, e 6/60 s, no máximo 8/60 s, a 30 FPS. **São valores da
  época.**

## Conflitos

Mantenha os dois lados. Não faça uma média entre jogos, unidades ou métodos diferentes.

| Tema | Conflito |
|---|---|
| Controle aéreo de Mario | Steve Swink diz que responde bem menos que no chão. O estudo traz os mesmos números nos dois. Não resolvido |
| Coyote de *Celeste* | 0,1 s no código; a wiki diz 5 frames. O arredondamento pode aceitar 5 ou 6, e a build final não foi medida |
| Super wall jump de *Celeste* | O autor lembra de cerca de 5 px; o código usa uma sonda de 3 px. Não resolvido |
| Tempo no ar | Derek Daniels sugere 0,70–0,80 s, medido à mão. Os pulos **máximos** do estudo duram 0,85–1,05 s. Os métodos são diferentes |
| Gravidade de Mario | Uma revisão usa 91,28 m/s²; o estudo, 75 u/s². As unidades são diferentes |
| Gravidade na queda | Mudar por fase e manter igual aparecem em jogos lançados |
| Liberdade de cancel | Muda com o público, o risco e o jogo |
| Latência | Muda com a tarefa, hardware, jitter e métrica |

As fontes cobrem mais platformers 2D, pela oferta de códigos e artigos. Não achar
valores para ação, shooters ou corrida **não mostra** que esses jogos não usam ajudas.

## Não usar

- 300 ms como meta de latência; 95–240 ms tirados de um resumo com soma inconsistente.
- Um coyote, buffer, antecipação ou tempo no ar universal.
- 0,08 s como buffer de *Celeste*: veio só de uma hipótese da busca.
- 4 frames como buffer de *Street Fighter 6*: veio de um comentário sem fonte.
- Números do Sonic Physics Guide, que não abriu, ou a afirmação de que a gravidade de
  Mario triplica no topo, que não foi confirmada.
- Os 3 ou 7 frames de jump squat em *Smash Ultimate*: a pesquisa não abriu a página
  desses números. Outra página da wiki confirma só que soltar o botão durante o jump
  squat faz um short hop.
- A quantidade de 30–40 ajudas de *Dead Cells* como prova de como cada uma funciona.
- 120 Hz em *Rocket League*: veio de um resumo automático que não foi aberto.

## Fontes

Código e textos de desenvolvedores:

- *Celeste*: [Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs),
  [perdão](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html) e
  [física](https://maddymakesgames.com/articles/celeste_and_towerfall_physics/index.html).
- [*Psychonauts 2*](https://www.doublefine.com/news/devin-article-raz-jump),
  [*Canabalt*](https://www.gamedeveloper.com/design/tuning-canabalt),
  [*Titanfall*](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right),
  [*Action Henk*](https://www.gamedeveloper.com/design/game-design-deep-dive-i-action-henk-s-i-jump-physics),
  [*Plague of Shadows*](https://www.gamedeveloper.com/design/shovel-knight-plague-of-shadows-mobility-design),
  [*Super Meat Boy 3D*](https://blog.playstation.com/?p=417022) e
  [*Dead Space*](https://www.gamedeveloper.com/design/-i-dead-space-2-i-s-bagwell-on-disempowerment-engineering-fear).
- *Quake III*: [movimento](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_pmove.c),
  [degraus](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_slidemove.c),
  [limites](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_local.h) e
  [configuração](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/g_main.c).
- [Equações do pulo, Pittman](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Pittman_Kyle_BuildingABetterJump.pdf),
  [cancels em *God of War*](https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design)
  e o [resumo da palestra da Criterion](https://gdcvault.com/play/1025383/Vehicle-Feel-Masterclass-Balancing-Arcade).

Estudos e medições:

- [Três platformers, 2016](https://dl.digra.org/index.php/dl/article/download/771/771) e
  [revisão sobre game feel](https://arxiv.org/pdf/2011.09201).
- [Picos de frame, 2026](https://web.cs.wpi.edu/~claypool/papers/spikes-fdg-26/paper.pdf) e
  [latência na navegação, 2022](https://web.cs.wpi.edu/~claypool/papers/nav-chi-22/paper.pdf).
- [iPhone e DS, 2010](https://www.csit.carleton.ca/~rteather/pdfs/fp2010.pdf),
  [toque e inclinação, 2017](https://www.csit.carleton.ca/~rteather/pdfs/ec2017.pdf)
  (resumo) e [dissertação sobre ajudas, 2026](https://gradex.staffs.ac.uk/wp-content/uploads/2026/04/5594_Assistance-in-Games-Emphasis-Games-Development-Project-Dissertation-Ryan-Lusty.pdf)
  (não revisada por pares).
- Só resumos: [atraso constante](https://repository.upenn.edu/handle/20.500.14332/36410),
  [outro trabalho do grupo](https://repository.upenn.edu/handle/20.500.14332/36434) e
  [controle e animação](https://zendy.io/title/10.1002/cav.1731).

Análises e guias:

- [Passo fixo](https://gafferongames.com/post/fix_your_timestep/),
  [suavização](https://howlingmoonsoftware.com/improved-lerp-smoothing/),
  [platformer 2D](http://higherorderfun.com/blog/2012/05/20/the-guide-to-implementing-2d-platformers/)
  e [código ou animação no movimento](https://theorangeduck.com/page/code-vs-data-driven-displacement).
- [Programar a resposta](https://www.gamedeveloper.com/programming/programming-responsiveness),
  [medir a resposta](https://www.gamedeveloper.com/design/measuring-responsiveness-in-video-games),
  [princípios de animação](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)
  e [motion warping](https://signalsandlight.substack.com/p/how-does-enemy-ranged-and-melee-combat).
- Steve Swink: [espaço](https://www.gamedeveloper.com/design/game-feel-the-secret-ingredient) e
  [sensação](https://www.gamedeveloper.com/design/principles-of-virtual-sensation).
- [Tempo no ar, Daniels](https://derek-daniels.squarespace.com/blog/2013/2/23/game-feel-part-2),
  [movimento em *Zelda*](http://troygilbert.com/deconstructing-zelda/movement-mechanics/),
  [esquiva em *Lies of P*](https://jmargaris.substack.com/p/dodging-in-the-lies-of-p-demo-kinda),
  [*Silent Hill 4*](https://www.gamedeveloper.com/design/the-scary-secrets-of-horror-design-from-silent-hill-4-the-room)
  e [jogos de corrida](https://www.gamedeveloper.com/design/implementing-racing-games-an-intro-to-different-approaches-and-their-game-design-trade-offs).
- Secundárias: [buffer](https://www.ssbwiki.com/Buffer) e
  [pulo](https://www.ssbwiki.com/Jump) e
  [coyote e short hop](https://www.ssbwiki.com/Coyote_jump) em *Smash*;
  [*Dead Cells*](https://80.lv/articles/dead-cells-hidden-tricks-that-make-the-game-feel-fair)
  e [resumo da palestra, em russo](https://dtf.ru/51865-kak-dead-cells-meshaet-vam-umeret);
  e [ataques em *The Last of Us Part II*](https://www.gamedeveloper.com/design/how-naughty-dog-defined-melee-attacks-and-behaviors-in-i-the-last-of-us-part-ii-i-).
