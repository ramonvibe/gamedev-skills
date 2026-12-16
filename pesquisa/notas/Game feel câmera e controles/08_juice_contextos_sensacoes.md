# Juice e feedback por CONTEXTO e por SENSAÇÃO (engine-agnostic)

> Complementa `04_juice_e_feedback.md` (hit stop, screen shake, squash & stretch, partículas, som e haptics em geral já estão lá; não foram repesquisados aqui).
> Etiquetas de evidência: **[primário]** = fala/texto do próprio dev ou da autoridade; **[estudo]** = estudo empírico (n indicado); **[secundário]** = jornalismo, wiki, resumo de terceiro; **[opinião]** = opinião de praticante; **[I]** = inferência minha, a testar.
> Data da pesquisa: 2026-12-02. "Não aberto" = só vi resumo/snippet de busca, não o texto completo.
> Aviso geral: nenhuma sensação é garantida por uma técnica. Toda recomendação [I] abaixo é hipótese de design, e cada contexto traz um método de teste.

---

## 0. Base empírica transversal: o que os estudos de "juiciness" dizem (ler antes dos contextos)

### Takeaway
O estudo mais forte disponível (Kao et al., CHI 2024, n=1.699, pré-registrado) mostra que feedback amplificado **dependente de sucesso** (dispara só quando o golpe acerta, o inimigo morre etc.) aumenta competência, efetância e curiosidade, enquanto amplificar o feedback da **ação pura** (o swing, não o acerto) pode *reduzir* competência ao ocultar o vínculo ação→consequência. Kao 2020 (n=3.018) sugere um efeito "goldilocks": nem zero, nem extremo.

### Cited Findings
- **[estudo, aberto]** Kao, Ballou, Gerling, Breitsohl & Deterding, "How does Juicy Game Feedback Motivate? Testing Curiosity, Competence, and Effectance", CHI 2024. Experimento online pré-registrado, **n=1.699**, action RPG próprio (estilo top-down tipo Diablo), desenho **2×2 + controle**: amplificação (volume de feedback), *success dependence* (sim/não) e variabilidade (sim/não). Eventos com feedback: movimento, enemy hit, enemy kill, potion pickup, ganho de XP/level up. 10 min obrigatórios, depois playtime voluntário medido. — [DOI 10.1145/3613904.3642656](https://doi.org/10.1145/3613904.3642656) (PDF via [KIT repository](https://publikationen.bibliothek.kit.edu/1000171104/152952099))
  - *Success dependence* melhorou **todos** os motivos medidos (curiosidade, efetância, competência); a amplificação, "inesperadamente", os reduziu. — mesma fonte
  - Mecanismo proposto: na condição amplificada não dependente de sucesso, a grande bola de brilho do *weapon swing* "engolia" visualmente os swings seguintes e os efeitos de hit e kill; os jogadores podem não ter percebido que acertaram ou mataram. Os autores chamam isso de prejuízo a *outcome binding* / *sense of agency*. — mesma fonte
  - Curiosidade foi o preditor mais forte e o único significativo de playtime voluntário: +1 ponto de curiosidade (escala de 7) ≈ +0,86 a 0,88 min de jogo, ~10,8% da média de 7,9 min. Enjoyment **não** previu playtime. — mesma fonte
  - Variedade aleatória de feedback **não** aumentou curiosidade; os autores dizem que "random variety in feedback is unlikely to enhance player experience" e não a recomendam. Hipótese deles: incerteza estocástica irreduzível deixa de ser interessante depois que o jogador aprende o espaço de possibilidades. — mesma fonte
  - Recomendações dos autores: (1) incluir feedback granular de sucesso; (2) o feedback amplificado de ação pura deve ser "structured and proportioned" para não diminuir o valor relativo do sucesso em tarefas difíceis; (3) tipo e volume do feedback podem comunicar a dificuldade do estado alcançado; (4) medir playtime voluntário, não só enjoyment autorrelatado. — mesma fonte
  - Limitações declaradas: um único gênero (action RPG), sessões curtas, sem pretensão de validade para polish de nível industrial; desenho *between-subjects* pode ser menos sensível que *within-subjects*. Sugerem repetir com designers experientes garantindo vínculos ação→feedback inequívocos. — mesma fonte
- **[secundário: revisão dentro de Kao et al. 2024]** Estado da evidência anterior (descrito pelos autores como resultados mistos, baixa potência, busca exploratória de efeitos; 4 de 6 papers com amostras de 26 a 46):
  - Juul & Begy (n=46, match-3, between-subjects): versões juicy e não-juicy **sem diferença significativa** em facilidade de uso, qualidade percebida, desempenho objetivo ou "feeling clever". — [Kao et al. 2024](https://doi.org/10.1145/3613904.3642656) (paper original não aberto)
  - Hicks et al. (dois within-subjects, n=40 e n=32, três jogos): juice visual aumentou **apelo estético** em todos; nenhum efeito em usabilidade ou desempenho; efeito em curiosidade, competência e presença em **apenas um** jogo. — idem; ver também [Hicks et al., CHI PLAY 2019](https://bibtex.github.io/CHI-PLAY-2019-HicksGDA.html)
  - Jogo VR (n=36): condição juicy > baseline em competência, autonomia, relacionamento, presença, interesse/enjoyment e ranking de preferência. — idem
  - Haptic juice (n=26 e 38): aumentou preferência, enjoyment, apelo, imersão e significado, mas **não** maestria. — idem; ver [Juicy Haptic Design, U. Waterloo](https://uwaterloo.ca/haptic-experience-lab/projects/juicy-haptic-design-vibrotactile-embellishments-can-improve)
  - Squeezer (n=113): jogadores preferiram juice feito por especialista ao baseline, e preferiram só 2 de 6 versões geradas automaticamente. — idem
  - **Kao 2020** ("The effects of juiciness in an action RPG", *Entertainment Computing*, **n=3.018**, between-subjects): juiciness afetou competência, autonomia, presença, enjoyment, playtime e desempenho; médio e alto superaram os extremos. — [Kao et al. 2024](https://doi.org/10.1145/3613904.3642656); abstract em [x-mol](https://www.x-mol.com/paper/1307980428882448384)
  - **Discrepância a registrar:** Kao 2024 descreve os perdedores como "low and extreme", enquanto resumos do paper de 2020 descrevem as condições como None/Medium/High/Extreme, com "none and extreme" piores ([resumo UW](https://faculty.washington.edu/zkwen/articles/lin22features.pdf)). Não abri o paper de 2020 para conferir.
- **[estudo, não aberto]** Hicks et al. definem *visual embellishments* como elementos que reforçam informação **já transmitida por outro canal**. — [CHI PLAY 2019](https://bibtex.github.io/CHI-PLAY-2019-HicksGDA.html). O framework anterior, "Good Game Feel" (DiGRA 2018, 13 heurísticas), é citado em Kao 2024 (guideline C4.A sobre proporcionalidade). — [Kao et al. 2024](https://doi.org/10.1145/3613904.3642656)

### Inferences
- [I] **Regra-mãe para todos os contextos:** o feedback mais forte vai para o **resultado** (acerto, kill, coleta, compra confirmada), não para o **input**. O input recebe uma resposta imediata, mas pequena e legível. Isso é o que melhor se apoia em estudo, e serve de base para as skills especializadas.
- [I] **Oclusão é o modo de falha nº 1:** qualquer camada de VFX que cubra a camada seguinte da mesma cadeia (swing que cobre hit, hit que cobre kill) destrói a informação que o juice deveria amplificar.
- [I] Variação **aleatória** pura é suspeita; variação **aprendível**, que codifica magnitude, raridade ou dificuldade, é mais defensável. Os autores apontam "learnably generated feedback variation" como pergunta aberta.
- [I] Para avaliar juice, use playtime voluntário e curiosidade, além de "gostou?". Preferência lado a lado (within-subjects) infla diferenças que o jogador real, que só vê uma versão, talvez não sinta.

### Gaps
- Nenhum estudo controlado encontrado que compare juice **por contexto** (ex.: movimento vs combate vs UI). Quase todos usam action RPG ou match-3.
- Não abri Juul & Begy, Hicks 2019 nem Kao 2020 na íntegra. Os números acima vêm da revisão de Kao 2024.
- Foi citado, mas não aberto: um estudo de 2025 da *Frontiers in Communication* sobre juiciness ([link](https://www.frontiersin.org/articles/10.3389/fcomm.2025.1622613/full)) e "That sounds juicy" (juice de áudio, TU/e) ([link](https://research.tue.nl/en/publications/that-sounds-juicy-exploring-juicy-audio-effects-in-video-games/)).

---

## 1. Contexto (a): Impacto de combate (melee/ranged/magia; leve/pesado; player hit / enemy hit / kill / boss)

### Takeaway
A única evidência controlada específica de combate (Kao 2024) diz: amplifique o **acerto** e o **kill**, mantenha o **swing** contido e nunca deixe uma camada esconder a próxima. Faltam números publicados por estúdios para diferenciar melee, ranged e magia. A maior parte da diferenciação abaixo é inferência, a testar.

### Cited Findings
- **[estudo]** Feedback de swing amplificado sem dependência de sucesso ocultou hit e kill e reduziu competência e efetância. Feedback dependente de sucesso as aumentou. — [Kao et al. 2024](https://doi.org/10.1145/3613904.3642656)
- **[estudo]** Os autores sugerem que o **volume** do feedback pode comunicar a dificuldade do que foi conquistado (ex.: kill difícil ganha mais). — idem
- **[primário/secundário]** No primeiro Diablo, anéis raros caíam com um som especial que significava "something cool just dropped". O som funcionava como camada de reconhecimento antes do visual. — [Mein-MMO, entrevista com os criadores de Diablo](https://mein-mmo.de/en/fathers-of-diablo-explain-how-they-invented-loot-in-video-games-that-makes-us-addicted,670631) (secundário, tradução)

### Inferences
- **Sensação pretendida** [I]: *power* (quem bate), *weight* (o que é atingido), *fairness* (quando o player apanha), *closure* (kill), *escalation/épico* (boss).
- **Matriz de diferenciação** [I] (o que muda entre variantes, sem números):
  - **Melee:** o peso vem do contato, com freeze no instante do impacto, reação do alvo e som de impacto no frame de contato. Rastro de arma pequeno, para não ocluir.
  - **Ranged:** dividir o feedback em três momentos: disparo (recoil, muzzle, som de saída curto), voo (tracer legível) e impacto no alvo (hit marker, som de confirmação distinto, decal). O jogador precisa de confirmação de acerto **à distância**, onde a reação do alvo é pequena na tela. Por isso o hit marker e o som de confirmação ganham peso.
  - **Magia:** a ação se divide em *cast* (antecipação: carga, brilho crescente, som que sobe) e resolução (impacto/área). Aqui a antecipação é mais longa e é ela que vende o *power*. O impacto deve ter paleta e forma distintas da carga, para não se fundirem.
  - **Leve vs pesado:** o pesado ganha mais antecipação (windup legível, que também serve de telegraph para fairness) e um impacto mais longo e mais grave (som com mais graves, reação maior do alvo, partículas maiores). O leve ganha cadência e variações curtas. O contraste entre os dois importa mais que o valor absoluto de cada um.
  - **Enemy hit vs kill:** o kill precisa de uma camada **exclusiva**, que o hit nunca usa (som próprio, efeito de dissolução ou explosão, drop). Se o kill só soma mais do mesmo, o fechamento se perde. É exatamente o problema de oclusão do estudo.
  - **Player hit (dano recebido):** o feedback serve à **informação** (direção, quantidade, ameaça), não à recompensa. Indicador direcional, flash de borda contido, som de dor e haptic curto. Evitar shake forte, que tira o controle justamente no momento de reagir. [I]
  - **Boss:** escala de *telegraph* (o jogador precisa ler padrões), marcos de fase (mudança de música/cor, uma pausa dramática) e um kill final como clímax único (câmera, slow motion, silêncio seguido de som). Reservar o "orçamento" de juice para esses marcos (ver §8, restraint).
- **Ordem de camadas (impacto típico)** [I]: (1) input aceito no mesmo frame (anim start + som de ação curto); (2) contato: freeze/hit stop + som de impacto + flash no alvo; (3) reação do alvo (knockback/stagger); (4) partículas e decal; (5) número de dano/UI; (6) se for kill, camada exclusiva de kill e depois o drop. O som de impacto e o flash devem coincidir com o frame de contato. Atraso entre input e resposta destrói a sensação de agência (Kao 2024 cita evidência de HCI de que feedback atrasado, incongruente ou não confiável prejudica a agência).
- **O que quebra** [I]: oclusão (VFX do swing cobre o hit); kill indistinguível de hit; dano recebido com mais juice que dano causado (lê-se como punição); som de hit idêntico por horas (fadiga); números de dano cobrindo o alvo em combate contra muitos inimigos; flashes rápidos (fotossensibilidade, ver §4).
- **Como testar** [I]: (1) **teste de frame congelado**: pause a qualquer momento e pergunte "quem acertou quem? alguém morreu?"; (2) **teste sem som** e **teste só com som** (de olhos fechados, dá para saber se acertou ou matou?); (3) A/B entre-sujeitos medindo playtime voluntário e um questionário de competência (como Kao); (4) gravar 10 min de combate contra muitos inimigos e contar quantos kills ficaram visualmente ocluídos.

### Gaps
- Não encontrei números publicados por estúdios (duração de freeze, ganho de shake) **por tipo de arma**. O `04` trata do hit stop em geral. Talks como as de Sakurai e da série God of War não foram abertas nesta pesquisa.
- Não encontrei estudo comparando feedback de player hit vs enemy hit.

---

## 2. Contexto (b): Feedback de movimento (jump, land, dash, wall contact, speed lines, footsteps)

### Takeaway
Feedback de movimento serve primeiro à **leitura de estado** (posso dar dash? estou no chão? estou rápido?) e depois à sensação. O exemplo mais citado (Celeste) codifica o estado na própria personagem e usa um freeze micro no dash. A acessibilidade exige que speed lines, shake e blur sejam ajustáveis.

### Cited Findings
- **[secundário]** Em Celeste, o estado de dashes disponíveis é indicado pela **cor do cabelo** de Madeline. Um review elogia a leitura "at a glance". — [Wikipedia, Celeste](https://en.wikipedia.org/wiki/Celeste_(video_game)); review em [Backloggd](https://www.backloggd.com/u/leo0/review/385585) (opinião)
- **[secundário]** Uma análise de game feel descreve uma pausa de **4 frames** e um shake microscópico a cada dash de Celeste. Fonte: transcrição de vídeo (GMTK), não confirmada pela dev. — [dataset de transcrições GMTK](https://huggingface.co/datasets/taesiri/GMTK-Transcripts/viewer/default/train?p=335)
- **[primário, não aberto em detalhe]** Maddy Thorson publicou o thread/artigo "Celeste & Forgiveness" sobre técnicas de tolerância de input (jump buffering, coyote time, dash corner correction) e disse não ter inventado essas técnicas. — [maddymakesgames.com](https://maddymakesgames.com/articles/celeste_and_forgiveness/); cobertura em [GameSpot](https://www.gamespot.com/articles/celeste-dev-explains-how-they-made-their-game-feel/1100-6474775/)
- **[opinião]** Um dev indie que tentou codificar o timer de dash na cor do player (inspirado em Celeste) achou o efeito "pretty unnoticeable". É anedota, mas mostra que copiar a técnica sem contraste suficiente falha. — [itch.io](https://itch.io/post/2197084)
- **[primário, guideline]** Xbox Accessibility Guideline 117: evitar ou permitir desligar camera shake, bobbing e blur. Cita Halo Infinite, com sliders de 0 a 100% separados para radial blur, screen shake, efeitos de tela cheia e **speed lines**. Cita também head bob e movimento repetitivo lateral/vertical como gatilhos de enjoo. — [XAG 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117)

### Inferences
- **Sensação pretendida** [I]: *responsiveness/controle*, *leveza* ou *peso* (dependendo do personagem), *velocidade*, *precisão*. No movimento, *fairness* é sentida pela tolerância (forgiveness) mais do que pelo juice.
- **Técnicas por evento** [I]:
  - **Jump:** pequena antecipação visual (squash) só se não atrasar o input; som curto de saída; poeira no pé. O pico do pulo raramente precisa de feedback.
  - **Land:** a intensidade escala com a velocidade de queda (poeira, squash, som, haptic), o que codifica a altura e dá *weight*. Pousos de rotina devem ser quase silenciosos, para que pousos grandes signifiquem algo.
  - **Dash:** é o evento com mais "orçamento" (freeze micro, afterimage/trail, som whoosh). O **estado de recarga** fica na personagem (cor ou silhueta), não só no HUD.
  - **Wall contact/slide:** partículas de atrito contínuas e um som em loop indicam "estou grudado". Isso é informação de estado, mais do que celebração.
  - **Speed lines / FOV / blur:** comunicam velocidade acima do normal. Devem disparar só acima de um limiar e ser escaláveis ou desligáveis (XAG 117).
  - **Footsteps:** dizem o material do chão e a cadência. Em stealth/horror viram informação tática (ver §6). Variação (pool de samples, pitch) é essencial porque o evento se repete milhares de vezes.
- **Ordem/timing** [I]: o feedback de input do movimento deve ser imediato e nunca bloquear controle. Antecipações (squash pré-pulo) devem ser puramente visuais, sem atrasar a física.
- **O que quebra** [I]: feedback que atrasa o input; shake em pouso de rotina (fadiga e enjoo); speed lines permanentes (perdem significado); som de passo repetitivo; cor de estado com baixo contraste ou só por matiz (daltonismo).
- **Como testar** [I]: (1) teste de leitura: mostrar clipes de 2 s e perguntar "o dash estava disponível?"; (2) sessão longa (30 a 60 min) perguntando o que ficou irritante; (3) testar com shake e blur no zero (o movimento ainda se lê?); (4) filtro de daltonismo e escala de cinza para indicadores de estado; (5) questionário de enjoo (ex.: SSQ) quando houver câmera dinâmica. [I: SSQ não foi pesquisado aqui]

### Gaps
- Não encontrei números de primeira mão (Thorson) para o freeze do dash. Os 4 frames são secundários.
- Não encontrei estudos controlados sobre feedback de movimento em particular.

---

## 3. Contexto (c): Recompensas e progressão (moeda, itens, level up, unlocks, raridade, number pop-ups, loops de incremental/simulator/tycoon, ética)

### Takeaway
A apresentação da recompensa **muda a percepção** do resultado. Em slots, som faz jogadores superestimarem vitórias, inclusive "perdas disfarçadas de ganhos". Esse é o mesmo poder que torna o reward juice eficaz, e o que o torna eticamente sensível, sobretudo com crianças e dinheiro real. A raridade deve ter camadas aprendíveis e redundantes, e o feedback nunca deve celebrar uma perda líquida.

### Cited Findings
- **[estudo, via release universitário; paper não aberto]** Dixon et al. (2014, *Journal of Gambling Studies*), "The Impact of Sound in Modern Multiline Video Slot Machine Play": **n=96**, duas sessões (com e sem som). Com som: maior condutância da pele, sessão avaliada como mais excitante, e **superestimação de vitórias de 24% vs 15%** sem som. Os autores sugerem que o som é parte do "disfarce" das *losses disguised as wins* (LDW). — [U. Waterloo, "Music to a gambler's ears"](https://uwaterloo.ca/news/news/music-gamblers-ears)
- **[estudo, não aberto]** Um estudo posterior de Dixon et al. (n=157) testou sons **negativos** para "desmascarar" LDWs. — [PMC8144080](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8144080/) (só vi o título e o resumo da busca)
- **[estudo, não aberto]** Estudo com Candy Crush (*Journal of Gambling Studies*, 2017): **n=60** jogadores assíduos jogando 30 min, com frequência cardíaca, condutância, arousal subjetivo, frustração e *urge to play* medidos. *Near-misses* foram mais excitantes que derrotas (FC e arousal subjetivo). — [Springer 10.1007/s10899-016-9633-7](https://link.springer.com/article/10.1007/s10899-016-9633-7). Autoria (Larche, Musielak & Dixon) vem do meu conhecimento prévio, não confirmada na página (bloqueio de login). Não vi os resultados para vitórias.
- **[secundário]** Hearthstone: o brilho dourado sob a carta antes da revelação era descrito como momento de esperança que muitas vezes terminava em decepção com legendary **duplicada**. A Blizzard mudou os packs para nunca dar legendary não-dourada duplicada. — [PC Gamer](https://pcgamer.com/hearthstone-changing-card-packs-so-youll-never-get-duplicate-legendaries). Também adicionou legendary garantida nos 10 primeiros packs de uma expansão. — [Digital Trends](https://digitaltrends.com/?p=1203148)
- **[primário, via entrevista]** A abertura de packs de Hearthstone é storyboardada por concept artist para "acertar os beats" pretendidos, com animação própria por pack. — [TouchArcade, Ben Thompson (2017)](https://toucharcade.com/2017/04/04/designing-hearthstone-card-packs-animations-iterations-ungoro-and-more-with-art-director-ben-thompson) (não aberto na íntegra)
- **[primário]** Diablo III: Kevin Martens disse que "the bulk of our work" vai para o tuning do sistema de drop, e que mudanças de 0,01% podem alterar drasticamente o equilíbrio desafio/recompensa. — [Game Developer, BlizzCon 2011](https://www.gamedeveloper.com/design/blizzcon-2011-dizzying-loot-tuning-behind-i-diablo-iii-i-s-long-dev-cycle)
- **[primário/secundário]** Peggle "Extreme Fever": a celebração do último peg foi construída em camadas (chamas, depois arco-íris, depois "Ode to Joy", em slow motion). A música começou como **placeholder** e ficou porque os jogadores adoraram. O nome veio de efeitos de jackpot de pachinko. — [PC Gamer, The Making of Peggle](https://pcgamer.com/the-making-of-peggle); [Gamezebo](https://www.gamezebo.com/news/peggle-how-a-spark-started-a-fever/)
- **[primário]** Anthony Pecorella (Kongregate), sobre o apelo de idle games: "You don't have to be constantly playing; there's constant positive growth and feedback." Deu três talks de GDC sobre matemática e design de idle (2015, 2016, GDC Europe 2016). — [Game Developer](https://gamedeveloper.com/design/the-rise-of-games-you-mostly-don-t-play); [GDC Vault, Quest for Progress](https://gdcvault.com/play/1023876/Quest-for-Progress-The-Math) (talks não assistidas)
- **[estudo]** Kao 2024 incluiu potion pickup e XP/level up entre os eventos com juice. O efeito de *success dependence* vale para eles também, mas o estudo não separa efeitos por evento. — [Kao et al. 2024](https://doi.org/10.1145/3613904.3642656)
- **Ética e regulação (detalhes em §9):** ICO Children's Code (nudge techniques), ACM/CPC (moedas virtuais e pressão indevida), FTC vs Epic (dark patterns de compra).

### Inferences
- **Sensação pretendida** [I]: *satisfaction* (coleta), *progress/competence* (level up), *surprise/delight* (drop raro), *anticipation* (antes da revelação), *ownership* (unlock).
- **Técnicas** [I]:
  - **Coleta de moeda/itens comuns:** feedback curto, com variação de pitch em sequência (cadeia de coletas sobe de tom, dando escalation sem volume extra). O item "voa" até o contador do HUD e o contador reage, ligando causa e efeito. Itens comuns têm teto baixo de intensidade, para que os raros tenham espaço.
  - **Raridade em tiers:** codificação **redundante** (cor + forma/ícone + som + intensidade de luz + duração), nunca só cor. Cada tier acima ganha uma camada que os de baixo nunca usam. O som de "algo bom caiu" (o caso do Diablo original) permite reconhecer à distância, antes de ver.
  - **Antecipação antes da revelação (packs, chests, gacha):** a antecipação é o momento de maior arousal. Por isso uma pré-revelação que promete raridade (glow) e entrega algo inútil, como uma duplicata, produz decepção (o caso Hearthstone). Se houver sinal antecipatório, ele deve ser **honesto**: indicar o tier real, e não fingir.
  - **Number pop-ups:** úteis para comunicar magnitude. Escalar tamanho e cor por magnitude relativa, agregar números em sequência rápida e limitar quantos ficam na tela.
  - **Level up / unlock:** é marco, não evento de rotina. Merece camada exclusiva (som próprio, pausa curta de celebração, apresentação do que foi desbloqueado). Deve poder ser dispensado ou acelerado, para não interromper o flow repetidamente.
  - **Incremental/simulator/tycoon:** o loop é "ação → número sobe → compra upgrade → número sobe mais rápido". O feedback deve comunicar **taxa** (o quanto cresce por segundo), não só o total. Os marcos de ordem de grandeza ganham celebração própria. O juice de coleta tem que escalar para não virar ruído quando os números ficam enormes (agregar, resumir).
- **Ordem/timing** [I]: (1) confirmação imediata da coleta; (2) movimento até o destino (HUD/inventário); (3) atualização do contador, com reação; (4) se cruzar um marco, camada de marco. Para recompensas raras: sinal sonoro de raridade, depois visual (beam/glow), e por fim o detalhe (nome e stats).
- **Ética, específico de reward feedback** [I, apoiado em §9]:
  - **Nunca celebrar uma perda líquida.** O equivalente de LDW em jogos é o pack ou loot box que entrega uma duplicata sem valor com fanfarra, ou "ganhar" menos moeda do que se gastou com efeitos de vitória. O estudo de Dixon mostra que o som distorce a memória de quanto se ganhou.
  - **Não fazer near-miss artificial** (mostrar o item raro "quase" saindo) em sistemas com dinheiro real ou para menores. O estudo de Candy Crush liga near-miss a arousal e a *urge to play*.
  - **Para crianças:** sem pressão de tempo em ofertas, sem loja aparecendo após derrota, preço em moeda real, prompts de pausa e salvamento a qualquer momento (ICO, ACM).
- **O que quebra** [I]: inflação de juice (tudo brilha, nada é raro); raridade só por cor (daltonismo); celebração que bloqueia o jogo a cada coleta; números que cobrem a cena; fadiga em incremental (o mesmo som 10.000 vezes); desconfiança quando a antecipação "mente".
- **Como testar** [I]: (1) **teste de memória** inspirado em Dixon: depois da sessão, pedir ao jogador que estime quantos itens raros ou quanto ganhou e comparar com a telemetria. Uma grande superestimação indica feedback que distorce a percepção (ótimo para diversão, alerta ético se houver dinheiro envolvido); (2) teste de identificação de tier em escala de cinza e sem som; (3) teste de fadiga com sessões longas; (4) telemetria de skip (quantos pulam a animação de level up ou de abertura?); (5) revisão ética com checklist ICO/ACM antes de lançar para menores.

### Gaps
- Não encontrei estudo controlado de **apresentação de loot** em jogos (não-gambling) com medida de comportamento. A evidência vem de slots e de Candy Crush.
- Não abri os papers de Dixon nem o de Candy Crush. Os números vêm do release universitário e dos abstracts.
- Não encontrei números publicados para duração de celebração de level up ou de abertura de pack.
- O beam de legendary de Diablo III não tem fonte de design primária encontrada.

---

## 4. Contexto (d): UI e menus (botões, compras, erros, notificações)

### Takeaway
Em UI, o juice é sobretudo **confirmação e clareza de estado**. A evidência mais dura vem do lado negativo: a FTC multou a Epic em US$245 mi por uma configuração de botões confusa que levava a compras com um único toque. Ações irreversíveis e pagas precisam de **atrito**, não de fluidez.

### Cited Findings
- **[primário, regulador]** FTC vs Epic Games (ordem final em março de 2023): **US$245 milhões** em reembolsos. A FTC citou uma "counterintuitive, inconsistent, and confusing button configuration" que gerava cobranças com um único botão, incluindo ao sair do sleep mode ou durante telas de loading. A ordem proíbe cobrar via dark patterns ou sem consentimento afirmativo. Separadamente, US$275 mi por violação da COPPA (total de US$520 mi). Primeira rodada de reembolsos: US$72 mi (dez. 2024). — [GamesRadar](https://www.gamesradar.com/fortnite-developer-ordered-to-pay-dollar245-million-to-players-tricked-into-making-unwanted-purchases); [PBS](https://www.pbs.org/newshour/nation/fortnite-maker-epic-games-to-settle-ftc-case-pay-520-million-in-penalties-and-refunds); [TechCrunch 2024](https://techcrunch.com/2024/12/09/ftc-distributes-72m-to-fortnite-customers-tricked-into-making-unwanted-purchases); [análise Orrick](https://www.orrick.com/en/Insights/2023/02/6-Top-Takeaways-from-FTCs-Landmark-Epic-Games-Settlements)
- **[primário, regulador]** Princípios ACM/CPC sobre moedas virtuais: o preço deve aparecer em moeda real de forma visível. Bundles que nunca batem com os preços deixam saldo residual que incentiva novas compras. — [ACM](https://www.acm.nl/en/publications/acm-and-other-european-consumer-authorities-step-action-protect-gamers-against-deception)
- **[primário, guideline]** XAG 118 (fotossensibilidade): todo jogo deve ser testado para gatilhos de convulsão fotossensível, mesmo sem flashing intencional. — [XAG 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118)
- **[primário, guideline]** Game Accessibility Guidelines (nível básico): evitar imagens piscantes e padrões repetitivos, e permitir desligar movimento de fundo. — [gameaccessibilityguidelines.com](https://gameaccessibilityguidelines.com/?p=21) (não aberto; via snippet)
- **[secundário, não aberto nesta sessão]** Limites de tempo de resposta de Nielsen: ~0,1 s parece instantâneo, ~1 s mantém o fluxo de pensamento, ~10 s é o limite da atenção. — [NN/g](https://www.nngroup.com/articles/response-times-3-important-limits/). Conhecimento prévio, não reaberto agora.

### Inferences
- **Sensação pretendida** [I]: *clarity/controle* (botões), *trust/segurança* (compras), *non-blame* (erros), *awareness sem interrupção* (notificações), *calm* (menus).
- **Técnicas** [I]:
  - **Botões:** estados distintos para hover/focus, press e release. O press responde no mesmo frame (escala ou cor) e o som de clique é curto. Botões desabilitados explicam o motivo (tooltip), em vez de só ficarem cinza.
  - **Compras:** separar **intenção** (selecionar) de **confirmação** (segundo passo, ou hold-to-confirm). Mostrar o preço real. A celebração vem **depois** da confirmação, nunca como isca antes dela. Não reaproveitar posição ou botão de "continuar" para "comprar" (o padrão condenado no caso Epic é exatamente input único e ambíguo).
  - **Erros:** feedback localizado (o campo ou botão errado treme ou fica vermelho, e há texto dizendo o que fazer). Som de erro distinto e suave. Evitar som punitivo alto em erro de UI.
  - **Notificações:** prioridade em camadas (toast discreto < badge < modal). Modal só para o que bloqueia. Agrupar notificações em sequência. Em contextos de criança, nada de notificação de oferta com timer (ICO).
- **Ordem/timing** [I]: o feedback visual de press deve parecer instantâneo (limite de 0,1 s de Nielsen). Ao passar de ~1 s, mostrar progresso. Transições de menu não podem atrasar o input repetido de quem já sabe navegar (permitir pular ou acelerar).
- **O que quebra** [I]: animações de menu que impedem navegação rápida; celebração de compra antes da confirmação; fluxos de compra em botões compartilhados; flashing em notificações; som de UI alto e repetitivo.
- **Como testar** [I]: (1) teste de compra acidental: jogadores apertando rápido em sequência (especialmente vindo de loading ou sleep) conseguem comprar sem querer?; (2) medir o tempo para completar tarefas de menu frequentes com e sem animações; (3) teste de fotossensibilidade com ferramenta de análise de flashing [I: ferramentas específicas não pesquisadas aqui]; (4) teste de erro: o jogador entende o que fazer sem ler um manual?

### Gaps
- Não encontrei estudos de juice de UI em jogos (só guidelines e casos regulatórios).
- Não encontrei números publicados de duração de animação de menu em jogos.

---

## 5. Contexto (e): Destruição e ambiente (breakables, debris de física)

### Takeaway
Evidência pública específica sobre feedback de destruição foi **escassa** nesta pesquisa. As recomendações abaixo são majoritariamente inferência, a testar. O ponto central: a destruição deve sinalizar **o que é destrutível** e **qual foi a consequência**, sem que o debris vire ruído que esconde inimigos.

### Cited Findings
- **[estudo, analogia]** Oclusão por VFX prejudica a percepção de causa e efeito (o mecanismo é o mesmo do combate). — [Kao et al. 2024](https://doi.org/10.1145/3613904.3642656)
- **[primário, guideline]** Movimento de fundo e efeitos de tela cheia devem ser desligáveis ou ajustáveis (relevante para debris e poeira de destruição). — [XAG 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117)
- **[primário, não aberto]** GDC Vault lista a talk "Crafting Destruction: The Evolution of…" (o título completo e o jogo não foram confirmados). — [GDC Vault 1018819](https://gdcvault.com/play/1018819/Crafting-Destruction-The-Evolution-of)

### Inferences
- **Sensação pretendida** [I]: *power* (o mundo cede a mim), *satisfaction* (quebrar), *consequence* (a mudança é persistente), *weight* (materiais diferentes respondem diferente).
- **Técnicas** [I]: affordance antes do golpe (rachaduras, material visivelmente frágil); feedback **progressivo** de dano (estágios de rachadura) antes da quebra, o que dá antecipação; o som diferencia o material (madeira, vidro, pedra, metal); o debris tem vida útil curta ou "assenta" e para de se mover (reduz ruído e custo); objetos quebráveis que dão recompensa usam o mesmo código de raridade do §3.
- **Ordem** [I]: impacto → reação parcial (estágio) → quebra (som próprio + burst) → debris → assentamento ou desaparecimento → eventual drop.
- **O que quebra** [I]: debris que oculta inimigos ou projéteis; física "flutuante" (o peso some); todo objeto quebrável com o mesmo som; poeira e flash de tela cheia sem opção de desligar; destruição sem consequência que se aprenda, que vira só barulho.
- **Como testar** [I]: frame congelado durante destruição pesada ("onde está o inimigo?"); teste de affordance (o jogador identifica o que é destrutível sem tentar?); medir o tempo de leitura da cena após uma explosão.

### Gaps
- Não encontrei postmortems ou talks abertos com números sobre destruição (ex.: talks de destruição de shooters, Red Faction, Teardown). **Gap relevante.**
- Não encontrei estudos sobre percepção de destruição/debris.

---

## 6. Contexto (f): Horror e tensão (quando remover juice, feedback sutil)

### Takeaway
Em horror, o juice clássico (feedback abundante, exagerado e celebratório) trabalha **contra** a tensão. Os exemplos publicados trocam o feedback por **som espacial, diegese e incerteza**: a UI diegética de Dead Space e os "fear emitters" no áudio. A informação ao jogador continua existindo, mas chega por canais que mantêm a imersão e a dúvida.

### Cited Findings
- **[primário via GDC, não aberto]** Dead Space: o lead UI designer Dino Ignacio (GDC 2013) descreveu como a interface chegou a ser **diegética** (vida na coluna do RIG, menus holográficos no mundo). — [Game Developer, vídeo da talk](https://gamedeveloper.com/design/video-designing-i-dead-space-i-s-immersive-user-interface)
- **[secundário/opinião]** Críticos dizem que a UI diegética de Dead Space é "believable, accessible, and sometimes even scary", e que foi desenhada para manter o foco no centro da tela. — [TheGamer](https://www.thegamer.com/dead-space-horror-ui/)
- **[primário via entrevista]** Dead Space (2008) usou **"fear emitters"**, marcadores invisíveis no ambiente que "transmitem" a quantidade de medo que o jogador ouve, variando com a proximidade. O áudio ambiente prepara o medo, mas quando o inimigo aparece, a música de fundo "means little". — [Game Informer, 2009](https://gameinformer.com/b/features/archive/2009/12/11/feature-noises-in-the-dark-exploring-the-sounds-of-dead-space.aspx). O snippet da busca atribui a fala a "Viktor Veca"; o diretor de áudio conhecido de Dead Space é Don Veca. Conferir.
- **[primário]** Dead Space 2: J White (sound design lead) sobre vocalizações humanas **sub-audíveis** na mixagem: o ouvido humano está tão sintonizado a vozes que responde a elas mesmo quando estão abaixo do limiar consciente. — [Game Developer, "Creating audio that matters"](https://gamedeveloper.com/audio/creating-audio-that-matters)
- **[secundário, não aberto]** Alien: Isolation: o áudio é descrito como "seeing with your ears". — [PC Gamer](https://www.pcgamer.com/uk/the-audio-of-alien-isolation)

### Inferences
- **Sensação pretendida** [I]: *tension* (antecipação sem resolução), *vulnerability* (o oposto de *power*), *dread*, e em seguida *release* (alívio após o perigo).
- **Quando remover juice** [I]: em exploração e durante buildup, tirar celebração, números, partículas de recompensa exuberantes e música de vitória; o mundo "não responde" de forma amigável. Manter o feedback **funcional** (o que é necessário para a fairness: ser atingido, ter pouca munição) em formato diegético e sutil.
- **Técnicas sutis** [I]: o som conduz a informação (direção, distância, proximidade de ameaça); a ausência de som é usada como sinal; o feedback do player é corporal (respiração, batimento, animação de mancar) em vez de HUD; o combate tem feedback de impacto **pesado mas não empoderador** (o inimigo demora a cair, gerando incerteza); a recompensa é discreta (encontrar munição traz alívio, não fanfarra).
- **Ritmo** [I]: contraste. Silêncio e sutileza prolongados tornam a explosão de feedback (jump scare, encontro) mais forte. Depois do encontro, um momento calmo com feedback de segurança (zona segura, música calma).
- **O que quebra** [I]: juice de combate "arcade" que faz o jogador se sentir poderoso demais; HUD cheio de números; som de pickup alegre; jump scares repetidos (habituação); **sutileza que vira ilegibilidade** (o jogador morre sem entender por quê, o que vira frustração e não medo, ver §7). Também quebra quando a informação depende só do áudio sem alternativa visual (jogadores surdos ou com perda auditiva). [I]
- **Como testar** [I]: medidas fisiológicas (FC, condutância), como nos estudos de gambling, comparando versões com e sem juice; questionário de tensão momento a momento (ex.: slider contínuo durante o replay); entrevista pós-morte ("você sabia de onde vinha a ameaça?"); teste com áudio desligado mais legendas/indicadores visuais.

### Gaps
- Não encontrei estudo controlado comparando juice alto vs baixo em horror.
- Não abri a talk de Dino Ignacio nem a matéria de Alien: Isolation.
- Não pesquisei Frictional Games (Amnesia) nem Resident Evil. Ficam como fontes a buscar.

---

## 7. Contexto (g): Falha e morte (feedback que reduz ou aumenta frustração)

### Takeaway
A fonte primária mais clara (Super Meat Boy) trata a punição como **tempo até voltar a jogar**. O respawn quase instantâneo reduz a frustração mesmo com morte frequente. Feedback de morte precisa **explicar a causa** (fairness) e devolver o controle rápido. Celebrar a morte, ou mostrar a loja logo após a derrota, aumenta a frustração ou é considerado pressão indevida.

### Cited Findings
- **[primário]** Edmund McMillen: "Frustration is created by having a penalty…what's the penalty in Meat Boy if there's no lives system? Well, the penalty is how much time it takes to start playing again." O respawn é quase instantâneo, e a ação nunca para mesmo na morte. — [Game Developer, "Why So Hard?"](https://www.gamedeveloper.com/game-platforms/-i-super-meat-boy-i-s-mcmillen-explains-why-so-hard-)
- **[secundário]** Super Meat Boy eliminou os tempos de respawn que outros jogos impõem com animações. O objetivo declarado era ser "hard, but not unfair". O replay final que mostra todas as tentativas ao mesmo tempo é descrito como algo que transforma a morte numa espécie de recompensa. — [Destructoid](https://www.destructoid.com/?p=61337); [Wikipedia](https://wikipedia.com/wiki/Meat_Boy)
- **[primário]** Celeste & Forgiveness: técnicas de tolerância (coyote time, jump buffer, corner correction) fazem o jogo aceitar a intenção do jogador, reduzindo mortes percebidas como injustas. — [maddymakesgames.com](https://maddymakesgames.com/articles/celeste_and_forgiveness/) (lido via resumo)
- **[primário, regulador]** ACM: mostrar a loja in-game **a cada derrota**, vendendo itens que aumentam a chance de vencer, é pressão indevida, o que é proibido. — [ACM](https://www.acm.nl/en/publications/acm-and-other-european-consumer-authorities-step-action-protect-gamers-against-deception)
- **[estudo, não aberto]** Kao et al. 2024 citam um estudo em que feedback positivo e competência correlacionaram **negativamente** com a probabilidade de jogar de novo. Os autores chamam isso de "puzzling". — [Kao et al. 2024](https://doi.org/10.1145/3613904.3642656). Há também "The negative effects of praise and flattery in games" (FDG 2015), não aberto ([PDF](https://www.um.edu.mt/library/oar/bitstream/123456789/23661/1/2015%20FDG%20-%20The%20Negative%20Effects%20of%20Praise%20and%20Flattery%20in%20Games.pdf)).
- **[estudo, não aberto]** No Candy Crush (n=60), near-misses aumentaram arousal em relação a derrotas comuns. O estudo também mediu frustração e *urge to play*. — [Springer](https://link.springer.com/article/10.1007/s10899-016-9633-7)

### Inferences
- **Sensação pretendida** [I]: *fairness* ("foi culpa minha e entendi o porquê"), *determination* ("mais uma"), às vezes *weight/consequência* (quando a morte deve pesar, como em roguelikes e jogos com perda de progresso).
- **Técnicas** [I]: (1) um **beat de causa** curto e claro (o que me matou fica destacado: flash no hazard, freeze no momento do golpe); (2) retorno rápido ao controle, proporcional à frequência esperada de morte (morte frequente pede respawn quase imediato; morte rara pode ter uma tela mais longa); (3) feedback de progresso parcial (barra de distância alcançada, "melhor tentativa"), transformando a falha em informação; (4) tom não humilhante (sem som de "fail" jocoso repetido 100 vezes); (5) a opção de pular a animação de morte depois da primeira vez.
- **Quando a morte deve pesar** [I]: em jogos com consequência alta (perda de itens, permadeath), uma sequência mais longa e solene comunica a gravidade. Mesmo assim, a causa precisa ser legível, e o caminho de volta, claro.
- **O que aumenta frustração** [I]: animação de morte longa e não pulável em seção difícil; causa ilegível (morte por algo fora da tela ou ocluído); celebração do inimigo; loja ou oferta aparecendo após a derrota (e para menores, isso pode ser ilegal na UE segundo a ACM); near-miss artificial para empurrar retry pago.
- **Como testar** [I]: telemetria de **tempo da morte ao próximo input**, de taxa de quit logo após morte e de número de retries por seção; entrevista "por que você morreu?" (se o jogador não sabe, o feedback falhou); comparar versões com respawn rápido vs lento medindo retries voluntários e frustração autorrelatada.

### Gaps
- Não encontrei números de primeira mão (em segundos) para o respawn de Super Meat Boy ou Celeste.
- Não abri o estudo de praise/flattery nem o de Candy Crush na íntegra.
- Não pesquisei a tela "YOU DIED" de Dark Souls nem a morte narrativa de Hades. Seriam bons contrapontos (morte pesada vs morte como progresso).

---

## 8. Sensações → técnicas (power, weight, satisfaction, surprise/delight, tension, calm, urgency, fairness; escalation, variação, tiers, antecipação, restraint)

### Takeaway
Cada sensação corresponde a um **perfil** de feedback (quanto, quando, onde, em qual canal), e não a um efeito isolado. A evidência empírica cobre bem só o eixo "competência/efetância". As outras sensações dependem de opinião de praticante e de inferência, então precisam de teste. Evidência e prática convergem em três princípios: contraste (restraint torna os picos visíveis), proporcionalidade ao sucesso e legibilidade.

### Cited Findings
- **[estudo]** A sensação de competência vem de feedback que depende de sucesso. Feedback amplificado demais na ação pura reduziu competência. — [Kao et al. 2024](https://doi.org/10.1145/3613904.3642656)
- **[estudo]** Variedade aleatória não aumentou curiosidade. Os autores recomendam testar variação **aprendível** e gradações diferenciáveis de sucesso. — idem
- **[estudo]** Efeito goldilocks: médio e alto superaram os extremos (n=3.018). — [Kao 2020 via Kao 2024](https://doi.org/10.1145/3613904.3642656)
- **[primário, citado em Kao 2024]** Definição original de juice (Kyle Gray et al.): o juice faz o jogador "feel powerful and in control of the world" e "coaches them through the rules of the game". — [Kao et al. 2024](https://doi.org/10.1145/3613904.3642656) (citação do texto de Gray et al.)
- **[primário/secundário]** Peggle: o momento de maior celebração é **raro** (último peg) e foi construído em camadas sucessivas. — [Gamezebo](https://www.gamezebo.com/news/peggle-how-a-spark-started-a-fever/)
- **[estudo]** O som aumenta o arousal e a superestimação de vitórias (24% vs 15%, n=96). — [U. Waterloo](https://uwaterloo.ca/news/news/music-gamblers-ears)
- **[primário]** "Penalty = tempo até voltar a jogar" (fairness/frustração). — [Game Developer, McMillen](https://www.gamedeveloper.com/game-platforms/-i-super-meat-boy-i-s-mcmillen-explains-why-so-hard-)
- **[primário]** "Fear emitters" e áudio sub-audível para tensão. — [Game Informer](https://gameinformer.com/b/features/archive/2009/12/11/feature-noises-in-the-dark-exploring-the-sounds-of-dead-space.aspx); [Game Developer](https://gamedeveloper.com/audio/creating-audio-that-matters)

### Inferences
Tabela de perfis, toda [I] salvo onde indicado:

| Sensação | Alavancas principais | Timing | Canal dominante | Risco | Teste |
|---|---|---|---|---|---|
| **Power** | resposta desproporcional ao input, reação grande do alvo, camada exclusiva de kill (apoio: Gray et al., Kao 2024) | imediato no sucesso | visual + áudio grave | oclusão; tudo vira "power" e nada se destaca | competência/efetância (como Kao) + frame congelado |
| **Weight** | antecipação (windup), impacto com freeze, recuperação lenta, som grave, intensidade proporcional à massa ou altura | antecipação + resolução | animação + som | lentidão de controle | percepção de massa (ordenar objetos por "peso" percebido) + latência de input |
| **Satisfaction** | fechamento claro (o kill/coleta tem fim), ação ligada ao contador, som "redondo" | curto, com fim nítido | áudio + UI | fadiga por repetição | sessão longa + "o que ficou irritante?" |
| **Surprise/delight** | evento raro com camada inédita (caso Peggle), mas com significado (raridade, conquista); não aleatório puro (Kao 2024) | raro, imprevisível no quando, legível no porquê | multicanal | habituação; manipulação se ligado a dinheiro | entrevista "momento favorito" + frequência de skip |
| **Tension** | retirar juice, som espacial, incerteza, feedback diegético (caso Dead Space) | longo buildup, release curto | áudio | ilegibilidade → frustração | fisiológico + "sabia de onde vinha?" |
| **Calm** | baixa amplitude, ritmos lentos, sem shake, cores suaves, feedback sem urgência | lento, previsível | áudio ambiente | tédio | autorrelato de relaxamento, duração de sessão |
| **Urgency** | ritmo acelerando (tempo de música, pulsos), cor de alerta, contador visível, som repetitivo crescente | escalante até o limite | áudio + UI periférica | ansiedade; **pressão de compra** é ilegítima (ACM/ICO) | taxa de erro sob pressão + estresse autorrelatado |
| **Fairness** | telegraph antes do perigo, causa da morte destacada, tolerância de input (Celeste), respawn rápido (Super Meat Boy) | antes (telegraph) e logo depois (causa) | visual + áudio | sutileza demais (horror) ou ruído escondendo o telegraph | "por que morreu?" + retries |

- **Escalation** [I]: crescer em **dimensões** (canais adicionados, duração, camadas exclusivas), não só em intensidade. Sequências (combo, cadeia de coletas) sobem de pitch ou de camada. O pico absoluto fica reservado para os marcos.
- **Variação contra repetição** [I]: separar *micro-variação* perceptual (pitch, sample pool, rotação de partícula), que evita a fadiga sem mudar o significado, de *variação semântica* (outro efeito = outra coisa aconteceu). Kao 2024 sugere que variação aleatória não traz curiosidade. Logo, a micro-variação existe para combater fadiga, não para gerar interesse.
- **Rarity tiers** [I]: cada tier adiciona pelo menos um canal ou camada que os inferiores nunca usam. A codificação é redundante (cor + forma + som). O código é consistente no jogo inteiro (drop, inventário, loja).
- **Antecipação antes da recompensa** [I]: é o pico de arousal, então deve ser honesta (ver §3 e o caso Hearthstone). Deve ter duração curta em loops repetidos e ser pulável depois de vista.
- **Restraint** [I]: definir um **orçamento de juice** por contexto (quantos canais, qual intensidade máxima). Se um evento de rotina usa o máximo, os marcos não têm para onde subir. Kao 2020 (goldilocks) e o caso de oclusão de Kao 2024 são a melhor evidência disso.

### Gaps
- Não encontrei estudos que meçam *weight*, *calm*, *urgency* ou *surprise* como desfechos de manipulações de feedback.
- A tabela é síntese minha. Só as linhas power/competence e fairness (parcialmente) têm apoio empírico ou primário direto.

---

## 9. Evidência sobre reward feedback e comportamento + orientação ética (dark patterns, design para menores)

### Takeaway
O feedback audiovisual de recompensa **altera percepção e arousal** (slots: n=96; Candy Crush: n=60), e o juice "dependente de sucesso" aumenta motivação (n=1.699). A mesma alavanca pode servir à diversão ou à exploração. Reguladores (FTC, ICO, ACM/CPC) já tratam como ilegais ou não recomendados: compras por input ambíguo, pressão após derrota, preços escondidos em moeda virtual e nudges contra o interesse da criança. A academia diverge sobre como rotular "dark patterns".

### Cited Findings
- **[estudo]** Juice dependente de sucesso → +competência, +curiosidade, +efetância. A curiosidade prediz playtime voluntário (n=1.699; sessões curtas; um gênero). — [Kao et al. 2024](https://doi.org/10.1145/3613904.3642656)
- **[estudo, via release]** Som em slots → mais condutância da pele e superestimação de vitórias, 24% vs 15% (n=96). — [U. Waterloo](https://uwaterloo.ca/news/news/music-gamblers-ears)
- **[estudo, não aberto]** Candy Crush, n=60, 30 min: near-misses foram mais excitantes que derrotas. — [Springer](https://link.springer.com/article/10.1007/s10899-016-9633-7)
- **[estudo, não aberto]** Um preprint no eLife relata que pistas audiovisuais elevam a escolha arriscada **quando consistentemente pareadas com vitórias**. Não verifiquei a espécie nem o desenho. — [eLife reviewed preprint 105951](https://elifesciences.org/reviewed-preprints/105951)
- **[primário, regulador UK]** ICO Children's Code, Standard 13 (nudge techniques): não usar nudges que levem crianças a escolhas ruins de privacidade ou a mentir a idade. Incentivar comportamentos de bem-estar (pausas) e fornecer ferramentas como "mid-level pause and save". — [ICO Standard 13](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/13-nudge-techniques/)
- **[primário, regulador UK]** As dicas do ICO para game designers (2023) pedem para avaliar e documentar os riscos de ofertas por tempo limitado ou únicas voltadas a crianças, usar checkpoints e prompts de pausa adequados à idade e preferir nudges positivos. **Aviso:** essa orientação está "under review" após o Data (Use and Access) Act (19/06/2025). — [ICO top tips](https://ico.org.uk/for-organisations/childrens-code-hub/top-tips-for-games-designers-how-to-comply-with-the-children-s-code); [notícia ICO 2023](https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2023/02/new-guidance-to-industry-issued-for-game-developers-on-protecting-children)
- **[primário, regulador UE/NL]** ACM e a rede CPC: preço sempre visível em moeda real; jogos não podem incitar diretamente menores a comprar (caso Star Stable: "players are exhorted to make purchases. This is not allowed."); loja exibida após cada derrota é pressão indevida e proibida; bundles que deixam saldo residual são problema. A ACM **recomenda** (não é lei) proibir loot boxes e moedas virtuais em jogos jogados por menores. — [ACM](https://www.acm.nl/en/publications/acm-and-other-european-consumer-authorities-step-action-protect-gamers-against-deception); [ACM, princípios de marketing para crianças (PDF)](https://acm.nl/system/files/documents/basic-principles-for-advertising-and-marketing-directed-at-children-online.pdf); [ACM guidelines 2024 (PDF)](https://www.acm.nl/system/files/documents/guidelines-protection-of-the-online-consumer-2024.pdf)
- **[primário, regulador EUA]** FTC vs Epic: US$245 mi por dark patterns de compra (botões confusos, compra com um toque, inclusive em loading/sleep) + US$275 mi pela COPPA. — [GamesRadar](https://www.gamesradar.com/fortnite-developer-ordered-to-pay-dollar245-million-to-players-tricked-into-making-unwanted-purchases); [PBS](https://www.pbs.org/newshour/nation/fortnite-maker-epic-games-to-settle-ftc-case-pay-520-million-in-penalties-and-refunds)
- **[estudo/teoria]** Zagal, Björk & Lewis, "Dark Patterns in the Design of Games" (FDG 2013): padrões cujo propósito "can be questioned as unethical". Segundo trabalhos posteriores, são sete tipos em três categorias: temporal, monetária e de capital social. Os autores dizem querer abrir discussão, não acusar criadores. — [Chalmers](https://research.chalmers.se/en/publication/177148); [arXiv (resumo da taxonomia)](https://arxiv.org/html/2412.05039v1)
- **[estudo/teoria, discordância]** Deterding, Stenros & Montola, "Against 'Dark Game Design Patterns'" (DiGRA 2020), criticam o enquadramento de Zagal et al. (o paper não foi aberto; pelo título e resumo, questionam rotular padrões de design como intrinsecamente antiéticos). — [White Rose PDF](https://eprints.whiterose.ac.uk/156460/1/DiGRA_2020_paper_189.pdf)
- **[secundário]** Hearthstone removeu as legendaries duplicadas após a percepção de que o glow de pré-revelação gerava decepção. É um exemplo de ajuste de apresentação de loot por razões de experiência. — [PC Gamer](https://pcgamer.com/hearthstone-changing-card-packs-so-youll-never-get-duplicate-legendaries)
- **[primário]** Pecorella sobre idle games: "constant positive growth and feedback". — [Game Developer](https://gamedeveloper.com/design/the-rise-of-games-you-mostly-don-t-play)

### Inferences
- [I] **Linha ética operacional para skills de reward feedback:**
  1. A celebração deve ser **proporcional ao valor real** para o jogador. Nunca celebrar perdas líquidas (o análogo de LDW).
  2. A antecipação deve ser **honesta** sobre o tier.
  3. Sem near-miss fabricado em sistemas aleatórios pagos.
  4. Sem feedback de recompensa **ligado a gasto de dinheiro real** em produtos para menores (celebração de compra, timers de oferta, loja após derrota).
  5. Preço em moeda real visível; compra com confirmação explícita e input inequívoco.
  6. Ofertas de pausa e salvamento; nenhum feedback que puna a saída (ex.: "você vai perder sua streak!" para crianças). [I: streaks não foram pesquisadas especificamente]
  7. Em loops incremental/tycoon voltados a crianças, o feedback de "volte depois" (offline earnings, notificações) deve ser revisado contra o ICO Standard 13 e as dicas de jogos.
- [I] **A discordância importa para a skill:** a visão Zagal tende a rotular padrões; a crítica de Deterding et al. sugere avaliar contexto e efeito. Recomendação prática: avaliar **efeito e público** (quem é o jogador, há dinheiro, o feedback distorce a percepção de valor?) em vez de proibir técnicas por nome.
- [I] Os estudos de gambling (slots, Candy Crush) usam jogadores assíduos ou apostadores adultos e sessões curtas. Extrapolar para crianças e jogos sem aposta é plausível pelo mecanismo, mas **não demonstrado**.

### Gaps
- Não abri o relatório do Norwegian Consumer Council ("Insert Coin", 2022), nem os relatórios da 5Rights ou o código de práticas de loot boxes da indústria no Reino Unido. São fontes recomendadas para uma próxima rodada.
- Não abri os papers de Dixon, de Candy Crush, de Zagal et al. nem de Deterding et al. na íntegra.
- Não encontrei estudo controlado sobre **apresentação de loot** (duração e intensidade da revelação) em jogos com medida de comportamento de gasto.
- Não verifiquei se a orientação do ICO mudou após a revisão de 2025.

#### Checklist de cobertura

**Por contexto** (✅ coberto com fontes; ◐ parcial, mais inferência que fonte; ❌ gap)

| Contexto | Sensação | Técnicas | Camadas/timing | Exemplos publicados c/ números | O que quebra | Teste |
|---|---|---|---|---|---|---|
| (a) Combate | ✅ | ◐ (só Kao 2024 empírico) | ◐ [I] | ◐ (Kao 2024; sem números de estúdio por arma) | ✅ (oclusão, estudo) | ✅ |
| (b) Movimento | ◐ | ◐ | ◐ [I] | ◐ (Celeste: 4 frames, secundário) | ✅ (XAG 117) | ◐ |
| (c) Recompensas/progressão | ✅ | ✅ | ◐ [I] | ✅ (Dixon n=96 24% vs 15%; Candy Crush n=60; Diablo 0,01%) | ✅ | ✅ |
| (c') Incremental/tycoon | ◐ | ◐ [I] | ◐ [I] | ❌ (talks de Pecorella não assistidas) | ◐ | ◐ |
| (c'') Ética/menores | ✅ | n/a | n/a | ✅ (FTC US$245 mi; ICO; ACM) | ✅ | ◐ |
| (d) UI/menus | ◐ | ◐ | ◐ (Nielsen, não reaberto) | ✅ (caso FTC) | ✅ | ◐ |
| (e) Destruição | ◐ [I] | ◐ [I] | ◐ [I] | ❌ | ◐ | ◐ [I] |
| (f) Horror/tensão | ✅ | ◐ | ◐ [I] | ◐ (Dead Space, sem números) | ◐ | ◐ [I] |
| (g) Falha/morte | ✅ | ✅ | ◐ | ◐ (Super Meat Boy, sem segundos) | ✅ | ✅ [I] |

**Por sensação**

| Sensação | Status | Observação |
|---|---|---|
| Power | ✅ | Gray et al. + Kao 2024 (competência/efetância) |
| Weight | ◐ | só prática/inferência; sem estudo |
| Satisfaction | ◐ | inferência; o goldilocks de Kao 2020 dá apoio indireto |
| Surprise/delight | ◐ | Peggle (primário/secundário); Kao 2024 contra a variação aleatória |
| Tension | ◐ | Dead Space (primário via entrevista); sem estudo |
| Calm | ❌ | nenhuma fonte específica encontrada |
| Urgency | ❌/◐ | só os limites éticos (ACM/ICO); sem fonte de design |
| Fairness | ✅ | McMillen, Thorson, ACM (pressão pós-derrota) |
| Escalation | ◐ | Peggle (camadas); inferência |
| Variação/anti-repetição | ✅ | Kao 2024 (variação aleatória não ajuda); micro-variação = [I] |
| Rarity tiers | ◐ | Diablo (som de raridade), Hearthstone (glow); sem estudo |
| Antecipação | ◐ | Hearthstone, Candy Crush near-miss; inferência |
| Restraint | ✅ | Kao 2020 goldilocks + oclusão de Kao 2024 |
