# Movimento do personagem por CONTEXTO e por SENSAÇÃO (engine-agnostic)

> Escopo: o que muda no movimento conforme o contexto de jogo e a sensação desejada. NÃO repete o que já está em `01_locomocao_e_assistencias.md` (matemática de locomoção, equações de pulo, coyote time, input buffering, corner correction, fixed timestep).
> Legenda de evidência: **[primary]** = declaração/dado publicado pelo próprio desenvolvedor (inclusive citação direta em entrevista); **[study]** = estudo acadêmico; **[secondary]** = jornalismo/comunidade/medição de terceiros; **[opinion]** = ensaio ou opinião de praticante; **[I]** = inferência minha.
> Data da pesquisa: 2026-12-02. Orçamento de busca limitado (~20 chamadas); muitos números de jogos lançados NÃO foram encontrados publicados pelos devs — isso está marcado em Gaps, nada foi inventado.
> Regra de uso: os exemplos ilustram técnicas; não são receitas para recriar jogos específicos.

---

## (a) Precision platforming em 3D (inclui obstacle course)

### Takeaway
Em 3D o problema central da precisão é **percepção de profundidade**: o jogador não consegue julgar onde vai pousar só pela silhueta. A solução mais citada por desenvolvedores é uma **sombra (blob/drop shadow) projetada exatamente abaixo** do personagem e de objetos no ar, tratada como regra de design e não como enfeite de iluminação; câmera, arcos previsíveis e momentum consistente completam a "justiça" do pulo.

### Cited Findings
- **[primary]** Nintendo descreve como regra das séries 3D Mario: se um objeto está no ar, há uma sombra diretamente abaixo dele; olhando a sombra de uma Coin ou Block o jogador sabe onde deve pular. — [Iwata Asks: Super Mario 3D Land](https://www.nintendo.co.uk/Iwata-Asks/Iwata-Asks-SUPER-MARIO-3D-LAND/Vol-1-SUPER-MARIO-3D-LAND/4-It-s-So-High-I-m-Scared-/4-It-s-So-High-I-m-Scared--216999.html); índice das entrevistas em [iwataasks.nintendo.com](https://iwataasks.nintendo.com/interviews/3ds/super-mario-3d-land/0/3)
- **[primary]** No mesmo jogo, para ser jogável sem o efeito estereoscópico, a equipe fez a sombra do jogador cair exatamente sobre os inimigos, facilitando o stomp; e o jogo foi feito para ser jogável com o 3D depth slider desligado. — [Iwata Asks: Super Mario 3D Land](https://iwataasks.nintendo.com/interviews/3ds/super-mario-3d-land/0/3)
- **[secondary]** Ao adicionar shadow mapping "real", o designer precisa decidir como lidar com a "double shadow" (blob shadow + sombra física); jogos de pulo normalmente dependem da blob shadow para mostrar onde o jogador vai pousar. — [Simon Schreibt (análise de arte técnica)](https://simonschreibt.de/page/3/)
- **[study]** Tese universitária compara blob shadows vs shadow maps em plataformas 3D como pista de profundidade e efeito no gameplay (só li o resumo; resultados não verificados). — [DiVA: Shadows in 3D platformer games](https://www.diva-portal.org/smash/get/diva2:1441836/FULLTEXT01.pdf)
- **[secondary]** Material didático de plataforma 3D trata a sombra blob (opcionalmente toggleável) como o meio de avaliar o ponto de pouso; sem ela, julgar o pouso fica muito mais difícil. — [Game Bootcamp: 3D Platformer](https://seanking11.github.io/gamebootcamp/modules/12-3d-platformer)
- **[secondary]** Jogadores em feedback de jogos indie pedem explicitamente uma sombra direto abaixo do personagem para alinhar pulos; um dev relatou ter compensado a falta dela limitando os pulos de outra forma. — [itch.io thread](https://itch.io/post/51790)

### Inferences
- [I] Técnicas que criam a sensação de "precisão justa" em 3D, por ordem de impacto provável:
  1. **Blob shadow vertical** (raycast para baixo, não depende da luz) sempre visível, inclusive sobre geometria escura; escalar/escurecer pela altura dá leitura de altitude. Em obstacle course multiplayer, desenhar a sombra do *próprio* jogador com prioridade sobre as dos outros.
  2. **Sombras de alvos** (plataformas móveis, coletáveis, inimigos) seguindo a mesma regra, para o jogador alinhar "sombra com sombra".
  3. **Câmera** que mostra o chão de destino: pitch levemente para baixo durante saltos longos, evitar auto-rotação no ar (o input relativo à câmera muda o vetor de movimento no meio do salto), e nunca deixar a câmera ocluir o pouso.
  4. **Arco previsível**: altura e distância máximas fixas por tipo de salto e expostas por level metrics (gaps sempre múltiplos de um valor conhecido). Variação analógica de altura sim, variação escondida não.
  5. **Momentum explícito**: se velocidade de corrida aumenta distância de pulo, a regra deve ser monotônica e visível (animação/poeira/som de "corrida plena").
  6. **Landing assistance** discreta: snap/ledge forgiveness de poucos centímetros na borda de plataformas pequenas, "magnetismo" horizontal leve no ar em direção ao centro de plataformas estreitas quando o input já aponta para lá. Nunca puxar contra o input.
- [I] Em **obstacle course** (corrida/eliminação) a sensação-alvo é "foi culpa minha" mesmo com caos; isso exige que o caos venha de obstáculos legíveis (telegraphing de ciclos) e não da física do próprio personagem. Ver também Playfulness abaixo.
- [I] O que quebra: sombra ausente/escondida por shadow map; câmera que gira sozinha no ar; plataforma cuja colisão é maior/menor que o visual; momentum oculto (ex.: velocidade herdada de plataforma móvel sem pista visual).
- [I] Teste com jogadores: medir taxa de "short/long landing" (cair antes/depois do alvo) vs "lateral miss"; erros de profundidade dominantes indicam problema de leitura (sombra/câmera), erros laterais indicam controle/câmera. A/B com sombra on/off e com câmera fixa vs livre num mesmo trecho; perguntar após cada morte "por que você caiu?" e classificar a resposta (eu errei / o jogo me enganou).

### Gaps
- Não encontrei números publicados por devs de plataformas 3D (velocidade de corrida, altura de pulo em unidades, raio de ledge forgiveness, ângulos de câmera). Comunidade tem medições de vários jogos, mas não verifiquei nenhuma.
- Não abri a tese DiVA completa: não sei se ela encontrou diferença mensurável entre blob shadow e shadow map.
- Não encontrei talk GDC específica sobre "landing assistance" em 3D.

---

## (b) Action/combat 3D: dodge, roll, dash, strafing, i-frames, turn rate, commitment

### Takeaway
A tensão central é **commitment vs responsividade**: o roll/dodge tem duração fixa (o jogador perde controle), e i-frames compensam essa perda; mas se a invencibilidade domina, posicionamento e leitura deixam de importar. Fontes de desenvolvedores com números são raras; a maior parte do material é ensaio de designer/comunidade.

### Cited Findings
- **[primary, estudante/postmortem]** Um postmortem de projeto de game design adicionou i-frames ao roll *porque* o jogador perdia todo o controle durante a animação fixa; a invencibilidade foi ligada/desligada por animation events para não ativar cedo ou tarde demais, e a duração da animação foi ajustada à distância percorrida. — [Uppsala speldesign blog](https://babel.speldesign.uu.se/?p=1166845)
- **[secondary]** Em Path of Exile 2 o dodge roll tem poucos i-frames no início, então funciona sobretudo como ferramenta de movimento; e pode cancelar qualquer animação (ataques e skills). — [Sportskeeda](https://www.sportskeeda.com/mmo/path-exile-2-poe2-dodge-roll-system-iframes)
- **[opinion]** I-frames não cobrem o roll inteiro; direção importa: rolar *através* do hitbox usa os i-frames, rolar para longe pode ser pego quando terminam. — [critpoints.net](https://critpoints.net/2017/07/25/how-iframes-augment-dodge-rolls/)
- **[opinion]** Quando o valor principal do roll é invencibilidade, posicionamento e commitment perdem peso; o jogador precisa entender quanto o roll desloca, quando recupera controle e quando é/não é possível iniciar um roll. — [Problem Machine, "Rolled Flat"](https://www.patreon.com/ProblemMachine/posts/rolled-flat-70625048)
- **[secondary]** Um dev indie relatou ter removido "i-frames após dodge bem-sucedido" porque o código também os concedia após dodges falhos — exemplo de como regras de i-frame vazam e viram exploit. — [itch.io](https://itch.io/post/4582571)

### Inferences
- [I] Eixos de design que definem a sensação no combate (cada um é um knob da skill especializada):
  - **Duração total vs janela de i-frames vs recovery**: roll longo + poucos i-frames + recovery longo = peso/commitment (sensação "souls-like"); dash curto + cancel em quase tudo = agilidade/power fantasy.
  - **Cancel windows**: de quais estados se pode entrar no dodge (attack startup? recovery?) e quais estados podem cancelar o dodge. Expor isso como tabela de transição.
  - **Turning rate**: em combate, rotação instantânea favorece responsividade; rotação limitada (graus/s) durante ataques cria commitment e torna o lado do personagem legível para o inimigo. Estratégia comum [I]: rotação livre em locomoção, limitada em ataques, "tracking window" curta no início do ataque.
  - **Strafing/lock-on**: com lock-on, o movimento vira relativo ao alvo (strafe circular); velocidade de strafe < velocidade de corrida frontal sinaliza vulnerabilidade de recuo.
  - **Distância do dodge como level metric**: o roll deve cobrir de forma confiável o raio dos ataques de área mais comuns; caso contrário a regra "rolar resolve" falha de modo imprevisível.
- [I] O que quebra: i-frames invisíveis (sem feedback de "dodge perfeito"), distância do roll inconsistente em slopes, buffer de dodge longo demais (o personagem rola "sozinho" depois do jogador mudar de ideia), animação que não bate com a hitbox.
- [I] Assists específicos: janela de i-frames maior em dificuldades baixas; "perfect dodge" com slow-mo como feedback; aviso visual/sonoro (telegraph) padronizado por tipo de ataque; buffer só para o último input.
- [I] Teste: gravar input + estado do personagem e medir (1) % de dodges que "tomam dano no último frame"; (2) tempo entre telegraph e input do jogador por tipo de ataque; (3) entrevista "o golpe parecia que pegou?" para detectar mismatch visual/hitbox.

### Gaps
- Nenhuma fonte primária com números de frames de i-frames/recovery de jogos lançados foi aberta. Valores de comunidade para Souls/Elden Ring existem mas não verifiquei — não incluídos.
- Não encontrei talk GDC/declaração de dev sobre turning rate em combate 3D nesta sessão.

---

## (c) Exploração e traversal: climbing, mantling, ledge grab, wall run, slide, swinging, gliding

### Takeaway
Os desenvolvedores citados tratam traversal como mecânica principal que precisa (1) de **incentivo** para ser usada (ganho de velocidade), (2) de **confiança** do jogador (câmera/animação que comunicam antes de acontecer, assist que "puxa" para a superfície) e (3) de **limites** (stamina, gravidade gradual) que definem a métrica do level design. Liberdade de traversal total complica o level design.

### Cited Findings
- **Wall run (Titanfall)** — [Game Developer: Getting Titanfall's controls just right](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right):
  - **[primary]** Primeiro protótipo: o jogador andava livremente em paredes sendo *puxado em direção a elas* em vez de cair; depois foi adicionada gravidade puxando gradualmente para baixo (John Haggerty).
  - **[primary]** "Training people to trust the wall is hard because it looks like you're going to fall" — resolvido via level design (seções de treino; wall run forçado no início da campanha de Titanfall 2).
  - **[primary]** Incentivo: "Why would you wall-run when you can just run around?" — resposta: boost de velocidade; pular da parede dá boost extra; slide dá "a little boost when you start it".
  - **[secondary/artigo]** Acrobacias chegam a ~30 mph, mais que o dobro do sprint do pilot; air-strafing herdado da Source engine permite as maiores velocidades.
  - **[primary]** Câmera: tilt da view começando *já no pulo em direção à parede* (antes do wall run começar) para antecipação (Todd Alderman); tilt para longe da parede enquanto corre. Landing view bob escalado pela altura da queda (Rayme Vinson) "feel way more real".
  - **[primary]** Motion sickness: view bob com crosshair fixo causava náusea; "Any time we move the view without your input that can cause motion sickness" (Haggerty).
  - **[primary]** Detecção de parede é difícil: distinguir slopes de walls, ignorar laterais de degraus; Titanfall 2 alterou o início de wall run perto do topo da parede para o jogador não cair por cima.
  - **[primary]** Prototipado por dias numa área de Half-Life 2, "a few hundred" iterações.
- **[secondary]** Após o tech test de 2016, Respawn disse que deixaria o wall run mais rápido e o encadeamento mais fácil para preservar momentum (havia efeitos que desaceleravam o jogador). — [Windows Central](https://www.windowscentral.com/respawn-entertainment-addresses-feedback-titanfall-2s-recent-tech-test); [Trusted Reviews](https://www.trustedreviews.com/news/titanfall-2-to-receive-gameplay-changes-after-underwhelming-tech-test-2937406)
- **[secondary]** Em Apex Legends, Respawn reduziu wall run livre e construiu sobre o knee-slide de Titanfall 2 para manter momentum em descidas. — [SI Videogames: making of Apex](https://videogames.si.com/features/apex-legends-making); ver também [PC Gamer](https://www.pcgamer.com/au/titanfall-dev-explains-why-apex-legends-doesnt-have-titans-or-wall-running-or-double-jumping)
- **Climbing + stamina (Breath of the Wild)**:
  - **[primary, via entrevista]** Fujibayashi: escalar consome stamina; ao esgotar, em vez de cair, o jogador pode apertar um botão e deslizar parede abaixo. — [Kotaku](https://kotaku.com/1793018219)
  - **[primary, via entrevista]** Uma versão permitia recuperar stamina cravando a arma na parede e descansando; foi cortada por desaprovação de Miyamoto. — [GameSpot](https://www.gamespot.com/articles/new-tales-from-the-making-of-zelda-breath-of-the-w/1100-6449174/); [Siliconera](https://www.siliconera.com/breath-wild-cut-idea-made-possible-regain-stamina-climbing/)
  - **[primary, via relato]** Miyamoto passou cerca de uma hora só escalando árvores no protótipo; a equipe percebeu que escalar podia ser tão divertido quanto cavalgar e lutar. — [Nintendo Life](https://www.nintendolife.com/news/2017/03/shigeru_miyamoto_spent_a_lot_of_time_climbing_trees_in_zelda_breath_of_the_wild)
- **Swinging (Marvel's Spider-Man)**:
  - **[primary, via artigo]** Iniciar e completar um swing está num único botão; pêndulo é a base física; levou ~3 anos para acertar. — [GamesRadar](https://www.gamesradar.com/it-took-three-whole-years-for-insomniac-to-get-marvels-spider-mans-web-swinging-just-right); [Game Developer](https://gamedeveloper.com/design/making-insomniac-s-i-spider-man-i-do-what-a-spider-can)
  - **[primary, não aberto]** Talk GDC 2019 "Concrete Jungle Gym: Building Traversal in Marvel's Spider-Man" (Doug Sheahan) sobre evolução do swing para usabilidade. — [GDC news](https://gdconf.com/news/swing-gdc-and-learn-about-making-marvels-spider-man-top-bottom)
  - **[secondary, não verificado]** Agregador afirma que na talk GDC 2024 de Spider-Man 2 a física "aprimorada" foi balanceada contra forças manipuladas, com controle do jogador vencendo. — (fonte de terceiros citada na busca; verificar no GDC Vault)
  - **[primary, não aberto]** Postmortem GDC 2019 de Jamie Fristrom sobre o swing de Spider-Man 2 (2004), comparando com Bionic Commando e o jogo da Insomniac. — [GDC Vault](https://gdcvault.com/play/1025725/Classic-Game-Design-Postmortem-Swinging)
- **Gliding/climbing casual (A Short Hike)**:
  - **[primary, via entrevista]** Adam Robinson-Yu tentou fazer o simples mover e planar serem divertidos para que paisagens fossem para "jogar", não só olhar. — [Game Developer: Road to the IGF](https://www.gamedeveloper.com/disciplines/road-to-the-igf-adam-robinson-yu-s-i-a-short-hike-i-)
  - **[secondary]** Golden Feathers determinam stamina para correr, escalar e pulos no ar; chegar ao topo com menos de sete é possível, só mais difícil. — [Wikipedia](https://en.wikipedia.org/wiki/A_Short_Hike)
  - **[primary, via entrevista]** É difícil desenhar níveis interessantes quando o jogador pode simplesmente voar para qualquer lugar. — [Game Pilgrim](https://gamepilgrim.com/2020/02/26/developer-interview-adam-robinson-yu/)

### Inferences
- [I] Padrão comum às fontes: **traversal = (gatilho, assist de aderência, recompensa, limite, leitura)**.
  - Gatilho: contexto automático (mantle ao encostar + pular) ou botão dedicado; um botão para o loop inteiro (Spider-Man) reduz carga.
  - Assist de aderência: atração à superfície (Titanfall), snap para ledge, auto-alinhamento ao ponto de swing.
  - Recompensa: velocidade maior que o chão, ou acesso a lugares.
  - Limite: stamina (BotW, A Short Hike), gravidade gradual no wall run, duração máxima.
  - Leitura: animação/câmera **antecipando** a mudança de estado (tilt antes do wall run), UI de stamina perto do personagem.
- [I] Implicação de level metrics: cada habilidade define números que o level designer precisa (altura máx. de mantle, comprimento máx. de wall run, distância de glide por altura perdida = glide ratio, stamina em segundos de escalada). Liberdade total (fly anywhere, climb anywhere) troca level design de "caminho" por level design de "atratores" (pontos de interesse visíveis).
- [I] Falha de stamina "suave" (deslizar em vez de cair) é um padrão de forgiveness transferível para qualquer contexto de exploração.
- [I] O que quebra: superfícies ambíguas (parece escalável e não é, ou vice-versa) → precisa de linguagem visual consistente; câmera que gira sozinha durante traversal (náusea); assist que puxa contra o input; transições sem animação de antecipação.
- [I] Teste: mapa de calor de tentativas de mantle/ledge grab falhas; contagem de "intent misses" (jogador apertou o botão perto de uma borda e nada aconteceu); questionário de enjoo (ex.: Simulator Sickness Questionnaire) para traversal em primeira pessoa; observar se o jogador *escolhe* a traversal quando o chão também serve (teste do "por que eu faria wall run?").

### Gaps
- Não obtive números de Spider-Man (forças, velocidades, ângulos) — talk não aberta.
- Sem fontes primárias sobre mantling/ledge grab (alturas, janelas) de jogos tipo Uncharted/Assassin's Creed nesta sessão.
- Não verifiquei a talk GDC 2017 de BotW diretamente; as citações de stamina vêm de entrevistas.

---

## (d) Horror e vulnerabilidade

### Takeaway
A fonte primária encontrada (Frictional) não dá números de movimento: ela prioriza o **objetivo emocional antes de "fun"** e a remoção de poder (sem combate, sem upgrades). Para movimento, a lição transferível é que tudo que aumenta controle/poder do jogador tende a dissolver o medo; o risco é frustração, que deve ser testada pela própria equipe porque feedback verbal de jogadores sobre emoção subconsciente é pouco confiável.

### Cited Findings
- **[primary, via entrevista]** Thomas Grip (Frictional): começar pelo objetivo emocional, não por "fun"; adições como weapon upgrades "destroy the horror element". — [Game Developer: Four ways to design for horror](https://gamedeveloper.com/design/four-ways-to-design-for-horror-from-i-amnesia-i-dev-frictional-games)
- **[primary, via entrevista]** Grip: o efeito deve ser sentido — "You have to play it yourself, and put yourself in the position of a new player, and just feel it"; "It's very hard to judge how successful you are, based on the feedback you get back from people." Frictional faz sessões longas de uma vez e edita o que não funciona. — [Game Developer](https://gamedeveloper.com/design/four-ways-to-design-for-horror-from-i-amnesia-i-dev-frictional-games)
- **[primary, via entrevista]** Base de Amnesia: primeira pessoa + interações físicas; Soma descrito como "slower-paced". — [mesma fonte](https://gamedeveloper.com/design/four-ways-to-design-for-horror-from-i-amnesia-i-dev-frictional-games)
- **[opinion]** Grip argumenta em ensaio que a escolha mais importante provavelmente é não ter combate num jogo de horror. — referenciado via [Game Developer interview](https://www.gamedeveloper.com/game-platforms/interview-how-frictional-games-does-frightening-without-fighting) (não aberto)
- **[opinion, fonte fraca]** Ensaio genérico afirma que velocidade pura mina o medo sustentado e por isso jogos de horror impõem stamina ou barreiras. — [alibaba.com product-insights](https://www.alibaba.com/product-insights/why-do-video-game-characters-run-so-slowly-in-horror-games-design-choice.html) (baixa qualidade; incluído só para registrar a tese comum, sem valor de evidência)

### Inferences
- [I] Técnicas que costumam produzir vulnerabilidade (não garantidas; testar):
  - Aceleração e desaceleração mais lentas; **turn rate limitado** e câmera com peso (o jogador não consegue checar as costas instantaneamente).
  - Sprint curto com **stamina** e recuperação lenta; sinal de exaustão por **áudio** (respiração) em vez de barra, mantendo a tela limpa.
  - Velocidade do perseguidor ligeiramente acima da do jogador em reta, mas abaixo em curvas/portas (escapes dependem de rota, não de reflexo).
  - Interações físicas lentas (abrir porta com o mouse/stick, como base de Amnesia) transformam ações comuns em tempo exposto.
  - Head bob/respiração/passos audíveis: o próprio jogador vira fonte de ruído (ponte para stealth).
- [I] O que causa frustração em vez de medo: morte por input que não respondeu (movimento lento ≠ input lento; manter **latência baixa** mesmo com aceleração baixa), perseguições que dependem de colisão em quinas, checkpoints longos (medo vira tédio na repetição), stamina sem leitura clara.
- [I] Assists: perseguidores com "rubber band" que não pegam o jogador em fuga correta; colisão suavizada em portas/quinas durante perseguição; reduzir punição (checkpoint perto) sem reduzir ameaça.
- [I] Teste: além de playtest interno (recomendação de Grip), usar medidas comportamentais em vez de perguntas — tempo parado, frequência de olhar para trás, recusa em avançar, mortes repetidas no mesmo ponto (sinal de frustração) vs primeira morte (sinal de tensão). Fisiologia (frequência cardíaca/EDA) é opção de laboratório.

### Gaps
- Nenhum número publicado de velocidade/stamina de jogos de horror encontrado.
- Não abri o blog da Frictional ("Useful Tips for Horror Game Designers"); não encontrei declaração primária específica sobre velocidade de movimento e medo.
- Sem estudo acadêmico sobre velocidade de movimento e medo nesta sessão.

---

## (e) Competitive shooter: strafe acceleration, slide, bhop, counter-strafing, fairness

### Takeaway
Em shooters competitivos o movimento é decidido **junto com a precisão das armas e a rede**: Riot penaliza a precisão em movimento e torna o "parar" rápido (counter-strafe) uma skill; Respawn decidiu remover uma tech de movimento citando acessibilidade, legibilidade e counterplay — e depois adiou por efeitos colaterais. Fairness = o adversário consegue ler e responder ao movimento.

### Cited Findings
- **[primary]** Dev da Riot (Riot_Classick): a maioria das armas (exceto shotguns) não deve ser confiável em movimento pleno; walking ainda tem mais spread/recoil que parado/agachado, mas permite "a few accurate shots" a quem se move "methodically and pre-aim properly"; walk-peek não deve ser alta chance de sucesso. — [devtrackers.gg (post Reddit da Riot)](https://devtrackers.gg/valorant/p/f29d0021-walking-running-accuracy-too-high)
- **[primary]** Mesma fonte, transições com Phantom (input humano, testes de terceiro citados pela Riot, frame rate inconsistente, tamanho de amostra não informado): counter-strafe padrão Run→Walk 0,055 s, Run→DeadZone 0,104 s, Run→Stop 0,160 s; walk bind sem counter-strafe 0,065 / 0,110 / 0,170 s. Conclusão do dev: soltar a tecla ou counter-strafe para mais rápido; walk bind faz o 1º tiro sair na transição. Jogador atingido andando fica "nearly rooted". — [devtrackers.gg](https://devtrackers.gg/valorant/p/f29d0021-walking-running-accuracy-too-high)
- **[primary]** Riot discute que o problema de atirar logo após counter-strafe é maior para quem o faz bem, porque é o timing alvo da memória muscular (contexto de peeker's advantage). — [VALORANT: On Peeker's Advantage & Ranked](https://playvalorant.com/en-gb/news/game-updates/04-on-peeker-s-advantage-ranked/)
- **[secondary]** Havia uma "deadzone" em que a precisão volta a ~30% da velocidade máxima; combinada com counter-strafe permitia precisão plena "em corrida". Patch 2.02 aumentou o erro de rifles em movimento. — [GGRecon](https://www.ggrecon.com/articles/valorant-shooting-accuracy); [GameSpot 2.02](https://www.gamespot.com/articles/valorant-202-patch-notes-are-live-now/1100-6487040/)
- **[primary, via tweet reportado]** Respawn (2021) anunciou remoção do tap-strafing: "It's inaccessible, lacks readability/counterplay, and is exacerbated by movement abilities." — [PC Gamer](https://www.pcgamer.com/apex-legends-tap-strafing-removed)
- **[primary, via entrevista]** John Larson (Respawn) chamou tap-strafing de "forbidden fruit", removido para conter mobility creep, admitindo "the player in me loves the idea of it for skill expression"; disse que trabalharam com pros para que wall bounce etc. não mudassem drasticamente o skill cap. — [Dexerto](https://Dexerto.com/apex-legends/respawn-defends-apex-legends-tap-strafe-removal-criticism-1644249/); [PC Gamer](https://pcgamer.com/apex-legends-developer-explains-why-a-fan-favourite-movement-trick-has-to-die)
- **[secondary]** A mudança foi depois adiada por "unexpected side effects". — [PC Gamer](https://pcgamer.com/apex-legends-tap-strafing-nerf-has-been-delayed)
- **[secondary]** Debate controller vs mouse: parte da comunidade comparou tap-strafe (só viável em M&K) ao aim assist de controle. — [Den of Geek](https://www.denofgeek.com/?p=707258)
- **[primary/artigo]** Titanfall: air-strafing herdado da Source permite as maiores velocidades. — [Game Developer](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right)

### Inferences
- [I] Decisões-chave para uma skill de movimento competitivo:
  1. **Acoplamento movimento↔precisão**: definir estados (run/walk/crouch/stop) com spread distintos e o *tempo* para cair entre eles; é isso que cria counter-strafing como skill (desaceleração ativa > passiva).
  2. **Strafe acceleration** curta o bastante para duelos ADAD legíveis, longa o bastante para que parar exija ação.
  3. **Slide**: pequeno boost inicial, sem ganho cumulativo, salvo se a tech for desejada (ver skill ceiling).
  4. **Legibilidade**: animação de terceira pessoa deve representar a velocidade real (hitbox e visual alinhados); mudanças de direção instantâneas de tap-strafe foram criticadas exatamente por falta de leitura.
  5. **Paridade de input**: techs só possíveis em um dispositivo criam questão de fairness em crossplay.
  6. **Rede**: peeker's advantage e estados percebidos (o alvo já parou na tela dele) influenciam a percepção de "ele acertou correndo".
- [I] Teste: telemetria de precisão por estado de movimento; taxa de kills obtidos em movimento pleno por arma; comparar distribuição de skill (top 1% vs mediana) no uso de uma tech; perguntar a quem morreu "você entendeu o que o oponente fez?".

### Gaps
- Status atual do tap-strafing em Apex não verificado (fontes de 2021).
- Sem valores oficiais de velocidade/aceleração de Valorant, CS ou Apex nesta sessão; não verifiquei arquivos de jogo nem medições de comunidade.
- Nenhuma declaração primária de dev sobre bunny hop (Quake/Source) encontrada nesta sessão.

---

## (f) Stealth: crouch, ruído, speed tiers

### Takeaway
O exemplo com fala direta do designer mostra duas lições: (1) **tornar o ruído visível** (anéis de som que, se tocam o inimigo, ele ouve) e **binarizar** o estado de visibilidade aumenta a legibilidade; (2) tiers de velocidade intermediários podem não ser usados — no protótipo de Mark of the Ninja ninguém andava na velocidade "walk".

### Cited Findings
- **[primary, via entrevista]** Nels Anderson: todo ruído que inimigos podem ouvir é visualizado com um sound radius; se o anel sobrepõe um inimigo, ele ouve. — [Game Developer: Reinventing stealth in 2D](https://www.gamedeveloper.com/design/reinventing-stealth-in-2d-with-i-mark-of-the-ninja-i-)
- **[primary, via entrevista]** Anderson: no início o visual não correspondia ao quão "alto" era o som, embora internamente o jogo modelasse vários alcances diferentes. — [Game Informer Afterwords](https://www.gameinformer.com/b/features/archive/2012/10/15/afterwords-mark-of-the-ninja.aspx)
- **[primary, via artigo]** Conceito inicial: sneak sem ruído, walk pouco ruído, run muito ruído — "No one moved at the walking speed--ever." — [Giant Bomb](https://giantbomb.com/posts/the-long-road-from-ninja-to-mark-of-the-ninja)
- **[primary, via entrevista]** Luz/escuridão "totally binary", em contraste com visibility meters. — [GamesBeat](https://gamesbeat.com/inspiration-behind-mark-of-the-ninja/)
- **[secondary]** Guardas são sempre mais barulhentos que o ninja (têm foley de movimento; o ninja não). — [Designing Sound](https://designingsound.org/2013/06/the-dynamics-of-mark-of-the-ninja)
- **[primary, não aberto]** Lista de "cinco regras de stealth" de Anderson. — [Game Developer](https://gamedeveloper.com/design/-i-mark-of-the-ninja-i-s-five-stealth-design-rules); [PC Gamer](https://pcgamer.com/stealth-game-design-mark-of-the-ninja)

### Inferences
- [I] Em 3D: speed tiers (crouch/walk/run/sprint) só funcionam se cada tier tiver **trade-off claro** (ruído × velocidade) e se o jogador souber o raio atual; senão ele colapsa para "o mais rápido seguro" e um tier fica morto (lição do "ninguém andava"). Preferir 2–3 tiers e expor ruído por UI diegética ou anel no chão.
- [I] Superfícies com ruído diferente (metal, água, vidro) multiplicam o raio — exige linguagem visual do chão.
- [I] Ruído do inimigo > ruído do jogador (assimetria de foley) dá informação de posição e reduz frustração.
- [I] Teste: telemetria de tempo em cada tier (tier < 5% de uso = candidato a corte); taxa de detecções que o jogador considera "injustas" (perguntar logo após detecção); A/B com visualização de ruído on/off.

### Gaps
- Sem números de raio de ruído/velocidades publicados pelos devs.
- Sem fontes primárias sobre stealth 3D (Thief, Splinter Cell, Hitman) nesta sessão.

---

## (g) Cozy/casual: forgiveness e baixa punição

### Takeaway
A pesquisa encontrou pouco material primário específico. O exemplo citado (A Short Hike) mostra movimento casual como **brinquedo** (mover e planar já são divertidos) com stamina que gateia, mas não bloqueia rigidamente o progresso.

### Cited Findings
- **[primary, via entrevista]** Robinson-Yu: fazer mover e planar divertidos para que paisagens sejam para jogar, não só para olhar. — [Game Developer](https://www.gamedeveloper.com/disciplines/road-to-the-igf-adam-robinson-yu-s-i-a-short-hike-i-)
- **[secondary]** Progresso possível com menos penas (stamina) que o "esperado", só mais difícil. — [Wikipedia](https://en.wikipedia.org/wiki/A_Short_Hike)
- **[opinion]** Resenha descreve gliding como satisfatório e fácil de controlar; outra crítica observa que o jogo remove a periculosidade da escalada. — [Medium review](https://medium.com/@oliverrevolta/a-short-hike-review-nintendo-switch-c89f9ecfc271); [Escapist](https://escapistmagazine.com/?p=26233)
- **[primary, via relato]** BotW: esgotar stamina vira deslizar em vez de cair (forgiveness em traversal). — [Kotaku](https://kotaku.com/1793018219)

### Inferences
- [I] Técnicas: aceleração rápida mas com overshoot/suavização visual (personagem "fofo"), quedas sem dano ou com dano mínimo, respawn instantâneo no último chão seguro, glide como "rede de segurança" universal, câmera mais distante e lenta, sem estados de falha por timing apertado, animações de idle/encostar que recompensam parar.
- [I] O que quebra: punição escondida (perder itens), precisão exigida em trechos obrigatórios, câmera brusca.
- [I] Teste: medir abandono após quedas; perguntar adjetivos ("relaxante", "irritante"); observar se o jogador explora "por brincadeira" (movimento sem objetivo) — sinal de que o movimento em si é recompensador.

### Gaps
- Nenhuma talk/postmortem primário sobre movimento em jogos cozy (Animal Crossing, Stardew etc.) nesta sessão.
- Sem números.

---

## Sensações → técnicas de movimento

### Takeaway
A pesquisa acadêmica reconhece aceleração/desaceleração como variável que muda a sensação (há estudo controlado dedicado), mas os resultados não foram acessados; o resto vem de opinião de praticantes e de devs. A regra mais consistente: **duração de aceleração/desaceleração e air control controlam o eixo peso↔controle**, e câmera/áudio/animação "vendem" a sensação sem mudar a física.

### Cited Findings
- **[study]** Dahl & Kraus (2015) mediram como a game feel é influenciada pela aceleração e desaceleração do avatar num plataforma 2D, com jogadores descrevendo a sensação entre rodadas enquanto a resposta de movimento era ajustada. Resultados não lidos. — [researchr](https://researchr.org/publication/DahlK15); [DOI via unpaywall](https://unpaywall.org/10.1145%2F2818187.2818275)
- **[study, survey]** Pichlmair & Johansen definem game feel design como o design intencional do impacto afetivo da interação momento-a-momento, e notam a distinção de Wilson entre "Game Feel" (sensação positiva de controle de Swink) e "game feel". — [arXiv 2011.09201](https://arxiv.org/pdf/2011.09201)
- **[opinion]** Períodos longos de aceleração/desaceleração dão peso; curtos dão mais controle. — [Game Developer: Game feel tips III](https://gamedeveloper.com/design/game-feel-tips-iii-more-on-smooth-movement)
- **[opinion]** Air acceleration muito baixa impede corrigir a trajetória e dá sensação de "heaviness"; gravidade e air acceleration devem ser ajustadas juntas. — [Game Developer: Platformer controls, limpness and rigidity](https://gamedeveloper.com/design/platformer-controls-how-to-avoid-limpness-and-rigidity-feelings)
- **[secondary/anedota]** Log de playtest: muitos jogadores dizem preferir mais controle, embora abrir mão de parte dele possa "sentir" melhor subconscientemente. — [One Platform devlog](https://swescot.itch.io/oneplatform/devlog/94278/one-platforms-movement)
- **[primary]** Titanfall: "all of your senses" — áudio, gun view e inércia afetam a sensação; landing bob escalado pela altura; tilt de câmera antecipatório. — [Game Developer](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right)
- **[primary]** Animação: "Everything we're doing, we think about what it's going to look like when you do it" (Grigsby, Respawn). — [mesma fonte](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right)

### Inferences
Tabela de knobs por sensação [I] (direções, não valores; validar com teste):

| Sensação | Aceleração/desaceleração | Turn behavior | Air control | Animation vs physics | Câmera | Áudio/feedback |
|---|---|---|---|---|---|---|
| **Weight/heaviness** | ramp longo, desaceleração com skid | turn rate limitado, pivô com perda de velocidade | baixo | animation-driven (root motion) aceitável; anticipation frames | lag/inércia maior, shake no pouso | passos graves, impacto no pouso escalado por altura |
| **Agility/freedom** | ramp curto, desaceleração curta | quase instantâneo, sem perda | alto, double jump/dash | physics/código dirige, animação segue | responsiva, FOV levemente maior | whoosh curtos, sem bloqueio |
| **Speed/flow** | top speed alta só após manter input; boosts encadeáveis (wall run → jump) | curvas suaves preservam momentum | médio, preserva velocidade horizontal | física preserva momentum entre estados | FOV aumenta com velocidade, tilt, motion lines | vento crescente com velocidade |
| **Precision/control** | ramp curto e simétrico, sem overshoot | instantâneo | alto e consistente | código dirige; animação nunca atrasa input | estável, sem auto-rotação no ar | feedback nítido de pouso/contato; sombra |
| **Vulnerability** | lenta, sprint curto c/ stamina | limitado, câmera também | baixo | animações longas de interação | próxima, campo de visão restrito | respiração, passos do próprio jogador audíveis |
| **Power fantasy** | rápida + cancels | instantâneo ou "snap" a alvos | alto, abilities aéreas | animação exagerada mas cancelável | shake/hitstop em ações fortes | impactos fortes, sons longos |
| **Playfulness** | física com overshoot, ragdoll/tropeço | com inércia cômica | médio | physics-driven, reações físicas | mais distante | sons cômicos, squash & stretch |

- [I] **Animation-driven vs physics-driven**: root motion dá peso e coerência visual mas aumenta latência percebida; código/física dá controle. Híbrido comum: física decide a posição, animação faz matching (warp/IK) — mantém responsividade com aparência de peso.
- [I] **Camera coupling** pode criar a sensação sem mudar a física (FOV por velocidade, lag de câmera para peso), mas mover a view sem input do jogador causa enjoo (ver citação de Haggerty).
- [I] Ressalva: sensações não são garantidas; Dahl & Kraus e o log de playtest indicam que preferências declaradas ≠ sensação vivida. Teste: (1) A/B cego de parâmetros com escala de adjetivos (pesado/leve, controlável/escorregadio), (2) tarefa padronizada (percurso cronometrado, taxa de erro), (3) comparar declaração com desempenho.

### Gaps
- Resultados do estudo Dahl & Kraus não acessados.
- Swink, *Game Feel* (2008), é a referência clássica (ADSR para movimento etc.), mas não foi aberto nesta sessão — não cito números dele.
- Sem estudo sobre áudio e percepção de peso nesta sessão.

---

## Skill ceiling vs acessibilidade (emergent tech)

### Takeaway
A única decisão documentada com fala direta do dev nesta pesquisa (Respawn/tap-strafing) usa três critérios: **acessibilidade, legibilidade/counterplay e interação com outras habilidades (mobility creep)** — e reconhece o custo em skill expression. Riot, ao contrário, *institucionalizou* uma skill de movimento (counter-strafe) e ajustou números para que fosse necessária. Titanfall manteve air-strafing herdado como fonte da velocidade máxima.

### Cited Findings
- **[primary]** Respawn: tap-strafing é "inaccessible, lacks readability/counterplay, and is exacerbated by movement abilities". — [PC Gamer](https://www.pcgamer.com/apex-legends-tap-strafing-removed)
- **[primary, via entrevista]** Larson: "forbidden fruit"; remoção para conter mobility creep; "the player in me loves the idea of it for skill expression"; trabalho com pros para não mudar drasticamente skill caps de outras techs. — [Dexerto](https://Dexerto.com/apex-legends/respawn-defends-apex-legends-tap-strafe-removal-criticism-1644249/)
- **[secondary]** Pros e jogadores de PC protestaram (skill-based, comparação com aim assist); outros apoiaram por fairness em crossplay; a técnica não era considerada bug/cheat. — [Inven Global](https://labs.invenglobal.com/articles/14998/apex-legends-removes-tap-strafing-causing-backlash-from-pros); [Den of Geek](https://www.denofgeek.com/?p=707258)
- **[secondary]** Respawn adiou a mudança por "unexpected side effects" (discordância entre intenção e implementação). — [PC Gamer](https://pcgamer.com/apex-legends-tap-strafing-nerf-has-been-delayed)
- **[primary]** Riot: movimento pleno não deve ser confiável para atirar; se ficar, "definitely look to correct it". — [devtrackers.gg](https://devtrackers.gg/valorant/p/f29d0021-walking-running-accuracy-too-high)
- **[primary/artigo]** Titanfall: air-strafing da Source é como se atingem as maiores velocidades. — [Game Developer](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right)

### Inferences
- [I] Checklist de decisão para uma tech emergente (derivado dos critérios acima):
  1. É **legível** para o oponente/observador (animação mostra o que acontece)?
  2. Tem **counterplay**?
  3. É **acessível** em todos os inputs suportados, ou cria assimetria de dispositivo?
  4. **Compõe** com outras habilidades gerando creep (velocidade multiplicativa)?
  5. Contexto: single-player/speedrun (tolerar, até celebrar) vs competitivo (submeter aos itens 1–4).
  6. Remover tem efeitos colaterais no código de movimento? (caso do adiamento).
- [I] Alternativa intermediária: "domesticar" a tech — limitar ganho (cap de velocidade), dar animação/som próprios (legibilidade), tornar acessível por outro input.

### Gaps
- Sem declarações primárias sobre bunny hop em Quake/Source/CS ou sobre wavedash; não cito decisões dessas equipes.
- Não verifiquei se o tap-strafing foi efetivamente removido ou mantido depois do adiamento.

---

## Checklist de cobertura (por contexto e por sensação)

### Takeaway
Cobertura boa em: 3D precision (leitura por sombra), traversal (wall run, climbing/stamina), competitive (counter-strafe, decisão de skill ceiling), stealth (visualização de ruído). Cobertura fraca: números de combate (i-frames), horror (só filosofia), cozy (um exemplo), estudos acadêmicos (resultados não lidos).

### Cited Findings
- Ver seções acima; nenhuma fonte nova aqui.

### Inferences
**Por contexto**

| Contexto | Sensação-alvo | Técnicas | Números de jogos lançados | Assists | Teste | Status |
|---|---|---|---|---|---|---|
| (a) 3D precision / obstacle course | precisão justa | sim (primary: sombra) | não | [I] | [I] | parcial — falta números e landing assist primário |
| (b) Combate 3D | commitment vs responsividade | sim (opinion/secondary) | não | [I] | [I] | parcial — sem i-frames oficiais, sem turn rate primário |
| (c) Traversal | liberdade/fluxo | sim (primary: Titanfall, BotW, Spider-Man) | ~30 mph (artigo) | sim (primary: atração à parede, slide ao esgotar stamina) | [I] + prototipagem iterativa (primary) | bom — falta mantling/ledge e números de swing |
| (d) Horror | vulnerabilidade | filosofia (primary) + [I] | não | [I] | primary (playtest interno) + [I] | fraco |
| (e) Competitive | fairness/skill | sim (primary: Riot, Respawn) | sim: tempos de transição Riot (s) | n/a | [I] | bom — falta bhop primário, velocidades oficiais |
| (f) Stealth | controle tenso/legível | sim (primary: Mark of the Ninja) | não | [I] | [I] | parcial — sem stealth 3D |
| (g) Cozy | relaxamento/brincadeira | pouco (primary curto) | não | [I] | [I] | fraco |

**Por sensação**

| Sensação | Status |
|---|---|
| Weight/heaviness | opinion + [I]; estudo existe mas não lido |
| Agility/freedom | [I] + Titanfall (primary) |
| Speed/flow | primary (Titanfall boosts, air-strafe) |
| Precision/control | primary (sombras Mario) + opinion (air control) |
| Vulnerability | fraco (filosofia Frictional + [I]) |
| Power fantasy | apenas [I] — GAP |
| Playfulness | apenas [I] — GAP (Fall Guys e similares não pesquisados) |

### Gaps
- Fontes sugeridas e não abertas: GDC Vault "Concrete Jungle Gym" (Spider-Man), GDC 2017 BotW talk, Swink *Game Feel*, Dahl & Kraus full text, blog da Frictional, "five stealth rules" de Anderson, talks de Doom Eternal (dash/push-forward combat), Fall Guys (física/playfulness), Mirror's Edge (body awareness em 1ª pessoa), Uncharted/Assassin's Creed (climbing).
- Power fantasy e playfulness não têm nenhuma fonte primária nestas notas.
- Nenhum número com frame rate explícito foi encontrado publicado por devs (os tempos da Riot estão em segundos, sob "inconsistent frame rates").
