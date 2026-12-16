# 5.6 Câmera por CONTEXTO e por SENSAÇÃO (agnóstico de engine)

Escopo: complementa `02_camera.md`. Não repete colisão, smoothing, matemática de FOV, seleção de alvo do lock-on nem conforto geral. Aqui entra só o que é **específico** de cada contexto (1ª pessoa, 3ª pessoa free/orbit e OTS, lock-on, 2D, top-down/isométrica, fixa/rail) e de cada **sensação** desejada.

Legenda de evidência: **[P]** primária (dev sobre o próprio trabalho, doc oficial); **[E]** estudo (com N e limites); **[S]** secundária (reportagem, resumo, wiki); **[O]** opinião (crítico, jogador, dev sobre jogo alheio, teoria de cinema); **[I]** inferência minha. "(não aberto)" = só vi resumo/snippet de busca, a página não abriu (403, 404, truncada ou certificado inválido). Quando uma reportagem cita a fala direta do dev, marco **[P via S]**.

Regra de leitura: nenhuma sensação é garantida por uma técnica. Toda técnica abaixo é hipótese a testar com jogadores. Exemplos servem para explicar a técnica, não para recriar um jogo existente.

---

## 1. Primeira pessoa: horror vs shooter competitivo vs exploração/immersive sim vs parkour

### Takeaway
Em primeira pessoa, o gênero decide **quanto movimento de câmera não comandado** é aceitável: horror e parkour usam corpo e movimento para presença e vulnerabilidade, enquanto o competitivo remove quase tudo que atrapalhe a leitura e iguala FOV e aspect ratio entre jogadores. O caso documentado de parkour (*Mirror's Edge*) mostra que "mais corpo" exigiu **menos** head bob, FOV mais largo, um ponto de fixação e arte mais clara.

### Cited Findings
**Parkour / movimento rápido**
- *Mirror's Edge* (DICE): o head bob da build mostrada na GDC foi **removido**. O jogo passou a simular a posição dos **olhos**, não da cabeça. Um **ponto branco central** estabiliza o olhar; a ideia veio de bailarinas que fixam um ponto para girar sem enjoar, e pode ser desligado. As laterais da tela devem criar sensação de visão periférica. Nenhum número foi publicado. — [P via S] [Engadget, 2008](https://www.engadget.com/2008/07/17/how-mirrors-edge-fights-simulation-sickness/)
- Owen O'Brien (produtor sênior), GDC 2008: "simula os olhos, não a cabeça"; FOV "muito importante" contra desconforto; o FOV foi alargado. — [P via S, não aberto] [MTV News](https://www.mtv.com/news/1j3myl/ea-discusses-mirrors-edge-sickness-concerns-lack-of-color-green); [Engadget E3 hands-on](https://www.engadget.com/2008/07/17/joystiq-e3-hands-on-mirrors-edge/)
- A arte inicial "suja", típica de Unreal da época, causava simulation sickness rápida em alta velocidade, o que ajudou a empurrar a direção de arte clara. — [P via S, não aberto] [GamesRadar](https://www.gamesradar.com/games/action/mirrors-edge-originally-looked-like-every-other-unreal-game-in-2008-but-it-literally-made-people-sick-moving-very-fast-through-the-world-you-got-simulation-sickness)
- Em *Catalyst*, a EA diz que a câmera fica presa à cabeça do ator de mocap e que cada movimento precisa "ler bem" desse ângulo: primeira pessoa precisa ser **adaptada**, não traduzida da terceira pessoa. — [P via S, não aberto: página deu 404] [EA, "The World from Faith's Perspective"](https://www.ea.com/news/the-world-from-faiths-perspective)
- Tom Stafford (pesquisador), via Scientific American: braços/pernas visíveis e câmera sacudida interferem na propriocepção e "remapeiam o body schema". É interpretação de pesquisador, não experimento sobre o jogo. — [O de especialista, não aberto] [Scientific American, 2008](https://www.scientificamerican.com/blog/news-blog/a-video-game-thats-so-real-it-may-m-2008-11-18/)

**Horror em primeira pessoa**
- Thomas Grip (Frictional): comece pelo **tipo de horror** desejado, não por mecânica divertida; deixe o jogador se assustar sozinho pela imaginação; teste jogando você mesmo como jogador novo, "tarde da noite", em sessão longa. A primeira pessoa de *Amnesia* foi decisão central e precoce (nota do artigo, não fala de Grip). — [P via S] [Game Developer, "Four ways to design for horror"](https://gamedeveloper.com/design/four-ways-to-design-for-horror-from-i-amnesia-i-dev-frictional-games)
- Grip sobre *Alien: Isolation*: um monstro perde ameaça quando o jogador consegue examiná-lo de perto, o que "mata a imaginação". — [O de dev sobre jogo alheio, não aberto] [DSOGaming](https://www.dsogaming.com/news/frictional-games-dev-on-alien-isolation-horror-game-suffers-from-two-major-horror-design-issues)
- O monstro da água de *Amnesia* quase nunca aparece: respingos e indícios substituem o modelo (parte por falta de tempo). — [P via S, não aberto] [USgamer](https://www.usgamer.net/articles/monster-of-the-week-water-lurker-kaernk-amnesia-the-dark-descent-frictional-games-interview)
- Producer de *RE2* remake: "na primeira pessoa você vê o zumbi, mas não a si mesmo". É o argumento contra 1ª pessoa quando a sensação desejada é a **luta corpo a corpo** visível. — [P via S] [Wccftech](https://wccftech.com/resident-evil-2-remake-camera/)

**Competitivo**
- *Valorant*: FOV fixo de 103° segundo guias de terceiros, atribuído a um dev da Riot ("Classick"); suporte só a 16:9/16:10, com letterbox em ultrawide (sem vantagem periférica). Não encontrei texto da Riot com a justificativa de fairness. — [S] [TechRadar](https://techradar.com/news/valorant-interview-talking-the-tech-behind-one-of-pcs-most-competitive-shooters); [Prima Games](https://primagames.com/tips/best-valorant-field-of-view-fov-settings)
- *PUBG* criou servidores **só em primeira pessoa** para jogadores que consideram o peek de canto em terceira pessoa "inautêntico ou injusto". — [S, não aberto] [PC Gamer](https://www.pcgamer.com/pubg-first-person-servers/); [PCGamesN](https://www.pcgamesn.com/playerunknowns-battlegrounds/playerunknowns-battlegrounds-third-person-vs-first-person-mode)

**Estudos sobre perspectiva (não específicos de gênero)**
- VR, Gorisse et al. 2017: 1ª pessoa → interações mais precisas; 3ª pessoa → melhor consciência espacial. — [E, não aberto] [Frontiers in Robotics and AI](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2017.00033/epub)
- VR roleplaying, 2024: 1ª pessoa gerou mais **co-presença** que 3ª pessoa (dois grupos). — [E, não aberto, N não visto] [MIT DSpace](https://dspace.mit.edu/handle/1721.1/158130)
- Denisova & Cairns (CHI 2015) já estão em `02_camera.md`; testam imersão por perspectiva em RPG, não horror.

### Inferences
- [I] Matriz de camadas por gênero (default; tudo desligável conforme `02_camera.md`):

| Camada | Horror | Competitivo | Imm. sim / exploração | Parkour |
|---|---|---|---|---|
| Head bob | sutil, ligado a cansaço/medo | mínimo ou nenhum | sutil | evitar; usar olhos (caso *Mirror's Edge*) |
| Roll/tilt | lean manual; roll só em eventos | nenhum automático | lean manual | pequeno roll em wallrun, curto |
| Landing dip | marcado, pois peso = vulnerabilidade | pequeno, sem alterar mira | moderado | curto; não pode atrasar o próximo input |
| Corpo visível | mãos/lanterna, para ancorar | viewmodel compacto | mãos para interação | corpo inteiro, ponto de fixação |
| FOV | mais estreito pode restringir visão (testar enjoo) | fixo e igual ou slider com teto | médio | mais largo; kick curto em velocidade |
| Look-around livre | ação de risco (olhar para trás custa tempo) | instantâneo, sem aceleração imposta | livre | livre, mas animações podem guiar o olhar |

- [I] Especialista vs generalista: o generalista aplica bob/sway/shake iguais em tudo; o especialista começa da pergunta "a câmera está comunicando estado do corpo (horror, parkour) ou é um instrumento de medição (competitivo)?" e corta camadas que contradizem a resposta.
- [I] Modos de falha típicos: horror com câmera tão restrita que vira frustração de navegação; competitivo com recoil visual que move a câmera e esconde o alvo; parkour com câmera colada a osso animado (enjoo); immersive sim com FOV estreito em espaços pequenos (claustrofobia não intencional).

### Gaps
- Não achei talk primária de *Outlast*, *Alien: Isolation*, *Dying Light* ou *Doom* sobre bob/tilt/landing por gênero. Valores numéricos por gênero não foram encontrados.
- Não encontrei fonte primária da Riot sobre o motivo do FOV fixo; fairness é atribuição de guias.
- Nenhum estudo comparou diretamente 1ª vs 3ª pessoa **em horror** medindo medo.

---

## 2. Terceira pessoa (free/orbit e over-the-shoulder): action-adventure vs horror vs shooter vs plataforma 3D

### Takeaway
A distância, a altura e o ombro são escolhas de **qual relação** o jogador deve ver: personagem×inimigo (horror OTS), personagem×mundo (plataforma, ação), personagem×mira (shooter) ou o rosto/corpo do personagem (intimidade). Plataforma 3D é o contexto em que devs primários mais defendem **tirar** controle de câmera do jogador; horror e shooter puxam a câmera para o ombro; ação estilizada puxa para perto até o limite da jogabilidade.

### Cited Findings
**Horror OTS**
- Yoshiaki Hirabayashi (*RE2* remake): a câmera OTS dá "a luta intensa entre personagem e inimigo"; queria ver "o mordedor e o mordido" ao mesmo tempo. Câmeras fixas mostram os dois lados, mas são "mais afastadas e menos intensas". — [P via S] [Wccftech](https://wccftech.com/resident-evil-2-remake-camera/)
- Tsuyoshi Kanda: com a nova câmera o Licker usa o espaço 3D em 360°; com a câmera antiga ele "não pularia de ângulos diferentes". A mudança de câmera forçou retrabalho de inimigos e da apresentação do Licker. — [P via S] [Wccftech](https://wccftech.com/resident-evil-2-remake-camera/)
- *Silent Hill 2* remake: a câmera livre deixa James mais capaz em combate; sem mudar movimento e ataques dos inimigos, matar ficaria fácil demais. — [P via S, não aberto] [GamingBible, entrevista](https://www.gamingbible.com/features/silent-hill-2-remake-developer-interview-398071-20240816)
- *Dead Space*: a troca de 1ª pessoa (pré-projeto *System Shock 3*) para OTS ajudou o jogador a "se importar com Isaac" (dev Wanat). — [P via S, não aberto] [PC Gamer](https://www.pcgamer.com/uk/how-resident-evil-4-turned-system-shock-3-into-dead-space/)
- Glen Schofield: horror é mais difícil em jogo do que em filme porque não se sabe para onde o jogador olha; em *Callisto Protocol* a equipe gastou muito tempo "puxando a câmera para dentro e para fora", com lições de *Dead Space*. — [P via S, não aberto] [GamesBeat](https://gamesbeat.com/glen-schofield-interview-how-horror-engineering-comes-to-life-in-the-callisto-protocol/); [Gamereactor](https://www.gamereactor.eu/?p=77463)

**Shooter**
- Bleszinski (2005): a câmera "puxa para o ombro" para mirar; critica jogos em que o personagem fica minúsculo ou bloqueia cursor e linha de visão. *RE4* foi influência declarada. — [P via S, não aberto] [Game Developer](https://gamedeveloper.com/design/gearing-up-for-next-gen-cliff-bleszinski-chats-about-the-epic-future)
- Mikami sobre *RE4*: "achamos que aquele ângulo era melhor"; não pretendiam inovar. — [P via S] [Game Developer](https://gamedeveloper.com/business/shinji-mikami-didn-t-realize-the-impact-of-i-resident-evil-4-i-s-camera)

**Ação estilizada / action-adventure**
- Hideaki Itsuno (*DMC5*): levar a câmera "o mais perto possível da ação" para mostrar o estilo **sem prejudicar a jogabilidade**; pediu à equipe aproximar a câmera para ver bem os personagens. — [P via S] [Game Informer](https://gameinformer.com/gamescom-2018/2018/08/24/capcoms-hideaki-itsuno-on-ninja-theory-nico-and-the-difference-between); [Xbox Wire](https://news.xbox.com/en-us/2018/09/07/diving-deep-into-devil-may-cry-5-with-game-designer-hideaki-itsuno/)
- Cory Barlog (*God of War*, 2018): sair da câmera "pull back" cinematográfica da série; "ficar mais perto" para conhecer Kratos; nunca cortar para mostrar outra pessoa; preferir que o jogador pare na beira do penhasco e veja a paisagem pelo próprio ponto de vista em vez de um plano de grua tipo "cartão-postal". — [P via S] [Game Developer](https://gamedeveloper.com/business/how-i-god-of-war-i-uses-cameras-to-craft-a-more-intimate-experience)
- Crítica: o one-shot próximo custa escala e às vezes conexão. — [O, não aberto] [The Escapist](https://escapistmagazine.com/god-of-war-ragnarok-one-take-shot-oner-camera-impressive-harmful-pointless)

**Plataforma 3D**
- Iwata Asks *Galaxy 2*: a equipe de Hayashida configurou "várias centenas" de câmeras à mão; Koizumi: "sempre me perguntei se é sábio deixar o jogador definir o ângulo". A câmera mantém a cabeça de Mario quase sempre para cima, porque vistas de cabeça para baixo invertiam esquerda/direita e confundiam; fases planas facilitam a câmera. Hayashida: primeiro pense "como o jogador verá a ação". — [P] [Iwata Asks, Galaxy 2](https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Super-Mario-Galaxy-2/Volume-2-Koizumi-Motokura-Hayakawa-and-Hayashida/4-A-New-Continent/4-A-New-Continent-238140.html)
- Iwata Asks *3D World*: desde *3D Land*, câmera **paralela** a distância e direção fixas de Mario; Iwata: câmera que não gira em torno do percurso = "menos chance de se perder"; Free Camera é para avançados que buscam imersão; multiplayer descartou alguns tipos de câmera e a equipe preferiu tela única a split. Miyamoto: 3D action tem histórico de "batalhas contínuas contra ângulos de câmera". — [P] [Iwata Asks, 3D World](https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Super-Mario-3D-World/Super-Mario-3D-World/3-An-Instinctively-Good-Feeling-/3-An-Instinctively-Good-Feeling--829583.html)
- Andy Gavin (*Crash*): a equipe temia câmera, tontura e **julgamento de profundidade** na vista por trás ("Sonic's ass"); parte das fases ficou 2D e houve fases correndo **em direção à** tela (boulder). — [P] [All Things Andy Gavin, Making Crash part 1](https://all-things-andy-gavin.com/2011/02/02/making-crash-bandicoot-part-1/)
- *Astro Bot* alterna câmera muito próxima e afastada conforme o momento (sem explicação do porquê). — [S, não aberto] [GamesBeat](https://gamesbeat.com/sony-japan-studio-interview-how-astro-bots-vr-changes-3d-platforming/)

**Exploração**
- Jenova Chen (*Journey*): queria controle de câmera mais intuitivo porque jogadores ajustam a câmera de stick "muito e rápido" em 3ª pessoa; disse que o projeto gastou tempo desproporcional em câmera. — [P via S, não aberto] [PlayStation Blog](https://blog.playstation.com/?p=43269); [Game Developer, 2010](https://www.gamedeveloper.com/game-platforms/in-depth-hunicke-and-chen-talk-tgc-s-intriguing-new-i-journey-i-)

### Inferences
- [I] Tabela de partida (relativa, não valores):

| Subgênero | Distância | Altura | Ombro/offset | FOV | Controle do jogador |
|---|---|---|---|---|---|
| Horror OTS | curta; personagem grande no quadro | perto do ombro | lateral fixo, troca manual | mais estreito em mira | livre, mas lento/pesado é aceitável |
| Shooter de cobertura | curta-média | ombro | lateral; troca de ombro em cobertura | zoom ao mirar | livre, responsivo |
| Ação estilizada | média, aproximando "até onde a jogabilidade aguenta" | média | centrado ou leve | médio | livre + auto-framing de inimigos |
| Action-adventure narrativa | curta (intimidade) a média | ombro | lateral | médio | livre; sem cortes |
| Plataforma 3D | média-longa | alta o bastante para ver sombra/chão | centrado | médio | limitado ou paralelo por trecho |
| Exploração | longa em vistas; curta em interiores | variável | centrado | mais largo em vistas | livre |

- [I] Especialista vs generalista: o generalista usa um rig orbital único; o especialista trata a câmera como parte do **design de inimigos** (o Licker mudou com a câmera) e da **dificuldade** (câmera livre deixou James forte demais). Mudar a câmera exige revisar IA, posições de spawn e direção de ataque.
- [I] Falhas típicas: OTS perto demais em ação com muitos inimigos (ameaças fora do quadro); plataforma 3D com câmera livre sem pistas de profundidade (sombra, marcas no chão); horror com câmera que gira sozinha para mostrar o monstro (rouba o susto e a agência).

### Gaps
- Não encontrei valores numéricos primários de distância/altura/FOV para *RE2*, *Dead Space*, *Gears* ou *God of War* nesta rodada.
- Não achei talk primária sobre a câmera de *Astro Bot*, *Mario Odyssey*, *Uncharted* ou *The Last of Us* com foco na sensação.

---

## 3. Lock-on / target camera: soulslike vs character action vs action-RPG

### Takeaway
O lock-on comunica **ameaça e escala** por o que ele mantém no quadro e o que ele deixa sair: soulslike costuma enquadrar um duelo e aceitar perda de contexto; character action prioriza leitura de muitos inimigos com câmera próxima e estilizada; action-RPG de monstros grandes pode até **recusar** o lock-on clássico. Chefes gigantes quebram o "aponte para o centro do modelo".

### Cited Findings
- Yuya Tokuda (*Monster Hunter Wilds*): o Focus mode "não é uma câmera de lock-on"; ele destaca feridas do monstro para mirar golpes. — [P via S, não aberto: a entrevista que abri não continha o trecho] [GamesRadar](https://www.gamesradar.com/games/monster-hunter/monster-hunter-wilds-interview); [PlayStation Blog](https://blog.playstation.com/?p=393257)
- Ryozo Tsujimoto: em focus tests, jogadores diziam ser difícil entender **quais ataques eram efetivos** em *Monster Hunter*. É o problema de legibilidade que câmera e feedback precisam resolver. — [P via S, não aberto] [Capcom IR, 2019](https://www.capcom.co.jp/ir/english/interview/2019/vol01/)
- Itsuno (*DMC5*): câmera o mais perto possível sem prejudicar a jogabilidade (ver seção 2). — [P via S] [Game Informer](https://gameinformer.com/gamescom-2018/2018/08/24/capcoms-hideaki-itsuno-on-ninja-theory-nico-and-the-difference-between)
- Problema de chefe gigante: a câmera trava no **centro do modelo**. — [O, jornalismo de jogador] [Sportskeeda](https://sportskeeda.com/esports/dark-souls-3-player-shows-disabling-lock-on-makes-parrying-easier)
- Dev indie (*Psyche*): perto do chefe, a câmera de lock-on descia abaixo do jogador e do chão; o mesmo rig servia a inimigos comuns e chefes. — [P, devlog indie] [Psyche devlog](https://sadogrestudios.itch.io/psyche/devlog/623213/camera-lockon-view-blocking)
- Jogador de *No Rest for the Wicked*: zoom in/out constante durante o chefe dificulta manter os dois no quadro. — [O, feedback de jogador] [Fórum](https://forum.norestforthewicked.com/t/spoilers-marin-woods-boss-feedback/17766)
- *Shadow of the Colossus*: Ueda buscou aumentar a "sensação de escala" e a resolução de tela; sem isso, "impossível ter consistência". Um colosso que nadava na velocidade de Wander "parecia fraco" e a ideia caiu. Um trecho traduzido do mesmo guidebook diz que até uma mudança de ângulo de câmera alterava a percepção, então a equipe continuou ajustando. — [P via S] [Siliconera, guidebook](https://www.siliconera.com/graphic-designers-discuss-creating-shadow-of-the-colossus-majestic-world/); [Siliconera, trecho de câmera — não aberto](https://www.siliconera.com/how-shadow-of-the-colossus-colossi-came-to-life/)
- Seleção, troca, *Skyward Sword* e *Ocarina* já estão em `02_camera.md` (não repetidos).

### Inferences
- [I] Por subgênero:
  - **Soulslike** (duelo, peso, punição): câmera mais baixa e mais próxima do eixo jogador→alvo; rotação amortecida para o ataque do inimigo "chegar" visualmente; pitch que sobe com o tamanho do alvo; aceitar que o lock-on pode ser pior que câmera livre contra gigantes e **deixar o jogador escolher** (o próprio comportamento de jogadores sugere isso, [O] Sportskeeda).
  - **Character action** (estilo, multidão): distância média, auto-framing de grupo, troca rápida de alvo, câmera que privilegia ver o próximo atacante sobre o enquadramento bonito do atual.
  - **Action-RPG com monstro grande / partes**: mira em **partes** (pernas, cabeça, ferida), não no centro; câmera que se afasta pela distância ao monstro em vez de por ataque; modo de foco que orienta sem travar.
- [I] Como a câmera comunica ameaça: (1) **tamanho na tela** (o alvo ocupa mais quadro quando se aproxima para atacar); (2) **ângulo** (pitch baixo olhando para cima → potência; ver seção de escala); (3) **o que fica fora do quadro** (indicadores de ataque off-screen, já em 02); (4) **ritmo** (câmera que reage um pouco atrasada ao avanço do chefe vende massa; reagir instantâneo vende leveza).
- [I] Falhas típicas: target point no centro de um modelo enorme (só pernas na tela); câmera atravessando o chão; zoom que "respira" a cada golpe; câmera que gira rápido demais quando o chefe salta por cima.

### Gaps
- Não encontrei declaração da FromSoftware sobre a câmera de lock-on contra chefes grandes; tudo sobre soulslike é análise ou devlog de terceiros.
- Não encontrei talk primária de *Bayonetta*/PlatinumGames sobre câmera de combate.
- Nenhum número (pitch, distância por tamanho de chefe) com fonte primária.

---

## 4. 2D side-scrolling: plataforma de precisão vs metroidvania vs runner vs co-op em tela compartilhada

### Takeaway
Em 2D, a câmera é ferramenta de **tempo de reação** e de **revelação**: o runner calcula quanto tempo o jogador vê o obstáculo; a plataforma de precisão prefere quadros estáticos que mostram o desafio inteiro; o metroidvania alterna trechos travados (regiões, salas) e seguimento para revelar e esconder; o co-op transforma a regra de câmera em regra de jogo. A taxonomia técnica (janelas, look-ahead, regiões) já está em `02_camera.md`.

### Cited Findings
- *Canabalt* (Adam Saltsman): view 480×160; o corredor fica no **extremo esquerdo** do quadro; a 800 px/s, ele tem 480/800 ≈ 0,6 s para reagir, acima do limite de reflexo para eventos inesperados que ele estima em ~0,3 s. Dar zoom out mostra mais mundo, mas tudo parece mais **lento**: equilibrar isso é "muito complicado". A proporção larga deixa olhar longe sem perder a sensação de velocidade. Parallax de fundo com fatores pequenos (0,15/0,1 e 0,4/0,2) para os prédios não "passarem rápido DEMAIS". Queda máxima entre telhados = altura da tela (160 px). — [P] [Game Developer, Tuning Canabalt](https://gamedeveloper.com/design/tuning-canabalt)
- Na postmortem da GDC 2010, a dificuldade passou de escalar por distância a escalar pela **velocidade** do jogador. — [P via S, não aberto] [Engadget](https://www.engadget.com/2010/03/11/gdc-2010-canabalt-postmortem/)
- *Celeste*: em vários momentos a sala inteira é enquadrada por câmera estática; há também scroll. A regra exata não foi encontrada. — [S, transcrição de vídeo de análise] [GMTK transcripts](https://huggingface.co/datasets/taesiri/GMTK-Transcripts/viewer/default/train?p=335)
- *Hollow Knight*: uma análise relata que só uma sala é carregada por vez (por isso destravar a câmera não mostraria o mapa todo). Nenhuma fonte primária da Team Cherry sobre câmera foi encontrada. — [S/O, transcrição de vídeo] [Boss Keys transcript](https://amara.org/subtitles/1YBjcP2T6VPf/en/1/download/The%20World%20Design%20of%20Hollow%20Knight%20%20Boss%20Keys.en.txt)
- *Inside* (Playdead): saber exatamente onde a câmera estaria em cada momento permitiu ajustar efeitos de luz com precisão. — [P via S, não aberto] [Playdead blog, Lighting of INSIDE](https://blog.playdead.com/articles/the_lighting_of_inside/lighting_of_inside.html)
- Hazelight (*It Takes Two*): com split vertical, o mix de áudio também foi dividido em duas metades; tudo é renderizado duas vezes (custo alto); o Sequencer foi customizado para split e transições sem corte entre gameplay e cutscene. Em *Split Fiction*, a linha do split se move e pode haver mais de uma. — [P via S] [Audiokinetic](https://blog.audiokinetic.com/behind-the-sound-of-it-takes-two-a-qa-with-the-hazelight-audio-team); [Unreal Engine, Split Fiction](https://www.unrealengine.com/en-US/developer-interviews/sci-fi-and-fantasy-worlds-collide-in-ue5-powered-co-op-adventure-split-fiction); [S, KrASIA](https://kr-asia.com/split-fiction-keeps-co-op-gaming-fresh-but-hazelight-may-be-running-out-of-tricks)
- Iwata Asks *3D World* (plataforma em 2.5D/3D, mas a regra vale): a equipe descartou split e escolheu tela única para multiplayer, e certas câmeras foram vetadas por causa do multiplayer. — [P] [Iwata Asks](https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Super-Mario-3D-World/Super-Mario-3D-World/3-An-Instinctively-Good-Feeling-/3-An-Instinctively-Good-Feeling--829583.html)
- Políticas de co-op (ninguém sai, teleporte, arrasto, zoom, split, Voronoi) estão em `02_camera.md` (Eiserloh, Keren).

### Inferences
- [I] Plataforma de precisão: **mostre o desafio inteiro antes do primeiro input** (sala estática ou região travada); evite look-ahead e lerp que movam a câmera durante um salto difícil; morte e respawn sem movimento de câmera longo (reduz atrito de repetição). Medida: tempo entre respawn e primeiro input; % de mortes atribuídas a "não vi" (perguntar em playtest).
- [I] Metroidvania: câmera de seguimento com **regiões** que travam bordas para esconder passagens secretas ou mostrar uma porta trancada; mudar zoom ou travar em salas de chefe; revelar áreas grandes com um leve zoom out ao entrar (awe) e voltar ao normal. Falha: travar borda que esconde uma ameaça que o jogador não pode prever.
- [I] Runner: calcule look-ahead em **tempo**, não em pixels: `tempo_de_reação = distância_visível_à_frente / velocidade`. Mantenha acima do alvo de design (Saltsman: ~0,6 s vs reflexo ~0,3 s). Se a velocidade sobe, aumente a distância à frente (deslocar personagem para a borda ou zoom out), sabendo que zoom out reduz a sensação de velocidade.
- [I] Co-op compartilhado: decidir **quem manda** (média, líder, mais avançado) é decidir o ritmo social; documente a regra para os jogadores (ex.: bolha/teleporte) em vez de deixá-la implícita.
- [I] Especialista vs generalista: o generalista põe um follow com dead zone em tudo; o especialista desenha a câmera **junto** com o level design (regiões, travas, revelações) e com o orçamento de tempo de reação.

### Gaps
- Sem fonte primária de Team Cherry, Maddy Thorson (sobre câmera), Moon Studios (*Ori*) ou Supergiant sobre câmera 2D.
- Sem números primários sobre zoom de chefe ou revelação em metroidvanias.

---

## 5. Top-down e isométrica: ação (twin-stick, ARPG), tática, estratégia, cozy/sim

### Takeaway
Quanto mais **informação simultânea** o gênero exige, mais a câmera se afasta, menos ela gira e mais ela depende de UI/outline para leitura. Ação top-down desloca a câmera para onde o jogador mira; ARPG luta entre "perto e bonito" e "longe e legível"; tática sacrifica ideias por clareza; estratégia com escalas muito diferentes pode exigir zoom contínuo até virar mapa de ícones, o que tem opositores; cozy usa curvatura e ângulo fixo para manter céu/horizonte e dispensar controle.

### Cited Findings
- Twin-stick (Mark Venturelli): dar leve zoom in e mover a câmera **um pouco na direção da mira** para comunicar a mira e suavizar a transição; sensibilidade alta ao mirar com o stick e bem menor no modo de mira precisa (gatilho). — [P via S: só vi tradução/snippet] [Game Developer, Everything I learned about dual-stick shooter controls](https://gamedeveloper.com/design/everything-i-learned-about-dual-stick-shooter-controls); [tradução cnblogs](https://cnblogs.com/sun-shadow/p/17993641)
- *Anew*: mira relativa à câmera para que rotação de câmera, terreno ou gravidade não quebrem a mira intuitiva. — [P via S, não aberto] [Game Developer](https://gamedeveloper.com/design/creating-fluid-gunplay-for-anew-the-distant-light)
- *Diablo IV*: opção de destaque (outline colorido em jogadores, inimigos, objetos, NPCs) para ler a tela de relance e decidir rápido em lutas tensas. — [P] [Blizzard, acessibilidade em Diablo IV](https://news.blizzard.com/en-us/article/23954932/combatting-demons-with-accessibility-in-diablo-iv) Jogadores do beta reclamaram de câmera próxima demais para lutar com grupos — [O] [Fórum Blizzard](https://eu.forums.blizzard.com/en/d4/t/diablo-4s-camera-is-too-zoomed-in/2443) — e, segundo reportagem de 2024, o zoom out ficaria bem maior. — [S] [Blizzard Watch](https://blizzardwatch.com/2024/03/26/diablo-4-camera-zoom/) A equipe falava em mais clareza no campo de batalha (recap de entrevista). — [S] [Wowhead](https://www.wowhead.com/it/news/diablo-iv-ign-interview-combat-design-and-visuals-information-versus-immersion-329803)
- Tática (*Into the Breach*, Justin Ma): "sacrificaríamos ideias legais pela clareza, sempre"; armas difíceis de mostrar foram cortadas; tooltips animados foram "a decisão mais importante" da UI; mostrar o que cada inimigo fará antes de agir. — [P via S] [Game Developer](https://gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-)
- Estratégia (*Supreme Commander*): unidades de topo ~100× o tamanho do robô básico, então nenhum nível único de zoom serve; o strategic zoom foi pensado desde o início. — [P via S, não aberto] [PC Gamer, making of](https://pcgamer.com/the-making-of-supreme-commander) Contraponto: discussão ligada à Frost Giant sobre evitar um "mar de ícones" em que se joga quase tudo afastado. — [O, espelho de fórum] [r/FrostGiant mirror](https://red.bismuth.it/r/FrostGiant/comments/k5b4fa/the_case_against_higher_zoom_levels)
- Cozy (*Animal Crossing*): o mundo "rolling log" (curvatura em shader) apareceu em *Wild World* para mostrar céu na tela superior do DS sem câmera que role, e para não renderizar fundo distante. Jogadores relatam que mantém horizonte visível sem gerenciar câmera; alguns acham que faz a vila parecer maior; outros queriam raio maior. — [S] [80.lv](https://80.lv/articles/this-is-your-reminder-that-animal-crossing-new-leaf-s-world-is-a-cylinder/); [tutorial notslot](https://notslot.com/tutorials/2020/04/world-bending-effect); [O] [Bell Tree Forums](https://belltreeforums.com/threads/how-do-you-feel-about-the-rolling-log-effect-in-nh.476287)
- *A Short Hike*: Cinemachine para transições suaves entre zonas; mundo renderizado em textura pequena e ampliado com point filtering (estilo pixel). — [P via S, não aberto] [Game Developer, Road to the IGF](https://gamedeveloper.com/business/road-to-the-igf-adam-robinson-yu-s-i-a-short-hike-i-); [S, resumo de transcrição](https://glasp.co/youtube/ZW8gWgpptI8)
- Oclusão em tática/isométrico (Hellenica, cutouts) está em `02_camera.md`.

### Inferences
- [I] Por gênero:

| Gênero | Zoom | Rotação | Oclusão | Leitura |
|---|---|---|---|---|
| Twin-stick | fixo ou leve por arma | nenhuma | quase nunca (top-down alto) | look-ahead para a mira; inimigos off-screen indicados |
| ARPG | faixa estreita; zoom out em multidões | nenhuma ou fixa | cutout/fade de paredes | outline opcional; telegraph no chão |
| Tática por turnos | discreto (2–3 níveis) | 90° em passos | essencial: esconder só o que cobre unidades/tiles | preview de ação antes de confirmar |
| RTS / estratégia | contínuo, pode chegar a ícones | geralmente nenhuma | baixa | ícones e cores por facção |
| Cozy/sim | curto, fixo ou poucos níveis | nenhuma ou passos | fade suave | horizonte/céu visível; nada urgente fora do quadro |

- [I] Especialista vs generalista: o especialista decide primeiro o **raio de decisão** do jogador (quantos metros/tiles ele precisa ver para decidir bem) e daí deriva zoom e ângulo; o generalista escolhe o ângulo pela beleza e depois remenda a leitura com UI.
- [I] Falhas típicas: ARPG perto demais em hordas (inimigos fora da tela); rotação livre em tática que faz o jogador perder a orientação do grid; zoom de estratégia que deixa a arte das unidades irrelevante; câmera cozy que segue com tremor ou velocidade alta (quebra calma).

### Gaps
- Sem fonte primária da Supergiant sobre o ângulo/câmera de *Hades*; sem fonte primária da Blizzard sobre a distância de câmera de *Diablo IV*.
- Sem talk primária sobre câmera em XCOM, *Stardew Valley* ou *Unpacking*.
- A palestra de *Into the Breach* (GDC 2019) é só para assinantes; não vi o conteúdo sobre a vista isométrica.

---

## 6. Câmeras fixas e rail: survival horror e puzzle/adventure; troca para OTS em remakes

### Takeaway
Câmera fixa troca **controle e informação** por **composição e autoria**: o diretor escolhe o ângulo certo para cada momento. Mas o input precisa sobreviver ao corte, e a experiência perde a luta "cara a cara" que remakes modernos priorizam. Nas declarações dos devs, a troca para OTS foi justificada por intensidade da luta, imersão e realismo, e por "o mundo seguiu em frente". Isso obrigou a refazer inimigos e balanceamento.

### Cited Findings
**Por que câmeras fixas existiam e o que davam**
- Mikami (via reportagem): depois de ver *Alone in the Dark*, achou que fundos pré-renderizados funcionariam, mas isso exigia 3ª pessoa com câmera fixa. A câmera fixa foi, em parte, **restrição técnica**. — [P via S, não aberto] [GoNintendo](https://gonintendo.com/stories/370973-shinji-mikami-says-the-original-resident-evil-was-meant-to-be-fir)
- Masashi Tsuboyama (*Silent Hill 2* original), posts de 2024: a câmera "não foi um compromisso"; foi desenhada navegando limitações técnicas e permitia escolher o ângulo certo para cada momento **sem interromper** o jogador. **Discordância:** outras matérias relatam que ele nunca ficou satisfeito com os ângulos impostos pelo PS2 e elogiou a OTS do remake por aumentar o realismo. — [P via S, não aberto] [Automaton](https://automaton-media.com/en/news/the-original-silent-hill-2s-camera-was-not-a-compromise-director-talks-about-navigating-technical-limitations-with-deliberate-direction/); contra [Kotaku](https://kotaku.com/silent-hill-2-remake-changes-camera-director-konami-ps2-1851667016); [Comicbook](https://comicbook.com/gaming/news/silent-hill-2-remake-director-original-praise)
- Tim Schafer (*Grim Fandango*): a câmera de *BioForge*, que mudava de ângulo ao andar, foi influência; tank controls deixavam atravessar vários ângulos só empurrando para frente; depois concluiu "não use tank controls". A composição foi feita para 4:3. — [P via S, não aberto] [GamesRadar](https://www.gamesradar.com/games/adventure/the-physical-world-gave-us-possibilities-we-didnt-have-before-how-grim-fandangos-3d-environments-revolutionized-pc-gaming-in-1998); [GamesRadar, lições de Schafer](https://www.gamesradar.com/invaluable-lessons-tim-schafer-learned-making-games); [Game Informer, remaster](https://gameinformer.com/games/grim_fandango/b/playstation_vita/archive/2014/08/30/tim-schafer-isn-t-completely-sure-why-double-fine-decided-to-remaster-grim-fandango.aspx)
- Hirabayashi (*RE2* remake): câmeras fixas mostram personagem e inimigo, mas são "mais afastadas e menos intensas". — [P via S] [Wccftech](https://wccftech.com/resident-evil-2-remake-camera/)

**A troca para OTS em remakes (só declarações de devs)**
- *RE2* (2019): Stuart Turner (Capcom Europe) disse que a equipe **testou versões em primeira pessoa e com câmera fixa** e concluiu que a 3ª pessoa funcionava melhor "do jeito que o jogo foi desenhado"; "o mundo seguiu em frente". Antoine Molant: temiam dividir a base de fãs. — [P via S] [VideoGamer](https://www.videogamer.com/?p=90993) **Discordância:** Kanda disse que estavam focados na nova câmera e "não pensando em alternativas". — [P via S, não aberto] [Game Informer](https://gameinformer.com/interview/2018/07/05/resident-evil-2s-producers-on-new-areas-and-scarier-zombies)
- *RE2*: a câmera mudou o design de inimigos (Licker em 360°; Mr. X, Birkin, Lickers retrabalhados). — [P via S] [Wccftech](https://wccftech.com/resident-evil-2-remake-camera/)
- *Silent Hill 2* (2024): Mateusz Lenart (diretor criativo) disse na GDC que talvez não houvesse "boa forma" de refazer o jogo sem mudar a perspectiva. Bloober diz que sair da câmera fixa permite explorar elementos antes inacessíveis. A câmera livre deixou o combate fácil demais, e os inimigos mudaram. — [P via S, não aberto] [PSU](https://www.psu.com/news/silent-hill-2-remake-dev-explains-why-it-opted-for-an-over-the-shoulder-camera/); [GamesRadar](https://gamesradar.com/games/horror/silent-hill-2-remake-will-expand-this-world-and-show-new-elements-that-were-previously-inaccessible-by-ditching-the-originals-fixed-camera); [GamingBible](https://www.gamingbible.com/features/silent-hill-2-remake-developer-interview-398071-20240816)
- *RE4* original: Mikami disse apenas que acharam o ângulo "melhor"; não queriam inovar. — [P via S] [Game Developer](https://gamedeveloper.com/business/shinji-mikami-didn-t-realize-the-impact-of-i-resident-evil-4-i-s-camera)

**Como escolher ângulos e cortes**
- Dev indie de câmera fixa: escolher ângulos por linguagem de cinema; trocar o ângulo em mais de 30° entre cortes (regra dos 30°); a regra dos 180° é frequentemente ignorada; tank controls ficam consistentes entre ângulos. — [O de praticante] [itch.io post](https://itch.io/post/2820414)
- Blog no Game Developer: câmera fixa pode incluir pan/zoom; fixas situacionais são comuns em horror (*Until Dawn*); jogo **só** com câmera fixa é visto como escolha obsoleta; devs costumam converter câmera dinâmica em fixa por motivos de design. — [O, blog] [Game Developer, Camera evolution](https://gamedeveloper.com/design/camera-evolution-in-third-person-games)

**Preservar a referência do input no corte**
- Solução recorrente em fóruns: guardar a orientação da câmera anterior e continuar usando-a enquanto o stick estiver na mesma direção; trocar para a nova referência quando o stick é **solto** ou muda mais que ~90°; ou só trocar se a câmera girou além de um limiar. Falhas relatadas: a referência se perde ao cruzar várias zonas seguidas; o personagem vira assim que a câmera troca. — [O de praticantes] [Unreal Forums](https://forums.unrealengine.com/t/how-can-i-have-the-character-continue-to-move-in-the-same-direction-after-a-camera-swap/1334434); [GameDev SE, espelho](https://backiee.wasmer.app/http_gamedev_stackexchange_com/questions/183997/smooth-player-input-direction-when-changing-camera); [Unreal Forums](https://forums.unrealengine.com/t/retain-player-movement-on-camera-switch/382658)

**Rail**
- Rail por curva/volume e *God of War III* estão em `02_camera.md`. Gavin (*Crash*): parte das fases correndo **na direção** da câmera (boulder) inverte o "olhar as costas". — [P] [Making Crash part 1](https://all-things-andy-gavin.com/2011/02/02/making-crash-bandicoot-part-1/)
- *Inside*: câmera previsível permite polir luz e composição por momento. — [P via S, não aberto] [Playdead blog](https://blog.playdead.com/articles/the_lighting_of_inside/lighting_of_inside.html)

### Inferences
- [I] Checklist de corte para câmera fixa:
  1. O jogador vê **para onde está indo** em pelo menos metade do quadro após o corte (evitar corte que mostra só a parede atrás).
  2. Ameaça nunca entra no quadro **já** em alcance de ataque sem aviso sonoro.
  3. Volumes de gatilho com **histerese** (entrada ≠ saída) para não alternar câmeras na fronteira.
  4. Manter a referência do input até soltar o stick (acima).
  5. Mudança de ângulo > 30° entre câmeras adjacentes, ou um movimento contínuo (não um "jump cut" pequeno).
  6. Mirar em câmera fixa: auto-aim ou mira travada na ameaça mais próxima, pois o jogador não controla a vista.
- [I] Especialista vs generalista: o especialista trata cada câmera como um **plano** com função (revelar, esconder, orientar, assustar) e edita a sequência como montagem; o generalista posiciona câmeras para "cobrir" a sala.
- [I] Remake: mudar de fixa para OTS **não é troca de rig**: exige revisar inimigos (ângulos de ataque), densidade de recursos, espaços antes nunca vistos (arte para o ângulo novo) e onde os sustos são encenados.
- [I] Puzzle/adventure: câmera fixa ajuda a compor pistas visíveis; risco é esconder o item-chave atrás de primeiro plano; teste com "encontrar o item" cronometrado.

### Gaps
- Não encontrei fonte primária de Capcom/Konami (anos 1990) descrevendo o **processo** de escolher cortes e ângulos; nem o "Kadoi considerou manter a câmera original como opção" (relatado em resumo de busca, não verificado). Siliconera relatou modo de câmera fixa no *RE2* remake, o que outras fontes negam. Não verificado.
- Não encontrei o texto primário de Bloober (GDC) com a fala exata de Lenart.

---

## 7. Sensações → técnicas: horror/dread e tensão/vulnerabilidade

### Takeaway
Horror usa a câmera para **controlar informação**: o que o jogador não vê, quando ele vê e se ele vê o próprio corpo em perigo. Tensão/vulnerabilidade vem de restrição percebida como justa (lenta, estreita, pesada), não de câmera ruim. As evidências empíricas sobre câmera e medo são fracas; teste com jogadores.

### Cited Findings
- Restringir o jogador pode fazê-lo sentir-se vulnerável e fraco. — [O, blog] [Game Developer, Visualizing Fear](https://gamedeveloper.com/design/visualizing-fear)
- Câmeras fixas podem aumentar a tensão retendo detalhes, mas tiram controle. — [O] [Gfinity](https://www.gfinityesports.com/article/fixed-camera-angles-why-its-an-element-that-can-enhance-the-experience-of-a-horror-game)
- OTS próxima = ver "o mordedor e o mordido"; fixa = "menos intensa"; 1ª pessoa = não se vê. — [P via S] [Wccftech](https://wccftech.com/resident-evil-2-remake-camera/)
- Imaginação > exposição; monstro examinado de perto perde ameaça; teste jogando como novo jogador em sessão longa à noite. — [P via S] [Game Developer](https://gamedeveloper.com/design/four-ways-to-design-for-horror-from-i-amnesia-i-dev-frictional-games); [O] [DSOGaming](https://www.dsogaming.com/news/frictional-games-dev-on-alien-isolation-horror-game-suffers-from-two-major-horror-design-issues)
- Schofield: em jogo não se sabe para onde o jogador olha, diferente do filme. — [P via S, não aberto] [GamesBeat](https://gamesbeat.com/glen-schofield-interview-how-horror-engineering-comes-to-life-in-the-callisto-protocol/)
- Tsuboyama: câmera fixa deixava escolher o ângulo certo para cada momento sem interromper. — [P via S, não aberto] [Automaton](https://automaton-media.com/en/news/the-original-silent-hill-2s-camera-was-not-a-compromise-director-talks-about-navigating-technical-limitations-with-deliberate-direction/)
- **Estudo:** MacPherson (UNB, 2021, tese de mestrado), N=80 (69 homens), entre sujeitos, três níveis de agência num jogo de horror (assistir, jogar dirigido, jogar livre): **nenhuma diferença** medida em medo ou agência; estudo remoto por causa da COVID, o que os autores citam como possível causa. Logo, "mais controle = mais medo" (ou menos) não está demonstrado. — [E] [Tese UNB](https://unbscholar.dspace.lib.unb.ca/server/api/core/bitstreams/06071453-bb33-4c34-9fef-deb59836c73e/content)
- **Estudo:** horror vs FPS em TV vs VR, 128 estudantes (59 horror, 69 FPS), medindo medo fisiológico e subjetivo. Não testa câmera/perspectiva. — [E, não aberto] [Virtual Reality, 2021](https://link.springer.com/article/10.1007/s10055-021-00555-w)
- **Estudo piloto:** eye tracking em demo de *RE7*, 12 participantes, olhar e medo. — [E, não aberto, N pequeno] [Press Start](https://press-start.gla.ac.uk/press-start/article/download/340/180/2120)

### Inferences
- [I] Técnicas por efeito:

| Técnica | Por que pode funcionar | O que quebra | Teste |
|---|---|---|---|
| Enquadramento apertado (OTS curta, FOV estreito) | menos periferia = mais incerteza sobre os lados | ameaças que atacam de fora do quadro sem aviso viram "injustas" | % de danos recebidos de fora do quadro; pergunta "foi justo?" |
| Ângulo fixo que esconde o fim do corredor | antecipação; o jogador imagina | input que inverte no corte; frustração de navegação | tempo para atravessar; mortes logo após corte |
| Revelação lenta (câmera guiada por gatilho, pan curto) | o jogador "descobre" junto | repetir em toda sala (vira padrão previsível) | pedir ao jogador que verbalize expectativas antes da revelação |
| Olhar para trás custa (lento ou botão próprio) | vulnerabilidade, perseguição | quando o jogador precisa navegar enquanto foge | comparar escapes e percepção de controle com/sem custo |
| Corpo visível em perigo (OTS) | ver o "mordido" cria empatia/aflição | câmera colada demais esconde o inimigo | contagem de "não vi o que me atingiu" |
| Ocultar o monstro (som, sombra, cortes) | imaginação preenche | revelação em cutscene ou exame prolongado | escala de medo antes/depois da primeira visão completa |

- [I] Separar **dread** (antecipação, lenta, câmera calma e estável) de **susto** (câmera parada para o evento entrar no quadro). Câmera nervosa o tempo todo cansa e reduz contraste.
- [I] Método de teste: playtest silencioso gravado com rosto + gameplay; marcar picos (sobressaltos, pausas, recuos de câmera); questionário curto por segmento (medo 1–7, justiça 1–7); comparar A/B de câmera em grupos separados (evitar efeito de aprendizado); medir pausas e "olhar para trás" como proxies.

### Gaps
- Nenhum estudo encontrado compara câmera fixa vs livre, ou 1ª vs 3ª pessoa, **em horror** medindo medo com N adequado.
- Paper coreano sobre ângulos em *RE*/*Silent Hill* vs filmes é qualitativo e não foi aberto. [koreascience](https://koreascience.kr/article/JAKO201810256456698.pdf)

---

## 8. Sensações → técnicas: escala épica/awe e velocidade

### Takeaway
Escala vem de **referência** (algo de tamanho conhecido no quadro), ângulo baixo e distância/visibilidade longa. A única evidência empírica direta de ângulo é fora de jogos e de efeito pequeno. Velocidade vem de fluxo óptico e de quanto tempo o jogador tem para ler: o estudo de jogo de corrida encontrou FOV maior = velocidade percebida maior, mas a câmera de corrida de *Gears* **estreita** o FOV, com shake e câmera baixa. São mecanismos diferentes, não uma regra única.

### Cited Findings
**Escala / awe**
- Thomas & Pemstein 2015 (Frontiers in Psychology): câmera de webcam 17 cm **abaixo** do centro do monitor → a mesma pessoa foi estimada mais alta (175,79 vs 171,93 cm; N=84; p=.017). Num jogo de coordenação (84 pares), 67% do grupo filmado de baixo escolheu a opção de maior ganho vs 38% do grupo filmado de cima; efeito pair-level só marginal (p=.061). Ninguém notou a diferença de câmera. Limites: universitários de uma universidade, dois rostos, jogo único. — [E] [Frontiers](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2015.00306/full)
- Estudo com sequências de imagens (Psychologica Belgica, 2006): ângulos baixos conotam força/ação/superioridade e evocam mais "potency". — [E, não aberto, N não visto] [DOAJ](https://doaj.org/article/5a7eac068b6c417eb38439869a344ce3)
- Teoria de cinema: plano reto = neutro, baixo = poder, alto = fraqueza. É raciocínio de cinema, não prova em jogos. — [O, teoria de cinema] [StudioBinder](https://www.studiobinder.com/camera-shots/camera-angles/low-angle-shot/)
- *Shadow of the Colossus*: escala e resolução de tela como restrições centrais; distância de desenho + névoa para atmosfera; detalhe maior em pontos de vista privilegiados; modelos distantes só apareciam a "algumas centenas de metros" no início; prédios reais como referência de escala; colosso que nadava na velocidade do herói parecia fraco. — [P via S] [Siliconera](https://www.siliconera.com/graphic-designers-discuss-creating-shadow-of-the-colossus-majestic-world/)
- Barlog: preferir a vista do próprio jogador na beira do penhasco ao plano de grua "cartão-postal". — [P via S] [Game Developer](https://gamedeveloper.com/business/how-i-god-of-war-i-uses-cameras-to-craft-a-more-intimate-experience)
- *Supreme Commander*: escala 100× entre unidades exigiu zoom contínuo. — [P via S, não aberto] [PC Gamer](https://pcgamer.com/the-making-of-supreme-commander)

**Velocidade**
- Holm et al. 2017 (jogos de corrida em 3ª pessoa): aumentar o FOV geométrico aumentou **significativamente** a velocidade percebida; motion blur forte **diminuiu** a velocidade percebida. — [E, não aberto: só resumo; N não visto] [Springer chapter](https://rd.springer.com/chapter/10.1007/978-3-319-55834-9_14)
- Diels & Parkes 2010 (simulador de direção): fator de escala visual alterou a velocidade escolhida; sujeitos não notaram a mudança de FOV. **Contradição:** Goodenough 2010 (tese) achou velocidade percebida **menor** com GFOV maior, e todos subestimaram velocidade. — [E, não abertos] [TRID](https://trid.trb.org/View/1646045); [Clemson thesis](https://tigerprints.clemson.edu/all_theses/978)
- *Gears of War*: no roadie run, FOV **mais estreito** e câmera bem mais tremida ("câmera tipo CNN"); a corrida é só **1,2×** a velocidade normal, então a câmera vende velocidade que não existe; câmera baixa ("altura do joelho"). Bleszinski: o público tem "70+ anos" de linguagem de cinema. — [P via S, não aberto: GameSpot deu 403] [GameSpot, GDC 07](https://www.gamespot.com/news/6167213.html); [S] [Giant Bomb](https://giantbomb.com/wiki/Concepts/Roadie_Running)
- *Canabalt*: zoom out mostra mais mas parece mais lento; quadro largo e estreito para ver longe e manter velocidade. — [P] [Tuning Canabalt](https://gamedeveloper.com/design/tuning-canabalt)

### Inferences
- [I] Escala: (1) coloque **referência de tamanho conhecido** (o herói, uma porta, uma árvore) no mesmo quadro do objeto grande; (2) câmera **baixa** com pitch para cima e o objeto cortado pela borda superior (sugere que continua); (3) mova o objeto grande **devagar** na tela (massa) — velocidade alta faz parecer leve (lição do colosso nadador); (4) névoa/perspectiva atmosférica para profundidade; (5) não cortar: deixar o jogador olhar por conta própria aumenta "eu estive lá" (Barlog), mas um corte curto pode garantir que ele veja a escala — trade-off.
- [I] O que quebra escala: câmera que se afasta para enquadrar o chefe inteiro (vira miniatura); falta de referência; LOD/pop-in visível em distância; FOV muito largo (distorce e "encolhe" objetos centrais).
- [I] Velocidade: três alavancas diferentes. **Fluxo óptico** (câmera baixa, objetos próximos passando, FOV largo segundo Holm); **instabilidade** (shake curto, roll leve); **enquadramento** (personagem atrás, espaço à frente). Um FOV kick ao acelerar pode aumentar fluxo, mas se for estreitamento (Gears) funciona por "câmera na mão" e proximidade. Teste os dois em A/B.
- [I] Teste de velocidade: tarefa de **matching** (o jogador ajusta a velocidade de uma cena B até "parecer igual" à cena A, método de estudos perceptivos); pergunta 1–7 "rápido"; medir erros por "não deu tempo de ver" (look-ahead insuficiente). Teste de escala: pedir estimativa de altura do objeto em "andares" ou "vezes o herói" com câmera A vs B.
- [I] Conforto: velocidade percebida alta + shake + FOV dinâmico somam carga vestibular; ofereça desligar shake/FOV dinâmico (conforme 02).

### Gaps
- Não consegui abrir Holm et al. 2017 nem a Psychologica Belgica 2006: N, condições e tamanhos de efeito ausentes.
- Nenhum estudo de jogo sobre ângulo baixo e percepção de poder de **chefe/personagem**.
- Sem fonte primária de jogos de corrida (Burnout, Need for Speed) sobre FOV dinâmico.

---

## 9. Sensações → técnicas: intimidade/foco no personagem e liberdade/exploração

### Takeaway
Intimidade é **proximidade + continuidade**: câmera curta, sem cortes, personagem ocupando o quadro, às vezes enquadrando um companheiro. Liberdade é o oposto em controle: o jogador decide para onde olhar, e o design garante que olhar seja recompensado. Plataforma 3D mostra que liberdade de câmera nem sempre é liberdade de jogo: Nintendo trocou controle por "não se perder".

### Cited Findings
- Barlog: queria "a intimidade" de ficar mais perto; sem cortes para outra pessoa; Kratos quase sempre no centro do quadro. — [P via S] [Game Developer](https://gamedeveloper.com/business/how-i-god-of-war-i-uses-cameras-to-craft-a-more-intimate-experience)
- Itsuno: câmera perto para "ver bem os personagens" (intimidade a serviço do estilo). — [P via S] [Xbox Wire](https://news.xbox.com/en-us/2018/09/07/diving-deep-into-devil-may-cry-5-with-game-designer-hideaki-itsuno/)
- *Dead Space*: OTS em vez de 1ª pessoa para o jogador "se importar com Isaac". — [P via S, não aberto] [PC Gamer](https://www.pcgamer.com/uk/how-resident-evil-4-turned-system-shock-3-into-dead-space/)
- *Ico*: câmera fixa que gira para seguir Ico **ou** Yorda. *The Last Guardian*: a câmera precisa manter menino e Trico no quadro e se volta para Trico quando o jogador fica parado. — [S] [Wikipedia, Ico](https://en.wikipedia.org/wiki/Ico); [Vice](https://www.vice.com/en/article/discussing-the-last-guardian-with-director-fumito-ueda)
- Liberdade: Chen (*Journey*) buscou controle de câmera mais intuitivo; Koizumi duvida de deixar o jogador definir o ângulo; Free Camera de *3D World* é para quem busca imersão; câmera fixa = "menos chance de se perder". — [P via S] [PlayStation Blog](https://blog.playstation.com/?p=43269); [P] [Iwata Asks Galaxy 2](https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Super-Mario-Galaxy-2/Volume-2-Koizumi-Motokura-Hayakawa-and-Hayashida/4-A-New-Continent/4-A-New-Continent-238140.html); [P] [Iwata Asks 3D World](https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Super-Mario-3D-World/Super-Mario-3D-World/3-An-Instinctively-Good-Feeling-/3-An-Instinctively-Good-Feeling--829583.html)
- Exploração em *SH2* remake: câmera livre revela elementos antes inacessíveis. — [P via S, não aberto] [GamesRadar](https://gamesradar.com/games/horror/silent-hill-2-remake-will-expand-this-world-and-show-new-elements-that-were-previously-inaccessible-by-ditching-the-originals-fixed-camera)
- *Shadow of the Colossus*: evitar barreiras óbvias; o jogador deve poder chegar "a qualquer lugar que pareça alcançável"; mais detalhe onde há boa vista. — [P via S] [Siliconera](https://www.siliconera.com/graphic-designers-discuss-creating-shadow-of-the-colossus-majestic-world/)
- Nesky: "câmeras são mais notadas quando falham". — [P via S] [Game Developer](https://gamedeveloper.com/design/video-50-common-game-camera-mistakes----and-how-to-fix-them)

### Inferences
- [I] Intimidade: distância curta, altura do ombro/olhos, FOV médio-estreito, DOF leve em conversa, recentralização lenta, **sem cortes** ou com cortes raros; animações de olhar (cabeça do personagem vira para pontos de interesse) fazem parte da "câmera". Quebra: combate com muitos inimigos (a mesma câmera vira claustrofóbica), cortes para outros pontos de vista, câmera que gira sozinha durante momentos emocionais.
- [I] Liberdade/exploração: câmera livre com **recompensa ao olhar** (marcos visíveis de longe, detalhe nas vistas), FOV um pouco maior em áreas abertas, zoom out suave ao chegar em mirantes, nenhuma recentralização automática agressiva. Quebra: paredes invisíveis onde parece alcançável; câmera que puxa o jogador de volta para o caminho.
- [I] Teste de intimidade: pedir para descrever o personagem e o estado emocional após a sessão; medir tempo olhando para o rosto/corpo (gravação). Teste de liberdade: mapa de calor de direção de câmera; % de jogadores que visitam pontos não obrigatórios; contagem de "me perdi".

### Gaps
- Sem estudo empírico sobre distância de câmera e empatia com o personagem em jogos.
- Sem fonte primária de *Hellblade*, *The Last of Us* ou *Breath of the Wild* sobre câmera e intimidade/liberdade nesta rodada.

---

## 10. Sensações → técnicas: clareza competitiva/fairness e comédia/cozy

### Takeaway
Fairness competitiva é **igualdade de informação**: mesmo FOV/aspect, sem vantagem de câmera em 3ª pessoa sobre o que o modelo vê, câmera estável para medir. Clareza (em PvE tático/ARPG) é decidir o que **sempre** precisa estar legível e cortar o resto. Comédia e cozy quase não têm fontes primárias sobre câmera: a evidência é de outros aspectos (comédia física, horizonte sem gerenciar câmera).

### Cited Findings
- *PUBG*: servidores FPP por injustiça percebida do peek em 3ª pessoa. — [S, não aberto] [PC Gamer](https://www.pcgamer.com/pubg-first-person-servers/)
- *Valorant*: FOV fixo e letterbox em ultrawide (sem vantagem periférica). — [S] [TechRadar](https://techradar.com/news/valorant-interview-talking-the-tech-behind-one-of-pcs-most-competitive-shooters)
- *Into the Breach*: clareza acima de ideias legais; mostrar a ação do inimigo antes. — [P via S] [Game Developer](https://gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-)
- *Diablo IV*: outline opcional para leitura rápida. — [P] [Blizzard](https://news.blizzard.com/en-us/article/23954932/combatting-demons-with-accessibility-in-diablo-iv)
- Comédia: House House descreve *Untitled Goose Game* como comédia física/slapstick, ligada a palhaçada, cinema mudo e desenhos antigos. Não encontrei falas sobre câmera. — [P via S] [Red Bull](https://www.redbull.com/us-en/untitled-goose-game-interview)
- Cozy: *Animal Crossing* mantém horizonte/céu sem câmera controlada; *A Short Hike* usa transições suaves entre zonas. — [S] [80.lv](https://80.lv/articles/this-is-your-reminder-that-animal-crossing-new-leaf-s-world-is-a-cylinder/); [P via S, não aberto] [Game Developer](https://gamedeveloper.com/business/road-to-the-igf-adam-robinson-yu-s-i-a-short-hike-i-)

### Inferences
- [I] Fairness competitiva: FOV fixo ou slider com **teto** igual para todos; aspect ratio limitado ou com FOV horizontal normalizado; em 3ª pessoa, validar linha de visão a partir da **cabeça do personagem** para revelar inimigos (ou aceitar peek como mecânica e balancear o mapa); sem shake que altere a mira; viewmodel que não cubra parte diferente da tela por skin/arma; replays/spectator com a mesma câmera. Teste: comparar win rate e tempo-até-detectar por configuração (FOV, aspect, perspectiva) em telemetria; jogadores relatam "morri sem ver"?
- [I] Comédia: câmera que **mostra causa e efeito no mesmo quadro** (o setup e o payoff), distância média-longa para ver o corpo inteiro (comédia física é do corpo), estabilidade para o timing ser do mundo e não da câmera, e às vezes **atraso** proposital para a reação chegar depois (beat cômico). Quebra: câmera perto demais (perde a ação), cortes que matam o timing, shake que mascara a física. Teste: contar risadas/sorrisos em playtest gravado e onde ocorreram; pedir ao jogador que recrie uma piada.
- [I] Cozy: câmera lenta e previsível, sem shake, sem rotações automáticas; ângulo fixo ou poucos ângulos; horizonte/céu visível; zoom confortável para ver o "lar"; nada urgente fora do quadro. Quebra: tremores, cortes bruscos, ameaças escondidas. Teste: escala de calma/estresse antes e depois; frequência de ajustes manuais de câmera (alta = câmera incomodando).

### Gaps
- Não achei fonte primária sobre câmera em jogos de comédia (*Untitled Goose Game*, *Goat Simulator*, *Human: Fall Flat*) nem em cozy (*Stardew*, *Unpacking*).
- Não achei texto da Riot/Blizzard/Valve sobre FOV como política de fairness.

---

## 11. Checklist de cobertura por contexto e por sensação (com lacunas)

### Takeaway
Os contextos com melhor base primária são **fixa/remake**, **plataforma 3D** (Iwata Asks) e **runner** (Canabalt). Os mais fracos são **soulslike lock-on**, **metroidvania/precisão 2D**, **ARPG isométrico** e as sensações **comédia/cozy**. Estudos empíricos existem para ângulo baixo (fora de jogos), FOV e velocidade (resultados conflitantes) e agência e medo (nulo). Nenhum compara diretamente câmeras em horror.

### Cited Findings
- Fontes centrais abertas nesta rodada: [Tuning Canabalt](https://gamedeveloper.com/design/tuning-canabalt); [Iwata Asks Galaxy 2](https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Super-Mario-Galaxy-2/Volume-2-Koizumi-Motokura-Hayakawa-and-Hayashida/4-A-New-Continent/4-A-New-Continent-238140.html); [Iwata Asks 3D World](https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Super-Mario-3D-World/Super-Mario-3D-World/3-An-Instinctively-Good-Feeling-/3-An-Instinctively-Good-Feeling--829583.html); [Wccftech RE2](https://wccftech.com/resident-evil-2-remake-camera/); [VideoGamer RE2](https://www.videogamer.com/?p=90993); [Barlog](https://gamedeveloper.com/business/how-i-god-of-war-i-uses-cameras-to-craft-a-more-intimate-experience); [Itsuno GI](https://gameinformer.com/gamescom-2018/2018/08/24/capcoms-hideaki-itsuno-on-ninja-theory-nico-and-the-difference-between); [Thomas & Pemstein](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2015.00306/full); [MacPherson tese](https://unbscholar.dspace.lib.unb.ca/server/api/core/bitstreams/06071453-bb33-4c34-9fef-deb59836c73e/content); [Engadget Mirror's Edge](https://www.engadget.com/2008/07/17/how-mirrors-edge-fights-simulation-sickness/); [Siliconera SotC](https://www.siliconera.com/graphic-designers-discuss-creating-shadow-of-the-colossus-majestic-world/); [Into the Breach](https://gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-); [Frictional](https://gamedeveloper.com/design/four-ways-to-design-for-horror-from-i-amnesia-i-dev-frictional-games); [Gavin](https://all-things-andy-gavin.com/2011/02/02/making-crash-bandicoot-part-1/); [Mikami](https://gamedeveloper.com/business/shinji-mikami-didn-t-realize-the-impact-of-i-resident-evil-4-i-s-camera); [Blizzard D4](https://news.blizzard.com/en-us/article/23954932/combatting-demons-with-accessibility-in-diablo-iv)
- Não abertos (403/404/truncados/certificado): GameSpot GDC 07 (Gears), PC Gamer (Supreme Commander, Dead Space), GamesRadar (Grim Fandango), Automaton (SH2, truncado), EA Catalyst (404), Springer Holm 2017 e Psychologica Belgica (403), páginas iwataasks.nintendo.com (certificado; usei espelho nintendo.com/en-gb), GDC Vault de *Into the Breach* (assinantes).

### Inferences
**Por contexto**

| Contexto | Técnicas específicas | Gêneros e porquê | Falhas | Especialista vs generalista | Cobertura |
|---|---|---|---|---|---|
| 1ª pessoa | camadas por gênero; olhos vs cabeça; ponto de fixação | horror, FPS, imm. sim, parkour | bob/shake em competitivo; osso animado em parkour | corta camadas que contradizem o objetivo | **média**: parkour forte (DICE); horror por princípios (Frictional); competitivo só secundário; **gap** em números |
| 3ª pessoa free/OTS | distância/ombro por relação a mostrar; câmera muda IA | horror, shooter, ação, plataforma 3D | OTS em hordas; câmera livre em plataforma | câmera + inimigos + dificuldade juntos | **boa** (RE2, Itsuno, Barlog, Iwata) ; **gap** em valores |
| Lock-on | ponto de mira por parte; pitch por tamanho; foco sem trava | soulslike, character action, ARPG de monstros | centro do modelo gigante; câmera sob o chão; zoom "respirando" | define o que sai do quadro e como avisar | **fraca**: nada primário de FromSoftware/Platinum |
| 2D | tempo de reação; quadros estáticos; regiões; regra de co-op | precisão, metroidvania, runner, co-op | mover a câmera no salto difícil; borda escondendo ameaça | câmera nasce com o level design | **média**: runner forte; precisão/metroidvania **gap** primário |
| Top-down/iso | raio de decisão → zoom/ângulo; look-ahead de mira; outline | twin-stick, ARPG, tática, RTS, cozy | perto demais em hordas; rotação em grid; mar de ícones | deriva a câmera da informação necessária | **média**: tática/RTS/twin-stick ok; ARPG e cozy secundários |
| Fixa/rail | plano com função; histerese; referência de input | survival horror clássico, adventure, setpieces | input invertido no corte; sala sem saída visível | edita como montagem | **boa** para remakes/razões; **gap** no processo original de cortes |

**Por sensação**

| Sensação | Técnicas centrais | Por que (raciocínio) | O que quebra | Teste | Cobertura |
|---|---|---|---|---|---|
| Horror/dread | controle de informação; monstro oculto; ângulo fixo; OTS próxima | incerteza + imaginação (Grip; cinema) | exposição prolongada; câmera nervosa constante | gravação + picos + medo 1–7 por segmento; A/B entre grupos | **média**; estudos nulos/indiretos |
| Tensão/vulnerabilidade | olhar para trás custa; FOV estreito; peso | restrição percebida como justa | dano de fora do quadro sem aviso | "foi justo?" + danos off-screen | **fraca-média** |
| Escala/awe | referência de tamanho; ângulo baixo; movimento lento; névoa | percepção de altura (Thomas & Pemstein, efeito pequeno); cinema | enquadrar o gigante inteiro (miniatura) | estimativa de tamanho A/B | **média**; estudo fora de jogos |
| Velocidade | fluxo óptico; FOV; shake; look-ahead em tempo | Holm (FOV↑ = vel↑) vs Gears (FOV↓ + shake) | zoom out; blur forte (Holm) | matching de velocidade; "não deu tempo" | **média**; estudos conflitantes |
| Intimidade | perto, sem cortes, ombro, olhar do personagem | proximidade e continuidade (Barlog) | combate com muitos inimigos; cortes | descrição do personagem; tempo olhando | **média**; sem estudo |
| Liberdade/exploração | câmera livre + recompensa ao olhar; mirantes | agência; descoberta | paredes invisíveis; recentralização agressiva | heatmap de direção; desvios | **fraca-média** |
| Clareza/fairness | FOV/aspect iguais; LoS pela cabeça; outline; preview | igualdade de informação | peek de 3ª pessoa; ultrawide | telemetria por config; "morri sem ver" | **média**, só secundária no competitivo |
| Comédia/cozy | causa+efeito no quadro; estabilidade; horizonte | timing do mundo; calma | cortes que matam o timing; shake | risadas gravadas; calma/estresse | **fraca**: quase só [I] |

### Gaps
- Prioridades para próxima rodada: (1) fonte primária sobre lock-on de soulslike/character action (GDC, CEDEC, Famitsu); (2) câmera de *Celeste*/*Hollow Knight*/*Ori* por devs; (3) Holm et al. 2017 completo (N e condições); (4) texto completo da GDC de Bloober (Lenart) e dos posts de Tsuboyama; (5) qualquer fonte primária sobre câmera em comédia e cozy; (6) estudo que compare fixa vs livre em horror.
- Nenhuma API de Roblox foi pesquisada (fora de escopo).
