# Game design: da ideia ao protótipo com escopo e teste (subtópicos 2.1, 2.2, 2.14, 33.2, 33.5)

Notas de pesquisa para a skill "do conceito ao protótipo testável" da coleção Roblox. Data de referência: dezembro de 2026.

**Legenda de acesso a fontes** (vai em cada afirmação):
- **[P-lida]** fonte primária lida na íntegra nesta sessão (via ferramenta de leitura de página, que resume o texto. Citações entre aspas vêm dessa leitura.)
- **[S-lida]** fonte secundária lida (reportagem ou resumo de palestra feito por terceiros)
- **[snippet]** só trecho de resultado de busca. Não confirmado. Não tratar como fato.
- **[conhecimento prévio]** conhecimento de treinamento do pesquisador, sem leitura nesta sessão. Precisa de verificação antes de virar regra da skill.
- **[HISTÓRICO]** material anterior a 2020. Vale como princípio, não como estado atual da indústria.

Núcleo independente de engine nas seções 2.1 a 33.5. Fatos de Roblox ficam na última seção ("Camada Roblox"). Os jogos citados servem para ilustrar o processo, não como modelos de design para copiar.

---

## 2.1 Ideação: métodos de brainstorm, high concept, pilares, fantasia do jogador, USP, referências, como validar uma ideia cedo

### Takeaway
Sessões formais de brainstorm têm pouca evidência a favor. O que aparece nas fontes é ideação sob restrição: tema, prazo curto, um alvo emocional definido antes da mecânica. Depois vem o teste rápido em protótipo ("encontrar a diversão"). Os pilares funcionam como filtro de decisão e devem descrever sensações, não mecânicas nem argumentos de venda.

### Cited Findings
- **Formal brainstorm não produziu nenhum jogo concluído.** Em mais de 50 protótipos feitos em um semestre, o Experimental Gameplay Project (CMU ETC) concluiu que "Formal Brainstorming Has a 0% Success Rate". [P-lida] [HISTÓRICO, 2005] — [Gray, Gabler, Shodhan, Kucic, "How to Prototype a Game in Under 7 Days", Game Developer/Gamasutra, 26/10/2005](https://www.gamedeveloper.com/game-platforms/how-to-prototype-a-game-in-under-7-days)
- **Restrição ajuda a criar.** O mesmo artigo diz: "Somehow, it became easier to be creative when there were restrictions in place". As regras eram um tema comum ("gravity", "swarms"), uma pessoa por jogo e menos de 7 dias. [P-lida] [HISTÓRICO] — [mesmo artigo](https://www.gamedeveloper.com/game-platforms/how-to-prototype-a-game-in-under-7-days). A redação exata da regra dos 7 dias varia entre fontes ("under seven days" vs "seven days"). [snippet] — [Jesper Juul, Ludologist, 2005](https://www.jesperjuul.net/ludologist/2005/10/29/how-to-prototype-a-game-in-under-7-days/)
- **O alvo emocional vem antes da mecânica.** Sobre Tower of Goo, Gabler conta que "the soundtrack and initial art created a combined feeling that drove much of the gameplay decisions". O artigo também recomenda simular mentalmente a reação do jogador e trabalhar de trás para frente antes de programar. Os dias de pré-produção foram descritos como "unquestionably more valuable" que os de desenvolvimento. [P-lida] [HISTÓRICO] — [mesmo artigo](https://www.gamedeveloper.com/game-platforms/how-to-prototype-a-game-in-under-7-days)
- **Tower of Goo virou World of Goo.** O protótipo do EGP foi a base de World of Goo e teve mais de 100 mil downloads em poucos meses. [snippet] — [resultados de busca sobre o EGP](https://www.gamedeveloper.com/game-platforms/interview-gray-gabler-on-experimental-gameplay-project-s-return)
- **Pilares descrevem sensações, não mecânicas.** O conselho recorrente é que pilares devem falar das emoções que o jogo quer provocar e não de como fazer isso. "2D puzzles and platforming" é dado como exemplo de pilar vago demais. As fontes também dizem para manter tarefas e requisitos técnicos fora da lista, usar os pilares como filtro por onde toda ideia nova passa e não confundi-los com pontos de venda (Key Selling Points). [snippet; blogs, não GDC] — [Game Developer, "Design Pillars: The Core of Your Game"](https://gamedeveloper.com/design/design-pillars-the-core-of-your-game); [methods-and-tools-for-level-design](https://methods-and-tools-for-level-design.netlify.app/pillars-goals-and-features)
- **Quantidade de pilares.** As fontes divergem: algumas dizem que 3 é o ideal, outras aceitam 4 ou 5. [snippet] — mesmas fontes acima
- **Exemplos de pilares citados por terceiros** (não confirmados nos vídeos originais):
  - God of War (2018), Rob Davis, GDC: Combat, Father/Son, Exploration.
  - Diablo III: Approachable, Powerful Heroes, Highly customizable, Great item game, Endlessly replayable, Strong setting, Cooperative Multiplayer.
  - Outras palestras citadas sobre pilares: Unpacking (Wren Brier, gratuita no GDC Vault), Subnautica (Charlie Cleveland), Duskers (Tim Keenan, 2017, desenvolvimento guiado por estados emocionais).
  - [snippet] — [resultados agregados](https://gamedevsjourney.substack.com/p/design-pillars-whats-your-game-really); [Game Developer sobre Unpacking](https://www.gamedeveloper.com/design/unpacking-the-design-pillars-of-a-chill-puzzle-game)
- **Supercell: gostar do gênero.** Como critério de ideia e equipe, a Supercell atribui parte do fracasso de Hay Day Pop à falta de conhecimento e de afeto pelo gênero. Tuomas: "love the game you're making. Because if you don't, it's actually very, very difficult". Sem isso, a equipe fica "blindly guessing based on metrics". [P-lida, blog do estúdio, 15/01/2026] — [Supercell, "What We've Learned from Failures"](https://supercell.com/en/news/learning-from-failures/)
- **Supercell: perguntar se terão orgulho.** Em outra decisão, a equipe trocou a pergunta "Will this work?" por "Will we be proud of it?". [P-lida] — [mesmo post](https://supercell.com/en/news/learning-from-failures/)
- **Testar a ideia cedo.** Rami Ismail (Vlambeer): "If you want to explain a game mechanic, build a prototype". [snippet] — [Game Developer, "When making games, there is such a thing as a bad question"](https://www.gamedeveloper.com/business/when-making-games-there-i-is-i-such-a-thing-as-a-bad-question)
- **Nuclear Throne nasceu de jam.** O jogo começou como Wasteland Kings, feito na game jam Mojam, e passou por early access com builds públicas frequentes. A cobertura da GDC 2014 fala em 38 builds e 19 updates em 38 semanas. [snippet + S] [HISTÓRICO, 2014] — [GDC Vault, "Performative Game Development"](https://gdcvault.com/play/1020517/Performative-Game-Development-The-Design); [PocketGamer.biz GDC 2014](https://www.pocketgamer.biz/gdc-2014-vlambeer-talks-nuclear-throne-taking-to-twitch-and-demystifying-game-development/)

### Inferences
- **Sequência de ideação** que a skill pode prescrever, montada a partir das fontes acima:
  1. Restrição (tema, prazo, plataforma).
  2. Fantasia do jogador e alvo emocional em uma frase ("o jogador se sente ___ fazendo ___").
  3. De 3 a 5 pilares escritos como sensações.
  4. High concept de uma linha.
  5. Protótipo do "brinquedo" em dias, não semanas.
  6. Decisão de continuar ou matar com base na reação observada de quem jogou.
- **Teste dos pilares.** Para cada feature proposta, pergunte qual pilar ela serve. Se não serve nenhum, ela vai para a lista de cortes. Isso liga 2.1 diretamente a 33.5.
- **Referências.** Use jogos de referência para isolar uma sensação específica (o "feel" de um pulo, o ritmo de uma partida), não para copiar estrutura. As fontes lidas não trazem um método formal de uso de referências; isto é inferência.
- **[conhecimento prévio, não verificado nesta sessão]**
  - Jesse Schell (The Art of Game Design: A Book of Lenses) propõe "lentes" como perguntas de checagem.
  - Tracy Fullerton (Game Design Workshop) defende um processo "playcentric", com o jogador envolvido desde o início e protótipos físicos.
  - Tynan Sylvester (Designing Games, 2013) defende testar com jogadores e iterar antes de documentar.
  - As três obras merecem leitura direta antes de virar citação na skill.

### Gaps
- Não li palestras GDC de pilares na íntegra. As listas de pilares de God of War e Diablo III vêm de agregadores.
- Não achei fonte primária comparando métodos de brainstorm (SCAMPER, "mash-up", design por restrição) com dados. Fica só a observação qualitativa do EGP (2005).
- Faltam fontes primárias sobre USP e "player fantasy" como termos formais. Hoje são jargão de indústria sem fonte canônica lida.

---

## 2.2 Loops: core loop, meta loop, loops de curto, médio e longo prazo; como diagramar, avaliar e testar; falhas comuns

### Takeaway
Um loop é uma estrutura que se repete: o jogador forma um modelo mental, age, recebe feedback e atualiza o modelo. Conteúdo que não se repete é um "arco" e se esgota depressa. O teste mais útil é remover tudo que se pode "zerar" e ver se o que sobra ainda é um jogo. No Roblox, a doc oficial divide o core loop em três partes:
1. interação minuto a minuto
2. ação mais repetida
3. motor de progressão

O D1 serve para validar o loop, o D7 a progressão e o D30 o "endgame".

### Cited Findings
- **Loops vs. arcos (Daniel Cook).**
  - O loop é um ciclo de modelo mental, ação, feedback e atualização do modelo. É fractal e recorre em vários níveis. Loops são "well suited for mastery tasks that involve trial and error or repeated exposure".
  - O arco tem o mesmo formato, mas não foi feito para repetir: "An arc is a broken loop you exit immediately".
  - [P-lida] [HISTÓRICO, 30/04/2012] — [Daniel Cook, "Loops and Arcs", Lost Garden](https://lostgarden.com/2012/04/30/loops-and-arcs/)
- **Falhas dos arcos.** As pessoas "burn out on them rapidly". Negócios que dependem de uma sequência de arcos entram na "content treadmill", e "If you stop producing content, the business fails". [P-lida] [HISTÓRICO] — [mesmo](https://lostgarden.com/2012/04/30/loops-and-arcs/)
- **Teste de avaliação de Cook.**
  - Pergunte "What repeats and what does not?".
  - Remova puzzles, missões e sequências narrativas que não alimentam um loop, e também tudo que se pode "vencer" ou que fica chato na repetição. Depois veja se o núcleo ainda funciona como jogo. Cook relata que "arcs are almost never critical game elements".
  - Ele também alerta que "Nested, dependent loops yields complex feedback loops and unexpected dynamics" e que loops precisam de "functional feedback that helps players understand causation".
  - [P-lida] [HISTÓRICO] — [mesmo](https://lostgarden.com/2012/04/30/loops-and-arcs/)
- **Core loop na doc do Roblox (três partes).**
  - (1) "minute to minute interaction"
  - (2) "most repeated set of actions", muitas vezes "the defining mechanic of the game"
  - (3) "progression engine"
  - Exemplo de RPG de ação: Explorar → Lutar → Melhorar (árvore de upgrades). "Without a progression system, a game becomes repetitive, boring, and shallow."
  - O diagrama é uma pirâmide de três círculos ligados por setas cíclicas. A página não traz orientação de teste nem de falhas.
  - [P-lida, Creator Docs, atual] — [Roblox Creator Docs, "Core loops"](https://create.roblox.com/docs/production/game-design/core-loops)
- **Core loop na doc de retenção do Roblox.** Ali o core loop é definido como "the actions that users repeat in your game to make progress in a single session". A doc associa cada janela de retenção a uma camada do design:
  - **D1:** core loop, FTUE e performance.
  - **D7:** sistema de progressão, com metas de curto e longo prazo, variedade e dificuldade calibrada.
  - **D30:** "ending system", com conteúdo contínuo e features sociais (trocas, guildas, PvP, torneios, leaderboards).
  - [P-lida] — [Roblox Creator Docs, "Retention"](https://create.roblox.com/docs/production/analytics/retention)
- **Como testar um loop como funil (Roblox).**
  - "List the steps of your core loop" e meça a taxa de conclusão de cada passo.
  - Registre também os resultados negativos, por exemplo derrotas numa batalha contra NPC.
  - "Identify and fix big drop-offs".
  - Leve o jogador à diversão "ideally in 5 minutes or less after entering your game".
  - Mostre um momento recompensador depois do primeiro loop.
  - [P-lida] — [Roblox, "Retention"](https://create.roblox.com/docs/production/analytics/retention)
- **Brinquedo antes de jogo.** O EGP recomenda prototipar primeiro o "toy": "There is no win or lose state, just a fun thing to play with". Depois vem a meta, porque "Without a gameplay goal, a prototype is just a toy – not a game". Também é preciso encurtar o tempo até o momento "oh I get it", senão o jogador desiste. [P-lida] [HISTÓRICO] — [EGP 2005](https://www.gamedeveloper.com/game-platforms/how-to-prototype-a-game-in-under-7-days)
- **Feedback e "juice".** "A juicy game feels alive and responds to everything you do". [P-lida] [HISTÓRICO] — [EGP 2005](https://www.gamedeveloper.com/game-platforms/how-to-prototype-a-game-in-under-7-days)
- **Loop sem inovação no núcleo.** A Supercell descreve Hay Day Pop como um jogo que lançou rápido e reagia a dados, mas "never innovated on the core puzzle". Foi cancelado. [P-lida, 2026] — [Supercell](https://supercell.com/en/news/learning-from-failures/)

### Inferences
- **Hierarquia de loops para a skill.** Ela junta Cook e a doc do Roblox. A correspondência com D1/D7/D30 é inferência que liga as duas fontes.
  - **Curto prazo (segundos):** verbo minuto a minuto e feedback.
  - **Médio prazo (minutos):** a ação mais repetida, que fecha com recompensa.
  - **Longo prazo (dias):** progressão e meta (coleção, upgrades, social), testada por D1/D7/D30.
- **Diagrama mínimo.** Desenhe um círculo por loop, com verbo, recurso ganho e onde ele é gasto. Cada seta deve indicar o recurso que circula. Uma seta sem recurso ou sem feedback visível é um ponto fraco candidato.
- **Falhas comuns a checar:**
  1. Loop sem progressão: repetitivo e raso (Roblox).
  2. Progressão sem loop, só arcos: esgota e cai na content treadmill (Cook).
  3. Loops aninhados com dinâmicas inesperadas, como inflação ou economia quebrada (Cook).
  4. Feedback que não deixa a causalidade clara (Cook).
  5. Tempo até a diversão longo demais. No Roblox o alvo é ≤5 min.
  6. Otimizar métricas sem mexer no núcleo (Hay Day Pop).
- **Verificação.** Use o teste de remoção de Cook no papel, depois o funil de passos do loop no protótipo. Em seguida, D1 e tempo de sessão como sinal do loop, e D7 como sinal da progressão.

### Gaps
- Não li fontes primárias da Supercell, Riot ou Valve sobre diagramação de loops. O formato "core/meta loop" usado em mobile F2P aparece em blogs e não foi verificado aqui.
- Não achei benchmarks numéricos públicos e confiáveis de D1/D7 por gênero. A doc do Roblox não dá números (ver Camada Roblox).
- O post de "skill atoms" de Daniel Cook é citado no artigo de loops, mas não foi lido.

---

## 2.14 Documentação: one-pager, pitch doc, GDD vivo vs estático, wiki, fluxogramas, specs de feature; o que se usa hoje e o que envelhece

### Takeaway
Há consenso entre fontes de épocas diferentes: o GDD central e exaustivo é o artefato que mais envelhece e menos se lê. O que funciona é documentação curta, visual e modular, como one-page designs, user stories, decisões registradas a partir de protótipos e wikis vivos. Um protótipo ou build jogável substitui boa parte do texto.

### Cited Findings
- **Por que o GDD central falha (James Sweatman, lead designer da Jagex, MCV/DEVELOP, 18/07/2014).**
  - "No design document has ever been correct first time".
  - O documento envelhece a cada mudança no jogo. Executivos não leem documentos longos, e desenvolvedores só precisam das partes deles.
  - O formato de planta engessa a criatividade, e decisões grandes tomadas no começo encarecem mudanças.
  - [P-lida] [HISTÓRICO] — [MCV, "Death of the game design document"](https://www.mcvuk.com/development-news/death-of-the-game-design-document/)
- **Alternativas de Sweatman.**
  - Documentar só o necessário para provar a ideia, de preferência como "user story" do ponto de vista do jogador.
  - Prototipar cedo, em papel ou digital.
  - Descobrir o design em equipe.
  - Separar notas de pesquisa de decisões registradas.
  - Usar ferramentas vivas e visuais (wiki, Google Docs) em vez de Word.
  - Ele admite que projetos terceirizados ou com vários estúdios ainda precisam de documentação central. [P-lida] [HISTÓRICO] — [mesmo](https://www.mcvuk.com/development-news/death-of-the-game-design-document/)
- **One-Page Designs (Stone Librande, GDC 2010, na época EA/Maxis).**
  - É documentação de exatamente uma página, com a premissa de que a maioria das pessoas não lê além da primeira página ou tela.
  - Librande também usava storyboards, fluxogramas e matrizes.
  - Em 2013 levou designs de "uma página" e de "uma parede" para SimCity ("Simulating a City, One Page at a Time"). Depois foi para a Riot.
  - [snippet + S] [HISTÓRICO] — [GDC Vault, One-Page Designs](https://gdcvault.com/play/1012785/One-Page); [Game Developer, 2023](https://www.gamedeveloper.com/design/-the-goal-of-design-is-to-efficiently-communicate-ideas-); [Game Developer, SimCity 2013](https://www.gamedeveloper.com/design/pushing-the-limits-in-simulating-a-city-one-page-at-a-time)
- **Estudo acadêmico (ACM SIGDOC).** Com quatro estúdios independentes, concluiu que um GDD exaustivo é raro e que as funções dele são preservadas "in a variety of mediated ways". A amostra é pequena. [snippet] — [ACM SIGDOC, Colby & Colby](https://sigdoc.acm.org/?p=1512)
- **Wikis também incham.** Um capítulo de livro-texto universitário alerta para a tendência de o documento de design ficar muito grande, "especially true if you use a wiki". [snippet] — [Bayreuth, PDF "The Design Document"](https://medienwissenschaft.uni-bayreuth.de/wp-content/uploads/assets/Lehre/201112/Produktionsplanung/TheDesignDocument.pdf)
- **Aviso sobre fontes de "GDD morto".** Várias fontes enfáticas de que "o GDD morreu" ou de "GDD vivo" são fornecedores de ferramentas (Slite, ALLO, GitBook, Wayline), com interesse comercial. [observação do pesquisador sobre resultados de busca] — [ex.: Slite](https://slite.com/learn/game-design-document)
- **O Roblox não fala de documentação.** A página-índice de game design do Roblox não menciona documentos de design, playtest formal nem escopo. [P-lida] — [Roblox, "Design games on Roblox"](https://create.roblox.com/docs/production/game-design)

### Inferences
- **Kit de documentação para a skill**, por estágio:
  1. **One-pager de conceito** (uma página): high concept, fantasia, pilares, core loop desenhado, público, plataforma e sessão-alvo, referências de sensação, maior risco, e a pergunta que o protótipo vai responder.
  2. **Pitch** (para terceiros): one-pager + vídeo ou GIF do protótipo + métricas de playtest, se houver.
  3. **Spec de feature** (uma página por feature): objetivo ligado a um pilar, user story, critérios de aceitação ("definition of done"), métricas de sucesso, fora do escopo.
  4. **Registro de decisões** (data, decisão, evidência, como build ou playtest, e alternativas descartadas).
  5. **Diagramas:** loop, fluxo de telas/FTUE, economia (fontes e drenos).
- **O que envelhece** (inferência a partir de Sweatman e da advertência sobre wikis): números de balanceamento copiados no documento (a fonte de verdade devem ser os dados do jogo ou config), listas completas de conteúdo, seções escritas antes do protótipo, e cronogramas detalhados.
- **O que dura:** pilares, fantasia, decisões registradas com a evidência, e critérios de aceitação.
- **Por contexto:**
  - **Solo dev:** one-pager e lista de tarefas. O registro de decisões evita "redecidir".
  - **Equipe pequena:** specs de uma página com dono definido.
  - **Live game:** acrescente calendário de conteúdo e definição de métricas por evento.

### Gaps
- Não li a palestra de Librande nem as fontes da ACM na íntegra.
- Não achei fonte primária de 2024–2026 de um estúdio grande descrevendo sua prática atual de documentação (Riot, Valve e Supercell não aparecem nos resultados com esse tema).
- Não há dados quantitativos sobre o que envelhece. Tudo é relato.

---

## 33.2 Prototipagem: papel, digital, protótipo guiado por hipótese, vertical vs horizontal slice, MVP, game jams; que pergunta cada um responde; quando jogar fora

### Takeaway
Um protótipo existe para responder uma pergunta de risco (diversão, viabilidade técnica, UI, produção) no menor tempo possível. Uma semana basta para testar quase qualquer ideia de gameplay. Becos sem saída devem ser reconhecidos e abandonados cedo. Arte não salva gameplay ruim. Os termos têm usos diferentes:
- **Vertical slice:** um pedaço em qualidade final, que prova a capacidade de produção.
- **Horizontal slice / MVP:** o jogo de ponta a ponta em versão crua.

Prototipar risco é consenso. O vertical slice é contestado.

### Cited Findings
- **Prazo de uma semana.** "any gameplay idea can be prototyped effectively in less than one week". O EGP também diz: "there was no correlation between time spent in development and how successful the game ultimately turned out". [P-lida] [HISTÓRICO, 2005] — [EGP](https://www.gamedeveloper.com/game-platforms/how-to-prototype-a-game-in-under-7-days)
- **Descartar cedo.** "It's important to quickly recognize dead-end game ideas, cut your losses and move on". Um dos projetos ("Potato") desperdiçou uma semana. [P-lida] [HISTÓRICO] — [EGP](https://www.gamedeveloper.com/game-platforms/how-to-prototype-a-game-in-under-7-days)
- **Táticas do EGP.**
  - Falsificar o que der: "Strategically faking it will save you time and money".
  - A engenharia não importa no protótipo: "The end user will never see your great engineering, and they don't care".
  - Arte não salva: "If the gameplay is horrible, there is no recovery". Mas polimento melhora a sensação.
  - "Complexity is Not Necessary for Fun".
  - Protótipos em paralelo permitem decisões arriscadas: com quatro ao mesmo tempo, "we could make risky design decisions".
  - [P-lida] [HISTÓRICO] — [EGP](https://www.gamedeveloper.com/game-platforms/how-to-prototype-a-game-in-under-7-days)
- **Protótipo em papel (doc do Roblox).**
  - Feito com objetos físicos.
  - Testa interações amplas entre sistemas, sem limites de implementação. É "one of the best mediums for exploring optimal UI and UX designs".
  - Limitações: "None of the prototyping done with paper prototyping can be used literally in the end result". É difícil simular mecânicas únicas, e há risco de falso positivo, quando algo é mais divertido no papel do que no dispositivo.
  - [P-lida] — [Roblox, "Prototyping"](https://create.roblox.com/docs/production/game-design/prototyping)
- **Protótipo no Studio (doc do Roblox).**
  - Testa se a ideia é viável com os recursos disponíveis e se o gameplay funciona jogado.
  - O trabalho é reaproveitável: "you don't have to start over when the prototyping period concludes".
  - Limitação: scripts e assets custam tempo, então "the scope to test potential gameplay interactions and systems is limited".
  - As imagens mostram obbies em greybox (peças cinzas) que depois ganham textura, moedas e partículas.
  - [P-lida] — [Roblox, "Prototyping"](https://create.roblox.com/docs/production/game-design/prototyping)
- **Boas práticas do Roblox.**
  - Protótipos rápidos e focados no que está sendo testado.
  - Foco em core loop, UI/UX, regras (por exemplo, tempo de respawn, locais de spawn) e casos-limite em que o jogador força o sistema.
  - Várias sessões com a equipe para "confirm your findings", depois amigos, família e redes sociais.
  - A doc não dá critério explícito de descarte.
  - [P-lida] — [Roblox, "Prototyping"](https://create.roblox.com/docs/production/game-design/prototyping)
- **Ron Gilbert contra o vertical slice.**
  - "if it's risky from a game play or tech stand point, absolutely build a prototype", mas o vertical slice é "a dumb way to build a game and it results in wasted time and money".
  - Jogos são iterativos: "You build foundations and the build up from there". Analogia: "Da Vinci didn't paint the Mona Lisa one strip at a time".
  - [P-lida, blog Grumpy Gamer, 08/07/2011] [HISTÓRICO]. Nota: um resumo de busca atribuiu este post a Tim Schafer, o que está **errado**. O autor é Ron Gilbert. — [Ron Gilbert, "Vertical Slice"](https://grumpygamer.com/vertical_slice)
- **Definições comuns de slice** (fontes de blog, sem padrão oficial).
  - Vertical slice: pedaço pequeno em qualidade final, com todos os sistemas integrados, usado para pitch a publishers.
  - Horizontal slice: "the bare minimum that we need in order to have the game playable from A to Z", também chamado de MVP.
  - "Vertical slice fills in one level across every discipline; horizontal fills one discipline across every level."
  - [snippet] — [Game Developer, Fragments of Him](https://www.gamedeveloper.com/production/company-growth-and-the-development-approach-of-fragments-of-him); [Xsolla](https://xsolla.com/blog/funding-101-the-impact-of-the-vertical-slice); [Unity Learn](https://learn.unity.com/course/milestones/tutorial/your-first-milestone-vertical-slice)
- **Supercell: matar protótipos como prática.**
  - Os jogos passam por protótipo → beta → soft launch → lançamento global.
  - Das últimas 10 produções, 7 foram mortas no protótipo, 2 no soft launch e 1 (Clash Royale) foi lançada globalmente.
  - Equipes de 3 a 15 pessoas decidem o kill. Depois avisam o CEO e fazem postmortem com a empresa toda.
  - Critérios citados: se é um jogo que se jogaria "for years and years", se as metas do beta foram batidas, se há conteúdo suficiente, e se o time realisticamente consegue consertar. Exemplo: Smash Land, "4.6 people" por 10 meses, morto porque o beta não bateu as metas.
  - "Financial goals are secondary to quality."
  - [S-lida] [HISTÓRICO, 16/03/2016, palestra de Jonathan Dower] — [Game Developer, Kris Graft](https://gamedeveloper.com/business/quality-is-worth-killing-for-supercell-s-ruthless-approach-to-production)
- **Protótipo longo demais (Supercell, 2026).**
  - Clash Mini passou anos em mudanças incrementais, adiando decisões duras de direção de arte e identidade. As escolhas ousadas só vieram quando o tempo e o escopo acabaram, tarde demais.
  - A restrição final foi: "This is the last update you guys can do; you have to increase your monetisation by 10x".
  - "Ambition is just a goal, an idea. Risk-taking is action."
  - [P-lida, 15/01/2026] — [Supercell](https://supercell.com/en/news/learning-from-failures/)
- **A Supercell celebra o aprendizado.** O estúdio estoura champanhe quando mata um projeto e diz que celebra o aprendizado, não o fracasso. [snippet] — [PocketGamer.biz](https://www.pocketgamer.biz/supercell-opens-up-on-cancelled-projects-and-the-role-of-failure-in-creativity)

### Inferences
- **Tabela "que pergunta cada protótipo responde"** (síntese):

  | Tipo | Pergunta | Custo típico | Joga fora? |
  |---|---|---|---|
  | Papel | As regras e sistemas interagem bem? A UI faz sentido? | Minutos a horas | Sempre (Roblox: nada vai literalmente ao produto) |
  | Brinquedo digital / greybox | O verbo central é gostoso de repetir? | Dias (≤1 semana) | Em geral sim. No Studio, parte é reaproveitável |
  | Protótipo técnico | Dá para fazer na plataforma e no desempenho-alvo? | Dias | Código descartável |
  | Horizontal slice / MVP | O jogo inteiro se sustenta de ponta a ponta? Onde o funil vaza? | Semanas | Vira base |
  | Vertical slice | Conseguimos produzir na qualidade final? (pitch/produção) | Semanas a meses | Vira base. Contestado por Gilbert |
  | Beta / soft launch | Retenção e monetização batem as metas? | Meses | Kill se não bater (Supercell) |

- **Protótipo guiado por hipótese.** Escreva antes: "Acreditamos que [verbo/feature] fará [jogador-alvo] sentir [sensação]. Saberemos que é verdade se [observação/métrica] em [N] sessões". Defina um prazo (timebox) e uma condição de morte. Isso aplica ao protótipo o "conditions of satisfaction + timebox" do SeaFeud (ver 33.5).
- **Quando jogar fora:**
  1. O timebox acabou e a hipótese não se confirmou.
  2. Os testadores só se divertem com o que é arte ou tema (o EGP diz que gameplay ruim não se recupera).
  3. A equipe não consegue explicar o que mudaria para consertar (critério da Supercell).
  4. Iteração incremental há muito tempo sem decisão de identidade (Clash Mini).
- **Game jam como formato de prototipagem.** Restrição de tema e prazo, uma pergunta por jam. Nuclear Throne e World of Goo são exemplos de protótipos de jam que viraram jogos.

### Gaps
- Não li o livro de Fullerton nem palestras GDC específicas sobre "find the fun". O termo é jargão difundido e não foi verificado em fonte primária nesta sessão.
- Não há dados sobre a taxa de sucesso de protótipos fora da Supercell e do EGP.
- A palestra de Librande sobre os protótipos em papel de Spore (GDC 2009) não foi lida.

---

## 33.5 Escopo: priorização (MoSCoW, lista de cortes), feature creep, definição de pronto, estimativa para equipes pequenas e solo

### Takeaway
Os postmortems lidos repetem a mesma falha: manter todas as features e ir encolhendo cada uma, em vez de cortar features inteiras. O antídoto documentado é decisão go/no-go com critérios de satisfação e timebox, cortes feitos cedo e com cuidado emocional com a equipe, e restrições duras, porque elas forçam escolhas ousadas.

### Cited Findings
- **Go/No-Go estruturado (SeaFeud, SMU Guildhall, 48 alunos, UE5).**
  - Cada feature tinha "conditions of satisfaction" (CoS). Se não fossem cumpridas dentro do timebox, a feature era cortada.
  - Bastava prova quantificável de que funciona e de que dá para terminar. Não era preciso integração completa.
  - Decisões limitadas a 5 dias, a maioria com menos de 9 horas de trabalho por membro. Foram 6 decisões go/no-go grandes.
  - [P-lida, blog no Game Developer, 26/06/2023, Reed Devany] — [Game Developer](https://www.gamedeveloper.com/programming/-lessons-learned-from-reducing-scope-mid-development-)
- **"Calling it as it is."** Quando uma feature estava muito atrasada ou tinha pouca adesão da equipe, o produtor cortava direto, porque uma revisão formal custaria mais. [P-lida] — [mesmo](https://www.gamedeveloper.com/programming/-lessons-learned-from-reducing-scope-mid-development-)
- **O que foi cortado no SeaFeud.**
  - Os personagens gato: falharam no CoS em 2 dias.
  - Uma das 4 pistas: estava meio milestone atrasada e faltava capacidade de arte. 4 level designers tinham passado 6 semanas nela. Receberam opções, e 3 foram para outras pistas e 1 para o áudio.
  - O jogo saiu com 3 pistas mais polidas, sem sobrecarregar a equipe.
  - Lições: dar à equipe "agency to defend those decisions", não se gabar quando a equipe salva uma feature, e reconhecer o luto pelo que foi cortado.
  - [P-lida] — [mesmo](https://www.gamedeveloper.com/programming/-lessons-learned-from-reducing-scope-mid-development-)
- **Encolher tudo em vez de cortar.** Postmortem compilado: a equipe cortou agressivamente o escopo de cada feature mas manteve todas. Depois de cerca de um ano ficou claro que não dava para terminar tudo com qualidade AAA, e mesmo assim continuaram tentando. [snippet] — [Game Developer, "What Went Wrong? Learning From Past Postmortems"](https://www.gamedeveloper.com/business/what-went-wrong-learning-from-past-postmortems)
- **Sea of Solitude.** Cálculo ruim de prazo e escopo quase fez a produção falhar. [snippet] — [Game Developer](https://gamedeveloper.com/business/how-the-painful-process-of-cutting-ideas-almost-sank-i-sea-of-solitude-i-)
- **Restrição como ferramenta de escopo.**
  - Supercell (Clash Mini): uma "última update" com meta de 10x tirou as opções fáceis. [P-lida, 2026] — [Supercell](https://supercell.com/en/news/learning-from-failures/)
  - EGP: limite de 7 dias e de uma pessoa. [P-lida] [HISTÓRICO] — [EGP](https://www.gamedeveloper.com/game-platforms/how-to-prototype-a-game-in-under-7-days)
- **MoSCoW, matriz impacto/esforço e "backdoor".** Blogs indie recomendam MoSCoW ou matriz impacto/esforço e documentar cada corte com o motivo. Também alertam para o "scope creep backdoor": cortes grandes desfeitos aos poucos por features pequenas que voltam. São blogs genéricos, não postmortems primários. [snippet] — [Wayline](https://www.wayline.io/blog/demystifying-feature-cuts-scope-reduction)
- **Cadência de conteúdo no Roblox** (referência de escopo para live game): "release smaller updates on the existing mechanics every 2-4 weeks" e updates maiores a cada 2–3 meses. [P-lida] — [Roblox, "Retention"](https://create.roblox.com/docs/production/analytics/retention)

### Inferences
- **Processo de escopo para a skill:**
  1. Cada feature recebe pilar, hipótese, CoS e timebox.
  2. Classificação MoSCoW. O "Must" tem que caber no core loop testável. Todo o resto vai para a lista de cortes desde o começo.
  3. A lista de cortes é um documento vivo e explícito, com o motivo de cada corte, para evitar o "backdoor".
  4. Revisão go/no-go em data fixa.
  5. Corte por feature inteira, não "um pouco de tudo".
- **Definition of Done para protótipo:** responde a hipótese, foi jogado por N pessoas fora da equipe, e a decisão foi registrada (continuar, pivotar ou matar).
- **Definition of Done para feature em produção:** cumpre o CoS, roda no dispositivo-alvo mais fraco (no Roblox, mobile), tem telemetria (evento de funil) e passou por playtest.
- **Estimativa para solo ou equipe pequena** (inferência, sem fonte quantitativa lida):
  - Estimar em timeboxes, não em horas por tarefa.
  - Usar a velocidade real dos primeiros protótipos (EGP: cerca de 1 semana por ideia) como base.
  - Tratar a pergunta "o que cortamos se atrasar?" como parte da estimativa.
- **Por contexto:**
  - **Premium:** o escopo fecha no lançamento, e o vertical slice ou o horizontal slice define o resto.
  - **Live game, incluindo Roblox:** lance o menor core loop retentivo e leve o escopo para updates a cada 2–4 semanas.
  - **Solo:** a restrição dura substitui a reunião de go/no-go.

### Gaps
- Não li fonte primária sobre MoSCoW (a origem é o método DSDM, segundo [conhecimento prévio]) aplicado a jogos.
- Não li o "What Went Wrong" compilado nem o artigo de Sea of Solitude na íntegra.
- Não achei estudos com dados de erro de estimativa em equipes indie.

---

## Contextos: técnicas por situação, sensação/resultado buscado, o que quebra e como testar

### Takeaway
A sequência ideia → loop → protótipo → escopo é a mesma em todos os contextos. O que muda é o ponto de validação, a métrica e o tamanho do corte. Premium valida diversão e capacidade de produção. Live game e Roblox validam retenção de loop (D1) e de progressão (D7). Mobile e Roblox exigem tempo até a diversão muito curto e UI pensada primeiro para o celular.

### Cited Findings
- **Mobile, sessão curta e Roblox.** "The majority of Roblox users play on a mobile device". O público é sensível a atrito e tempo de carregamento. Como é fácil entrar e sair, FTUEs rápidos performam melhor. Diversão em ≤5 min. [P-lida] — [Roblox, "Design for Roblox"](https://create.roblox.com/docs/production/game-design/design-for-roblox); [Roblox, "Retention"](https://create.roblox.com/docs/production/analytics/retention)
- **Social como conteúdo.** "users can act as evergreen sources of content for each other". Servidores privados caros desencorajam grupos de amigos. [P-lida] — [Roblox, "Design for Roblox"](https://create.roblox.com/docs/production/game-design/design-for-roblox)
- **Tourists vs locals.** "Tourists" preferem variedade e "locals" profundidade. Os locals formam a base engajada, e tourists podem se converter. [P-lida] — [mesmo](https://create.roblox.com/docs/production/game-design/design-for-roblox)
- **Live F2P mobile (Supercell).** Pipeline protótipo → beta → soft launch → global, com kills na maioria dos protótipos. Os critérios misturam qualidade ("play for years and years") e metas de beta. [S-lida] [HISTÓRICO 2016] — [Game Developer](https://gamedeveloper.com/business/quality-is-worth-killing-for-supercell-s-ruthless-approach-to-production)
- **Indie premium / early access (Vlambeer).** Protótipo de jam virou early access com builds públicas frequentes. A equipe colocou o preço alto de propósito para não ter "a giant influx of players". [snippet] [HISTÓRICO 2014] — [PocketGamer.biz](https://www.pocketgamer.biz/gdc-2014-vlambeer-talks-nuclear-throne-taking-to-twitch-and-demystifying-game-development/)
- **Equipe grande / acadêmica (SeaFeud).** Go/no-go formal com CoS. [P-lida 2023] — [Game Developer](https://www.gamedeveloper.com/programming/-lessons-learned-from-reducing-scope-mid-development-)
- **Solo dev em ciclo de protótipos (EGP).** Uma pessoa, 7 dias, tema. [P-lida] [HISTÓRICO] — [EGP](https://www.gamedeveloper.com/game-platforms/how-to-prototype-a-game-in-under-7-days)

### Inferences
- **Matriz por contexto** (síntese das fontes; a coluna "o que quebra" mistura fontes e inferência):

| Contexto | Sensação/resultado buscado | Técnicas | O que quebra | Como testar |
|---|---|---|---|---|
| Solo dev | Terminar algo divertido | Restrição dura, protótipo de 1 semana, one-pager, lista de cortes | Escopo aberto, polir antes de achar a diversão | Pessoas de fora jogam sem explicação; tempo até "oh I get it" |
| Equipe pequena | Alinhamento e velocidade | Pilares como filtro, specs de uma página, go/no-go com CoS | GDD gigante que envelhece; "encolher tudo" | Revisão go/no-go em data fixa; registro de decisões |
| Premium (PC/console) | Experiência completa e polida | Protótipo de risco → horizontal slice → (vertical slice se houver publisher) | Vertical slice cedo demais (Gilbert); arcos sem loop | Playtest completo de ponta a ponta; teste de remoção de Cook |
| Live / F2P | Retenção de longo prazo | Core loop + progressão + meta; beta/soft launch com metas | Content treadmill; otimizar métricas sem mexer no núcleo (Hay Day Pop) | D1/D7/D30, funil, cohort por update |
| Mobile sessão curta | Diversão imediata, sessões curtas | FTUE curto, UI mobile-first | Tutorial longo, carregamento | Funil FTUE; D1; tempo de sessão |
| Roblox | Diversão em ≤5 min, social, mobile | Greybox no Studio, Experience Beta, funnel events | Atrito no join, UI só para PC, falta de social para D30 | Analytics de retenção/funil, Feedback API, A/B (Experiments) |

### Gaps
- Faltam fontes primárias sobre PC de sessão longa (simuladores, estratégia) e sua metodologia de protótipo. Tynan Sylvester, autor de RimWorld, seria a fonte natural, mas não foi lido.
- Sem dados de duração de sessão do Roblox em fonte oficial lida.

---

## Camada Roblox: orientação oficial de planejamento, prototipagem no Studio, analytics para validar protótipo, testes e publicação

### Takeaway
A documentação oficial (Creator Docs, 2026) cobre core loop, prototipagem (papel e Studio), onboarding, retenção e analytics. Não cobre GDD, playtest formal nem escopo. Para validar um protótipo, o caminho documentado é:
1. Prototipar no Studio (os testes locais estão na aba Test).
2. Testar em privado com o papel "Tester" do grupo, ou abrir como Experience Beta, que não aparece nas recomendações.
3. Medir funil do core loop, D1 e tempo de sessão contra benchmarks de jogos semelhantes.
4. Iterar com Experiments (A/B) e Configs.

### Cited Findings
- **Estrutura da seção de game design.** Design for Roblox, Core loops, Prototyping, Onboarding, Onboarding techniques, Quest design, UI/UX, Monetização (season pass, assinatura, compras contextuais, economia), LiveOps, Analytics essentials e Content updates. Não há páginas de documentação de design, playtest ou escopo. [P-lida] — [Roblox, "Design games on Roblox"](https://create.roblox.com/docs/production/game-design)
- **Core loop em três partes** (minute-to-minute, ação mais repetida, motor de progressão). [P-lida] — [Roblox, "Core loops"](https://create.roblox.com/docs/production/game-design/core-loops)
- **Prototipagem.** Métodos papel e Studio, com os benefícios "time efficiency" e "finding the fun". Os detalhes estão em 33.2. [P-lida] — [Roblox, "Prototyping"](https://create.roblox.com/docs/production/game-design/prototyping)
- **Retenção: definições e ferramentas.**
  - D1, D7 e D30 por cohort de data da primeira visita.
  - Tabela de cohorts diária (10 dias) e semanal (10 semanas), com métricas cumulativas: 7-day playtime per user, 7-day conversion, 7-day e 30-day revenue per user.
  - Quedas após picos de novos usuários são "a typical and temporary outcome".
  - A página não traz benchmarks numéricos.
  - [P-lida] — [Roblox, "Retention"](https://create.roblox.com/docs/production/analytics/retention)
- **Prioridade de métricas.** D1 e tempo médio de sessão são as primeiras a otimizar. Os benchmarks de jogos semelhantes atualizam diariamente e não são sinal direto do algoritmo de descoberta. [snippet; página não lida na íntegra] — [Roblox, "Analytics"](https://create.roblox.com/docs/production/analytics)
- **Benchmarks no DevForum.** Um post antigo diz que os benchmarks de experiências semelhantes cobrem a faixa do percentil 50 ao 90 para D1/D7/D30, tempo de sessão e monetização. A faixa pode ter mudado. [snippet] [HISTÓRICO, post antigo] — [DevForum](https://devforum.roblox.com/t/analytics-similar-experience-benchmarks-broader-access/2210285)
- **Analytics essentials.**
  - Três grupos de KPI: engagement, retention, monetization. A página não os define.
  - Sequência: KPIs → Experiments → Configs. Experiments "allow you to run A/B tests to measure the causal impact of specific changes". Configs "let you adjust in-game values in real time ... without restarting your servers".
  - [P-lida] — [Roblox, "Analytics essentials"](https://create.roblox.com/docs/production/game-design/analytics-essentials)
- **Experience Betas** (post no DevForum de 11/12/2025, conta OrogeneIstari, categoria Announcements, escrito como anúncio da Roblox; o selo de staff não foi confirmado).
  - Fluxo: Settings → Privacy "Public" → "Enable beta mode". Publicar com File > Publish to Roblox. Preencher o Maturity & Compliance Questionnaire.
  - Betas ficam fora de sorts como Recommended For You, mas podem ser buscados e acessados por link. O jogador não vê que é beta.
  - Dá para alternar entre privado e beta quantas vezes quiser, mas só é possível reentrar no beta a cada 10 min. O link não muda ao sair do beta.
  - Ferramentas recomendadas: dashboards de Analytics e Feedback, Player Feedback API (UI ou NPC in-game), Funnel Events e Custom Events para onboarding e core loop. Pode-se trazer público com Sponsored Ads.
  - Para teste só por convite: manter privado e adicionar testers à Community dona com o papel "Tester" ou um papel com a permissão "Playtest all group experiences".
  - Não se sabe se as estatísticas e os likes do beta passam para a fase pública.
  - [P-lida] — [DevForum, "A new way to test before launch: Experience Betas"](https://devforum.roblox.com/t/a-new-way-to-test-before-launch-experience-betas/4144485)
- **Publicação.**
  - Jogos novos são privados por padrão: só você, quem tem Edit e membros do grupo com o papel certo.
  - O acesso de playtest fica em Creator Dashboard > Publish settings > Manage Audience. Também é possível "Invite early testers" (até 10 amigos de idade semelhante).
  - Limite: "You can release up to 5 games per day that have never been released before".
  - Um jogo contém places (comparáveis a cenas ou mapas). Places têm até 100 MB.
  - [P-lida, página atual] — [Roblox, "Publish experiences and places"](https://create.roblox.com/docs/production/publishing/publish-experiences-and-places)
- **Regras de público e classificação** (segundo a mesma página lida; parecem recentes e devem ser verificadas na data de uso).
  - Sem conteúdo restrito, o jogo recebe a classificação "Content May Vary" e é liberado para usuários com verificação de idade 16+.
  - Lançar para todas as idades, incluindo Roblox Kids/Select, exige: verificação de idade, 2FA, assinatura Plus/Premium por 2 meses ou taxa, a avaliação Kids and Select, e classificação até Moderate (9+).
  - Taxa de publicação de 1.000 Robux, reembolsável se o jogo mantiver 25 jogadores altamente engajados por 60 dias. Revisão expressa por 50.000 Robux (48 h).
  - [P-lida] — [Roblox, "Publish experiences and places"](https://create.roblox.com/docs/production/publishing/publish-experiences-and-places). **Atenção:** um snippet de busca da mesma página falava em "5 private experiences ... per day". A redação da página lida diz "5 games per day that have never been released before". Use a versão lida.
- **Beta fechado e aberto (guia de educação do Roblox).** Beta fechado: convite ou pedido de entrada em grupo, depois um papel com acesso. Uma página separada menciona acesso pago em Robux. Beta aberto: jogável pelo público, "but may be lacking content, polish, and quality of life features". [snippet] — [Roblox, "Beta testing experiences"](https://create.roblox.com/docs/education/developer/beta-testing-experiences)
- **Testes locais no Studio.** Existem os modos de teste do Studio e a aba Test. As páginas não foram lidas nesta sessão. [snippet] — [Roblox, "Studio testing modes"](https://create.roblox.com/docs/studio/testing-modes); [Roblox, "Test tab"](https://create.roblox.com/docs/studio/test-tab)
- **Sistemas mapeados a janelas de retenção.** D1 = core loop, FTUE e performance (testar em vários dispositivos, monitorar crashes, FPS e erros a cada update). D7 = progressão (medir quantos chegam a cada nível usando itens como marcadores). D30 = conteúdo e social. [P-lida] — [Roblox, "Retention"](https://create.roblox.com/docs/production/analytics/retention)
- **Plataforma.** Mobile-first, sensível a atrito, social, tourists/locals, descoberta ligada a criadores de conteúdo e YouTube ("Creator Cam" que esconde a UI), e público envelhecendo. [P-lida] — [Roblox, "Design for Roblox"](https://create.roblox.com/docs/production/game-design/design-for-roblox)

### Inferences
- **Pipeline de validação Roblox para a skill:**
  1. Papel ou whiteboard para regras e UI.
  2. Greybox no Studio, com teste local multi-cliente na aba Test.
  3. Privado com papel "Tester" do grupo, para 5 a 20 pessoas observadas.
  4. Instrumentar Funnel Events em cada passo do core loop e do FTUE antes de abrir.
  5. Experience Beta e, se possível, Sponsored Ads para trazer uma amostra fria.
  6. Ler o funil (onde vaza), D1 e tempo de sessão contra benchmarks de jogos semelhantes.
  7. Iterar com Configs (sem republicar) e Experiments (A/B), depois ir a público.
  8. Cadência de 2–4 semanas por update pequeno.
- **Critério de kill ou pivot no Roblox** (inferência, sem número oficial): o funil vaza antes do fim do primeiro loop, mesmo com o FTUE corrigido, e o D1 da amostra beta fica abaixo da faixa dos jogos semelhantes depois de 2 ou 3 iterações focadas no core loop.
- **Cuidado com amostras pequenas.** D1 e D7 de dezenas de jogadores são ruidosos. Use observação qualitativa (gravação, Feedback API) junto com os números.

### Gaps
- Nenhuma fonte oficial do Roblox lida dá valores numéricos de "bom" D1/D7. Os benchmarks são relativos e vistos dentro do dashboard.
- Não li as páginas de Funnel Events/Custom Events, Experiments, Configs, Studio testing modes, Onboarding e LiveOps. Ficam para a pesquisa de analytics e de liveops.
- O status de staff do autor do post de Experience Betas e o que acontece com as estatísticas do beta ao ir a público não foram confirmados.
- As regras de publicação para todas as idades (taxas, Kids/Select) parecem mudanças recentes e podem mudar de novo. Verifique na data de uso.
- Não achei guia oficial do Roblox de "planejamento de projeto" ou documento de design. A doc pula da ideação para core loop e prototipagem.
