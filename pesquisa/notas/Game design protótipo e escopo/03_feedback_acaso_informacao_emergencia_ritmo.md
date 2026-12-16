# Tópico 2 (2.7 a 2.11): recompensa, acaso, informação, emergência e ritmo

Notas de pesquisa para skill de gameplay design (núcleo agnóstico de engine e camada Roblox separada). Data de corte: dezembro de 2026.

**Legenda de acesso (aparece em cada afirmação):**
- **[primária lida]**: abri e li a fonte original (doc oficial, slides do autor, artigo do próprio autor).
- **[secundária lida]**: li um relato de terceiros sobre a fonte (reportagem, wiki comunitária).
- **[resumo]**: só o abstract ou um resumo do paper; o texto completo não foi lido.
- **[snippet]**: só trecho de resultado de busca. **Não tratar como fato confirmado.** Serve como pista a verificar.
- **[cálculo próprio]**: número que calculei e verifiquei por script (Python, Monte Carlo ou busca exata). Não foi publicado pela fonte.
- **[HISTÓRICO]**: material de 2014 ou antes; os princípios continuam valendo, mas não é estado da arte.

"Juice" (impacto visual e sonoro) fica fora deste arquivo. Aqui o assunto é a **estrutura** da recompensa.

---

## 2.7 Feedback e recompensa: tipos, esquemas de reforço, timing e limites éticos

### Takeaway
A evidência empírica de que esquemas de **razão variável** "viciam" jogadores em jogos comerciais é **mais fraca** do que o folclore de design sugere. Os estudos são pequenos, em laboratório, e às vezes têm resultado nulo. Já a associação entre **gastar em loot box** e **gravidade de jogo-problema** é consistente: pequena a moderada, replicada em meta-análises (r ≈ 0,26 a 0,27), com causalidade indefinida. Para público jovem, como no Roblox, o design deve tratar recompensa aleatória paga como risco regulado. Recompensa variável **gratuita** e ligada à habilidade é o terreno seguro.

### Cited Findings

**Esquemas de reforço: o que a evidência mostra de fato**
- Uma tese de Princeton (2012), com um jogo construído para o estudo, encontrou preferência por esquemas **variáveis** em relação a fixos **com a mesma média**. A exceção foi quando a amplitude do esquema variável aumentava. A própria tese diz que há "pouco trabalho" com jogos e humanos. **[snippet]** — [Princeton TR 2012](https://www.cs.princeton.edu/techreports/2012/931.pdf)
- Tese da Univ. da Tasmânia (n = 51): reforço por **razão** aumentou de forma significativa a duração de jogo e a persistência após falha, comparado ao controle. A diferença entre razão **variável** e **fixa** **não foi significativa**. **[snippet]** — [UTas thesis](https://figshare.utas.edu.au/articles/thesis/The_influence_of_ratio-reinforcement_on_video-gaming_behaviour/23239106/1)
- Uma análise de conteúdo classificou The Mighty Quest for Epic Loot como "reforço parcial" e Team Fortress 2 e Destination Sol como "reforço contínuo". O jogo de reforço parcial foi avaliado como mais divertido. **[snippet]** — [Kao 2012 (MIT), via busca](https://people.csail.mit.edu/dkao/pdf/kao2012rewardpreference.pdf)
- Um estudo com loot box encontrou evidência "moderada a forte" de **efeito nulo** da condição sobre tomada de risco, sem moderação por sintomas de jogo-problema. **[snippet]** — [Scientific Reports 2022](https://link.springer.com/10.1038/s41598-022-21222-3)
- Os esquemas reais de pagamento de jogos comerciais quase nunca são públicos, o que limita a pesquisa. **[snippet]** — [UTas thesis](https://figshare.utas.edu.au/articles/thesis/The_influence_of_ratio-reinforcement_on_video-gaming_behaviour/23239106/1)

**Loot boxes e jogo-problema**
- Zendle & Cairns (2018, PLOS ONE), n = 7.422: associação entre gasto em loot boxes e gravidade de jogo-problema de **η² = 0,054**. Para outras compras in-game com dinheiro real, a associação foi de η² = 0,004. A replicação de 2019, com amostra não autosselecionada, deu **η² = 0,051**. Os autores dizem que não é possível separar as direções causais. **[snippet]** — [White Rose eprint 139116](https://eprints.whiterose.ac.uk/139116/1/journal.pone.0206767.pdf); [York news](https://www.york.ac.uk/news-and-events/news/2018/research/researchers-find-link-problem-gambling-loot-boxes/)
- Meta-análises: Spicer et al. (2022, New Media & Society, 13 estudos) e Garea et al. (15 estudos) encontraram correlações positivas de **0,27** e **0,26** entre loot boxes e jogo-problema. A descrição é "pequenas a moderadas, mas clinicamente relevantes". Os números foram relatados por Hing et al. **[snippet]** — [PMC9295209 (Hing et al.)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295209); [Spicer 2022, BCU](https://www.open-access.bcu.ac.uk/14466)
- Adolescentes: até a data de Hing et al., só **3 estudos** tinham examinado especificamente essa faixa. Zendle et al. (2019), com n = 1.155 jovens de 16 a 18 anos, achou associação "moderada a grande". Hing et al. (2022) concluem que loot boxes atraem desproporcionalmente adolescentes com problemas de jogo, sem estabelecer causalidade. **[snippet]** — [PMC9295209](https://pmc.ncbi.nlm.nih.gov/articles/PMC9295209); [PMC6599795](https://pmc.ncbi.nlm.nih.gov/articles/PMC6599795)
- Hipóteses causais em aberto: (a) quem tem jogo-problema compra mais; (b) efeito "porta de entrada"; (c) relação dinâmica. **[snippet]** — [Spicer 2022](https://www.open-access.bcu.ac.uk/14466/1/Spicer_Loot_Boxes_Problem_Gambling_2021.pdf)
- King & Delfabbro (2018, editorial na *Addiction*) cunharam "monetização predatória". São esquemas que ocultam o custo de longo prazo até o jogador estar comprometido e que usam divulgação limitada, solicitações inevitáveis e **manipulação de resultados de recompensa**. O ritmo, a repetibilidade e a aleatoriedade convidam a comparações com máquinas eletrônicas de jogo. A citação tem conflito de volume/DOI entre fontes. **[snippet]** — [Adelaide repo](https://digital.library.adelaide.edu.au/dspace/handle/2440/114018?mode=full); [Flinders](https://researchnow.flinders.edu.au/en/publications/predatory-monetization-schemes-in-video-games-eg-loot-boxes-and-i/)

**Timing e estrutura de recompensa (prática de designer)**
- Sid Meier (GDC 2010): "You almost cannot reward the player enough" nos **primeiros 15 minutos**; "You cannot reward and reflect progress too much in a game". Os jogadores preferem progresso constante a picos e vales, assumem o crédito pelas vitórias e culpam o jogo pelas derrotas. **[secundária lida, HISTÓRICO]** — [Game Developer, relato da palestra](https://www.gamedeveloper.com/game-platforms/gdc-sid-meier-s-lessons-on-gamer-psychology)
- Meier: recompensas imaginárias e baratas funcionam. Em Civilization Revolution, uma mensagem sobre "ursos dançantes" enviados por um nobre distante, que não existem no jogo, alimenta o ego do jogador a custo quase zero. **[secundária lida, HISTÓRICO]** — [Game Developer](https://www.gamedeveloper.com/game-platforms/gdc-sid-meier-s-lessons-on-gamer-psychology)

### Inferences
- **Tipos de recompensa para catalogar na skill:** progresso (barra, nível), poder (stats, itens), acesso (área, modo), expressão (cosmético), informação (lore, segredo), social (status, presentes), sustento (recursos para continuar). Essa taxonomia é síntese minha a partir das fontes; não foi citada. Cada tipo deve responder a uma pergunta: "o que o jogador faz diferente depois de receber isso?".
- **Esquemas, em linguagem prática:** razão fixa (a cada N ações), razão variável (chance por ação), intervalo fixo (diário, temporizador) e intervalo variável (evento aleatório no tempo). A lição honesta da literatura é que o "variável" **não** é comprovadamente superior ao fixo em jogos. O que aparece nos dados é que **qualquer** reforço por razão aumenta persistência. Use o variável pela **surpresa e variedade de conteúdo**, não como "gancho comportamental".
- **Regras de ética (propostas para a skill):**
  1. Aleatoriedade paga só com odds visíveis e com alternativa determinística, porque o Roblox já exige isso (ver Camada Roblox).
  2. Nada de "near-miss" fabricado nem manipulação de resultado depois do pagamento. É exatamente o que King & Delfabbro chamam de manipulação de resultado.
  3. Nada de urgência falsa, no espírito das regras de monetização do Roblox.
  4. Separe a recompensa de **habilidade** (determinística, ou aleatória só na entrada) da recompensa de **conveniência**.
- **Falhas típicas:** inflação de recompensa, em que tudo brilha e nada importa; recompensas sem uso; buraco no meio da curva, quando o hook dos 15 minutos acaba e não há objetivo de médio prazo; recompensa de login que vira obrigação.
- **Testes:**
  - Telemetria de "tempo até a primeira recompensa" e do "intervalo médio entre recompensas" por faixa de sessão.
  - Playtest perguntando "o que você quer agora?" a cada 5 minutos. Se não houver resposta, o objetivo de curto prazo está faltando.
  - Checagem ética: "eu mostraria este fluxo de compra ao pai de um jogador de 10 anos?".

### Gaps
- **Drummond & Sauer (2018, Nature Human Behaviour):** o fetch falhou por paywall. Não confirmei os números (quantos jogos foram examinados e quantos atendiam aos 5 critérios psicológicos de jogo de azar). Não usar números de memória.
- Não encontrei estudo com dados de jogos comerciais que compare esquemas fixo e variável em retenção real. A evidência é de laboratório ou correlacional.
- A palestra de Sid Meier no GDC Vault não foi assistida. O exemplo das "odds 3:1" que costuma circular **não apareceu** nos relatos lidos.

---

## 2.8 Aleatoriedade: entrada vs saída, pity, aleatoriedade percebida vs real, testes de justiça

### Takeaway
A distinção mais útil é **quando** o sorteio acontece:
- **Aleatoriedade de entrada** acontece antes da decisão e cria problemas novos para o jogador resolver.
- **Aleatoriedade de saída** acontece entre a decisão e o resultado e cria tensão, mas atrapalha o aprendizado.

Jogadores avaliam probabilidade mal. Por isso vários jogos de sucesso "mentem a favor do jogador": 2RN em Fire Emblem, aim assist oculto em XCOM 2, PRD em Dota. Também existem sistemas de pity, e a política do Roblox exige divulgar os números quando eles afetam itens pagos.

### Cited Findings

**Entrada vs saída**
- Burgun (2014): "Output randomness is noise injected between the player's decision and the outcome". A aleatoriedade de entrada "informs the player before he makes his decision". Ele afirma que a de saída "does not increase the depth of a game" e que "random games delay learning". Aceita "well-balanced, low-variance input randomness" e diz que jogos single-player **exigem** aleatoriedade de entrada. Avisa que uma entrada aleatória revelada perto demais da decisão funciona, na prática, como saída. Exemplos de saída: Risk, X-COM, FTL. De entrada: mapas de Civilization e Rogue, cartas abertas em Agricola. **[primária lida, HISTÓRICO]** — [Burgun, Game Developer 2014](https://www.gamedeveloper.com/design/randomness-and-game-design)
- Burgun depois reviu em parte essa posição ("How Strategy Games can use Output Randomness") e deu algum crédito aos defensores da aleatoriedade de saída. A página original deu 404. **[snippet]** — [keithburgun.net](https://keithburgun.net/how-strategy-games-can-use-output-randomness)
- Os termos entrada/saída são atribuídos a Geoff Engelstein (segmento GameTek / podcast Ludology). Relatos secundários dizem que ele considera a aleatoriedade de entrada mais tolerada pelos jogadores, "sem regras rígidas". **[snippet]** — [Skeleton Code Machine](https://www.skeletoncodemachine.com/p/input-output-randomness-part-1); [Game Developer, "2 types of randomness"](https://www.gamedeveloper.com/game-platforms/the-2-types-of-randomness-and-how-to-apply-them-to-your-board-game)

**Percepção e "mentiras" benignas**
- Sid Meier: depois de um evento aleatório, jogadores sentem que o computador rolou "just to be difficult", o que gera paranoia. Doses pequenas funcionam se **parecerem** justas. **[secundária lida, HISTÓRICO]** — [Game Developer](https://www.gamedeveloper.com/game-platforms/gdc-sid-meier-s-lessons-on-gamer-psychology)
- **Fire Emblem, "true hit"**:
  - **1RN** (rolagem única) nos primeiros jogos, de Shadow Dragon a Thracia 776.
  - **2RN** (média de duas rolagens) de Binding Blade a Awakening e em Three Houses.
  - **Híbrido** em Fates, Shadows of Valentia e Engage: 1RN abaixo de 50 e uma função senoidal a partir de 50.
  - Exibido vs real no 2RN: 20 → 8,2%; 50 → 50,5%; 70 → 82,3%; 80 → 92,2%; 90 → 98,1%.
  - A wiki não informa a motivação oficial.
  
  **[secundária lida]** — [Fire Emblem Wiki, True hit](https://fireemblemwiki.org/wiki/True_hit). Recalculei a tabela 2RN e os valores bateram: 8,2 / 50,5 / 82,3 / 92,2 / 98,1 **[cálculo próprio]**.
- **XCOM 2, "aim assist" oculto:** leituras comunitárias do `DefaultGameCore.ini` citam um mínimo de 50% e um máximo de 95% para o assist, um bônus por sequência de erros (`MissStreakChanceAdjustment`) e assist desligado no Legend. Os valores **conflitam** entre fontes e dificuldades. **[snippet, comunidade]** — [Steam discussions](https://steamcommunity.com/app/268500/discussions/0/2572002906858181111); [Giant Bomb blog](https://www.giantbomb.com/profile/mirado/blog/xcom-2-is-un-fair/112632/)
- Uma reportagem afirma que o jogo Dispatch faz ações com mais de 76% de chance sempre terem sucesso, "como XCOM". Só vi o título. **[snippet]** — [PC Gamer](https://www.pcgamer.com/games/strategy/just-like-xcom-superhero-comedy-dispatch-cheats-random-percentages-of-success-in-the-players-favor-anything-that-had-over-a-76-percent-success-chance-would-automatically-succeed)
- **Advance Wars 2:** a prévia de dano mostra geralmente o **mínimo**, e o dano real pode ser de 0 a 9% maior. Alguns comandantes têm "azar" que reduz o dano abaixo da prévia. **[secundária lida]** — [Diplograph, "lie about probability"](https://diplograph.net/notes/games/randomness/lie-about-probability)

**PRD (Dota 2 / Warcraft III)**
- O mecanismo é P(n) = C·n, em que n é o número de tentativas desde o último acerto, e a chance volta a zero depois de cada proc. Para Bash (p nominal = 25%), C ≈ 0,0847: cerca de 8,5% no 1º golpe, 17% no 2º e 25,5% no 3º. O sistema reduz sequências de acertos, intervalos longos sem acerto e o valor de "preparar" o proc em creeps antes da luta. O engine de WC3 codifica C incorretos para p alto. **[secundária lida]** — [Diplograph, Dota 2 PRD](https://diplograph.net/notes/games/randomness/dota-2-prd)
- Tabela de C e número máximo de tentativas até o acerto garantido (⌈1/C⌉). Resolvi C por bisseção, exigindo que 1/E[N] = p. Para 25%, o resultado bate com a fonte (0,0847). **[cálculo próprio]**

  | p nominal | C | máx. tentativas |
  |---|---|---|
  | 5% | 0,00380 | 264 |
  | 10% | 0,01475 | 68 |
  | 15% | 0,03222 | 32 |
  | 20% | 0,05570 | 18 |
  | 25% | 0,08474 | 12 |
  | 30% | 0,11895 | 9 |
  | 40% | 0,20155 | 5 |
  | 50% | 0,30210 | 4 |

**Números para calibrar a percepção de "injustiça"**
- Com 90% de acerto, a chance de ver **pelo menos 2 erros seguidos** numa sessão de 40 tiros é de cerca de **30%**. Com 75%, a chance de pelo menos 3 erros seguidos em 40 tiros é de cerca de **37%**. **[cálculo próprio, Monte Carlo com 100 mil execuções]** Isso explica por que sequências "impossíveis" são reclamação comum mesmo com RNG correto.

**Pity / proteção contra azar**
- A política do Roblox trata **sistemas de pity** e **luck boosts** como "probability modifier items". Quando estão ativos em itens pagos, as odds exibidas precisam ser atualizadas dinamicamente. **[primária lida]** — [Roblox Creator Docs, Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items.md)

### Inferences
- **Regra de decisão para a skill:**
  - Se o objetivo é **aprendizado e maestria** (PvP competitivo, puzzle, tática pura), concentre a aleatoriedade na **entrada**, com baixa variância e revelada cedo.
  - Se o objetivo é **drama e história** (roguelike, party game, RPG), aceite aleatoriedade de **saída**, mas com mitigação: PRD, pity, bad-luck protection, 2RN, piso de dano, informação mostrada antes do compromisso.
- **"Mentir a favor do jogador" é uma ferramenta, com custo:** vale quando o público quer **sentir** que as chances exibidas são justas (casual, jovem, narrativo). Para público competitivo ou "min-maxer", a descoberta da mentira corrói a confiança. A alternativa é **exibir a regra**, como o PRD documentado de Dota. Em itens **pagos** no Roblox, a "mentira" é proibida: as odds exibidas têm de ser as reais (ver Camada Roblox).
- **Contextos e sensação buscada:**
  - **PvP competitivo:** busca-se "perdi porque errei". Técnica: pouca aleatoriedade de saída e PRD em procs. Quebra quando um crit decide a partida.
  - **Roguelike:** busca-se "esse run é único, e eu me adaptei". Técnica: aleatoriedade de entrada forte (mapa, ofertas de itens), escolha entre 2 ou 3 opções, rerolls limitados. Quebra com seed injogável ou com dependência de um único item.
  - **Tático por turnos:** busca-se tensão calculada. Técnica: % visível, 2RN ou assist, escudos que protegem do pior caso. Quebra com o "95% errado" em momento crítico.
  - **Party game:** busca-se riso e o novato podendo ganhar. Técnica: saída alta e catch-up. Quebra quando o habilidoso nunca ganha ou quando o acaso domina tudo.
  - **Simulador/idle com gacha:** busca-se "um dia eu consigo". Técnica: pity visível e odds claras. Quebra quando não há teto de azar.
  - **Público jovem:** busca-se "sempre ganho alguma coisa". Técnica: piso garantido e nada de near-miss. Quebra com frustração e com pedidos de compra aos pais.
- **Como testar a percepção de justiça:**
  1. Registre o resultado real e o exibido e confirme que a distribuição empírica bate com o projetado.
  2. Monitore a maior sequência de falhas por jogador e alerte quando ela passar do percentil 99.
  3. No playtest, pergunte "o jogo foi justo?" logo depois de um evento de azar e compare com o histórico real.
  4. Faça teste A/B de PRD contra RNG puro, olhando abandono depois de uma sequência negativa.

### Gaps
- O texto original de Engelstein (livro *Building Blocks of Tabletop Game Design* ou episódio do GameTek) não foi lido; só resumos.
- Não há confirmação oficial da Firaxis sobre os valores de aim assist. Os números vêm de leituras comunitárias e conflitam.
- Não encontrei estudo controlado e publicado sobre "aleatoriedade percebida" com dados de jogos comerciais. A evidência é de design e comunidade.
- A página "C Values" da wiki de Dota não pôde ser lida (403/402). A tabela acima é cálculo próprio validado só no ponto de 25%.

---

## 2.9 Informação: perfeita vs imperfeita, oculta, fog of war, legibilidade

### Takeaway
O padrão saudável é mostrar **tudo o que é necessário para prever as consequências de uma escolha** e ocultar **o que impede uma estratégia única dominante** (intenções do oponente, ordem de compra, mapa não explorado). Ocultação excessiva gera escolhas arbitrárias e culpa atribuída ao jogo. A questão-chave não é se a informação é mostrada, mas **quando** ela chega ao jogador.

### Cited Findings
- Jon Shafer (2012; lead designer de Civilization V): "Having some form of hidden information is a crucial element to preventing a single strategy from dominating". Uma decisão interessante tem "two or more options which are (roughly) equal in value over the long term". Quando as consequências não são claras, o jogador escolhe de forma arbitrária e culpa o jogo. "The mechanics of the game need to be laid bare". Em geral, forneça o máximo de informação, sobretudo sobre as consequências. Onde ficar no espectro estratégia/sabor é decisão de cada equipe. **[primária lida, HISTÓRICO]** — [Shafer, Game Developer 2012](https://www.gamedeveloper.com/design/the-more-you-know-making-decisions-interesting-in-games)
- Shafer: informação perfeita (damas) permite "resolver" o jogo, e "A game solved in this manner quickly loses whatever charm and joy it once held". **[primária lida, HISTÓRICO]** — [Shafer 2012](https://www.gamedeveloper.com/design/the-more-you-know-making-decisions-interesting-in-games)
- Burgun trata o fog of war como a pergunta "at what point does new information reach the player?". Para ele, se a informação oculta importa, o fog não deve sumir por completo em algum ponto da partida. **[snippet; página original deu 404]** — [keithburgun.net](https://keithburgun.net/fog-of-war-in-push-the-lane-and-strategy-games-generally/)
- Padrões de fog of war:
  - Escolhas de design: o fog é compartilhado entre jogadores? Ele volta depois de explorado? Se volta, incentiva revisitar.
  - Movimento inimigo em área explorada normalmente não é mostrado sem observação.
  - Em jogos com muita informação, permitir que o jogador **reduza** a apresentação evita paralisia por análise.
  
  **[snippet]** — [VU Amsterdam pattern wiki](https://math.vu.nl/~eliens/media/pattern-fogofwar.html)
- Sid Meier, como exemplo de informação incompleta usada a favor da experiência: um antagonista com bigode preto em Pirates! dispensa backstory, porque "Take advantage of what the player will almost automatically provide with their own imagination". **[secundária lida, HISTÓRICO]** — [Game Developer](https://www.gamedeveloper.com/game-platforms/gdc-sid-meier-s-lessons-on-gamer-psychology)

### Inferences
- **Checklist "o que mostrar"** (síntese minha):
  1. As regras e o resultado esperado de cada ação: mostrar sempre.
  2. Probabilidades: mostrar quando o jogador decide com base nelas. Em item pago no Roblox, é obrigatório.
  3. O estado do oponente: ocultar parcialmente, com meios de descobrir (scout, sons, rastros).
  4. O futuro (próxima carta, próxima onda): mostrar uma janela curta, como peça seguinte ou intenção do inimigo, para converter aleatoriedade de saída em entrada.
  5. Valores internos (MMR, ajuste dinâmico de dificuldade): ocultar costuma ser aceitável, mas planeje o que acontece se for descoberto.
- **Contextos e sensação:**
  - **Competitivo/RTS:** busca-se ler o oponente. Técnica: fog com scouting e informação "barata mas arriscada". Quebra quando a informação é gratuita (maphack) ou impossível de obter.
  - **Horror:** busca-se medo do desconhecido. Técnica: ocultar a ameaça e mostrar sinais indiretos (som, rastro). Quebra quando a ameaça é vista demais e vira inimigo comum, ou quando nunca há sinal e vira injustiça.
  - **Roguelike:** busca-se arriscar com conhecimento parcial. Técnica: ícones de sala, prévia de recompensa. Quebra com morte por informação inexistente.
  - **Puzzle/tático:** busca-se "eu deduzi". Técnica: informação perfeita ou quase. Quebra com regra oculta.
  - **Social dedução e party game:** a informação oculta é **o próprio jogo**. Quebra quando há vazamento por UI ou por voz fora do jogo.
  - **Público jovem:** busca-se clareza. Técnica: mais legível, menos oculto, setas e ícones grandes. Quebra com confusão e abandono no onboarding.
- **Testes de legibilidade:**
  - Peça ao jogador que **preveja em voz alta** o resultado antes de agir. A taxa de acerto mede a legibilidade.
  - "Teste do screenshot": mostre um quadro congelado e pergunte quem está ganhando e por quê.
  - Na telemetria, registre ações seguidas de "undo" ou abandono e mortes por fonte que o jogador nunca viu.

### Gaps
- Não encontrei fonte primária moderna (GDC 2020 ou posterior) específica sobre legibilidade de sistemas. A base aqui é Shafer (2012) e Burgun.
- Não li os artigos de Burgun sobre fog of war (404); só o snippet.

---

## 2.10 Emergência: sistemas, sandbox, imersive sim, prototipar sem caos

### Takeaway
A emergência vem de **poucas regras consistentes aplicadas a tudo**. O exemplo de referência é a "multiplicative gameplay" de BotW/TotK: um motor de química que calcula mudanças de **estado** e um motor de física que calcula **movimento**. Para isso funcionar, objetos que ficam "fora do sistema" precisam ser eliminados, como no caso de TotK, que migrou para um mundo inteiramente físico. O custo é o caos de desenvolvimento e os exploits, que o immersive sim trata como uma solução **legítima** do jogador.

### Cited Findings
- **BotW (GDC 2017):**
  - Takuhiro Dohta apresentou a "multiplicative gameplay" concebida por Hidemaro Fujibayashi.
  - O motor de física governa movimento e momento. O motor de química é um "rule-based state calculator" que governa como materiais mudam de estado em contato com elementos.
  - **Elementos** são coisas sem estado constante (fogo, água, gelo). **Materiais** são sólidos (árvores, pedras, o próprio jogador).
  - As fontes divergem sobre a lista exata de elementos: algumas incluem vento e eletricidade.
  
  **[snippet; Thumbsticks bloqueou o fetch]** — [Thumbsticks](https://www.thumbsticks.com/gdc-17-breath-of-the-wild-science-lies); [GamesBeat](https://gamesbeat.com/the-legend-of-zelda-breath-of-the-wild-makes-chemistry-just-as-important-as-physics/); [Engadget](https://www.engadget.com/2017/03/12/breath-of-the-wild-gdc-talk/)
- Relatos dizem que a equipe de BotW usou um protótipo 2D, no estilo do Zelda original, para testar as interações. **[snippet]** — [Zelda Universe](https://zeldauniverse.net/2017/03/09/zelda-team-discusses-breath-of-the-wilds-development-and-2d-zelda-prototype-at-gdc/)
- **TotK (GDC 2024, "Tunes of the Kingdom")**, com Takahiro Takayama (física), Dohta e Junya Osada:
  - Choques entre objetos **não físicos** e o Ultrahand "caused daily problems all over the land of Hyrule".
  - A solução foi **eliminar todos os itens não físicos**; portões, por exemplo, viraram objetos físicos.
  - A meta era "an even higher level of freedom".
  - Takayama descreve o desenvolvimento como caótico: "I know! We'll deal with it later!".
  
  **[snippet]** — [Shacknews recap](https://shacknews.com/article/139210/zelda-totk-gdc-2024-panel-recap); [GamesRadar](https://gamesradar.com/games/the-legend-of-zelda/zelda-dev-says-the-true-menace-of-tears-of-the-kingdom-wasnt-ganondorf-but-the-programming-that-would-have-let-players-destroy-the-world); [GDC Vault](https://www.gdcvault.com/play/1034667/Tunes-of-the-Kingdom-Evolving)
- **Immersive sim (painel GDC 2017 com Harvey Smith, Warren Spector, Ricardo Bare, Tom Francis e Steve Gaynor):**
  - Doug Church observou que os jogadores contam suas experiências de D&D como se tivessem acontecido com eles.
  - Os jogadores acham exploits que são "a legitimate combination of systemic interactions" não previstas.
  - Smith: dá para fazer immersive sim em qualquer escala, mas equipes pequenas perdem alcance e profundidade de sistema.
  
  **[snippet]** — [PC Gamer](https://pcgamer.com/the-designers-of-dishonored-bioshock-2-and-deus-ex-swap-stories-about-making-pcs-most-complex-games); [PC Gamer, Smith sobre escala](https://www.pcgamer.com/games/sim/dishonored-director-harvey-smith-thinks-theres-still-room-for-big-budget-immersive-sims-when-it-really-comes-together-and-it-has-the-budget-behind-it-and-the-team-you-end-up-with-deus-ex-or-dishonored/)
- Burgun: um jogo determinístico "multiplica" complexidade ao manter os eventos causalmente ligados, enquanto o não determinístico apenas "adiciona". O argumento sustenta a ideia de que emergência legível exige causalidade rastreável. **[primária lida, HISTÓRICO]** — [Burgun 2014](https://www.gamedeveloper.com/design/randomness-and-game-design)
- **Left 4 Dead, "Structured Unpredictability":** a imprevisibilidade não é "purely random, nor deterministically uniform". Ela vem da sobreposição de funções de população com frequências diferentes:
  - errantes: frequência alta;
  - mobs de 20 a 30 infectados: média, em intervalos aleatórios de 90 a 180 s no Normal;
  - especiais: média;
  - chefes: baixa;
  - caches de armas: baixa.
  
  **[primária lida, slides de Michael Booth, Valve 2009, HISTÓRICO]** — [Booth, "The AI Systems of Left 4 Dead"](https://cdn.fastly.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf)

### Inferences
- **Receita de prototipagem de emergência sem caos** (síntese minha, apoiada nas fontes):
  1. Defina **poucos estados e poucos elementos**, num modelo elemento × material. Monte uma **matriz de interações** em planilha antes de programar e marque cada célula como "faz algo / não faz / proibido".
  2. Prototipe em 2D ou em greybox, como fez BotW, para testar a matriz sem custo de arte.
  3. **Universalidade:** toda entidade passa pelo sistema. Exceções "não físicas" geram bugs e quebram a expectativa, como mostra a lição de TotK.
  4. **Guardrails:** limite a propagação (fogo com tempo de queima e raio máximo), defina estados terminais e use orçamento de entidades e de física.
  5. Tenha uma **lista de exploits aceitos e não aceitos**. Se o exploit é consistente com as regras e não quebra progressão ou economia, trate-o como feature.
  6. Use **telemetria de interações**: conte quais pares da matriz os jogadores realmente usam. Células nunca usadas indicam falta de legibilidade ou de motivo para usá-las.
- **Contextos e sensação:**
  - **Open world/sandbox:** busca-se "minha solução". Quebra com soluções únicas impostas ou com sistemas inconsistentes.
  - **Immersive sim:** busca-se "o mundo reage a mim". Quebra com objeto que parece interativo e não é.
  - **Sobrevivência/crafting:** busca-se engenhosidade. Quebra com receita que não segue lógica.
  - **Party/física multiplayer:** busca-se caos divertido. Aqui o caos **é** o objetivo, mas precisa de rodadas curtas e reset rápido.
  - **Competitivo:** a emergência precisa de limites rígidos, porque um exploit sistêmico vira meta dominante.
  - **Público jovem:** poucas regras visuais e óbvias (fogo queima madeira, água apaga fogo) funcionam bem. Combinações profundas demais ficam invisíveis.
- **Falhas:** explosão combinatória sem QA; desempenho, com propagação descontrolada; perda de autoria, quando o jogador "quebra" a sequência; e emergência invisível, quando o sistema existe mas o jogador não percebe. Esta última pede sinalização clara e tutoriais ambientais.

### Gaps
- Não assisti às palestras de BotW 2017 nem de TotK 2024 (GDC Vault). As "três regras do motor de química" e a lista exata de elementos ficam sem confirmação primária.
- Não encontrei uma palestra de Harvey Smith ou da Arkane especificamente sobre "systemic level design" com conteúdo acessível. A página do Level Design Summit 2022 pede login.

---

## 2.11 Ritmo (pacing): tensão e alívio, curvas de interesse, sessão, medição

### Takeaway
O ritmo eficaz alterna **picos e vales**: combate constante cansa, inatividade longa entedia. O AI Director de Left 4 Dead é o caso mais bem documentado de ritmo **adaptativo e mensurável**, com intensidade por jogador e máquina de estados Build Up → Sustain Peak → Peak Fade → Relax. A "curva de interesse" de Schell (hook, subida com pausas, clímax; fractal) é a ferramenta de **planejamento**. Telemetria de sessão e retenção é a ferramenta de **verificação**.

### Cited Findings
- **Left 4 Dead, AI Director** [primária lida, slides de Booth 2009, HISTÓRICO] — [Booth, Valve](https://cdn.fastly.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf):
  - **Inspiração em Counter-Strike:** o ritmo é "spiky", com "periods of quiet tension punctuated by unpredictable moments of intense combat". "Constant, unchanging combat is fatiguing", e "Long periods of inactivity are boring".
  - **Intensidade por sobrevivente:**
    - sobe proporcionalmente ao dano tomado, ao ser incapacitado, ao ser puxado ou empurrado de borda, e quando um infectado próximo morre (inversamente proporcional à distância);
    - **decai a zero com o tempo**, mas **não decai enquanto há infectados engajando**;
    - o sistema usa o **máximo** dos 4 jogadores.
  - **Estados:**
    - **Build Up:** população de ameaça completa até a intensidade cruzar o limiar de pico.
    - **Sustain Peak:** mais **3 a 5 s** de população completa depois do pico.
    - **Peak Fade:** população mínima até a intensidade sair da faixa de pico; espera uma pausa natural na ação.
    - **Relax:** população mínima por **30 a 45 s** ou até o time avançar o bastante rumo ao safe room.
  - **Regra:** chefes **não** são afetados pelo ritmo adaptativo, porque mexer neles alteraria demais o ritmo e eles já servem para variá-lo.
- O wiki da Valve expõe parâmetros ajustáveis do Director (por exemplo `SustainPeakMinTime`, `SustainPeakMaxTime`, `RelaxMinInterval`, `RelaxMaxInterval` e a duração mínima de `BUILD_UP`). **[snippet]** — [Valve Developer Wiki, DirectorOptions](https://developer.valvesoftware.com/wiki/DirectorOptions)
- Limiares numéricos de stress (0,75/0,25) que aparecem em guias de terceiros **não foram confirmados** em fonte da Valve. Não usar. **[snippet]** — [Ofzen and Computing](https://www.ofzenandcomputing.com/ultimate-left-dead-legacy-guide/)
- **Schell, "Lens of the Interest Curve":**
  - Perguntas da lente: há um hook? O interesse sobe gradualmente, pontuado por períodos de descanso? Há um final grandioso, mais interessante que todo o resto?
  - Fatores de interesse: interesse inerente, "poetry of presentation" e proximidade psicológica.
  - As curvas são **fractais**: valem para a sessão, a fase e o encontro.
  - Correções sugeridas: inserir downtime entre picos e adicionar história, nova mecânica ou risco/recompensa.
  - O conceito está no cap. 17 de *The Art of Game Design*.
  
  **[snippet; o livro não foi lido]** — [Lens of the Interest Curve (gitbook)](https://gamefroot-developer.gitbooks.io/jesse-schell-the-art-of-game-design-lenses-1-to-1/content/061.html); [Routledge, cap. 17](https://www.taylorfrancis.com/chapters/mono/10.1201/b22101-16/experiences-judged-interest-curves-jesse-schell)
- Sid Meier: os jogadores querem progresso **constante** em vez de picos e vales **no progresso**, o que é diferente de intensidade. **[secundária lida, HISTÓRICO]** — [Game Developer](https://www.gamedeveloper.com/game-platforms/gdc-sid-meier-s-lessons-on-gamer-psychology)

### Inferences
- **Separar dois eixos** (síntese minha): a **intensidade** (ameaça, estresse) deve oscilar, como em L4D/CS. O **progresso** (sensação de avanço) deve ser contínuo, como diz Meier. Confundir os dois leva a "vales de progresso", que causam abandono.
- **Ferramentas de medição:**
  1. **Beat chart** (planejamento): linha do tempo por fase, com tipo de beat (combate, exploração, história, recompensa, descanso), duração-alvo e intensidade-alvo de 0 a 10.
  2. **Gráfico de intensidade previsto vs medido:** instrumente um proxy de intensidade parecido com o de L4D (dano tomado, inimigos próximos, morte de inimigos perto, recursos baixos) com decaimento. Plote por sessão e compare com a curva planejada.
  3. **Telemetria:** duração de sessão, ponto de saída (onde o jogador fecha o jogo), tempo entre picos e tempo em "relax". Saída concentrada logo depois de um pico sugere falta de gancho para o próximo ciclo; saída num vale longo sugere tédio.
- **Contextos e sensação:**
  - **Horror:** busca-se pavor com alívio. Vales longos com tensão ambiente e picos raros e fortes. Quebra com pico constante, que dessensibiliza.
  - **Co-op de ação:** busca-se adrenalina e respiro. Director adaptativo e safe rooms.
  - **Competitivo de rodada:** o ritmo vem da estrutura (rodada, economia). Quebra com partidas longas sem viradas.
  - **Roguelike:** micro-ciclo de sala e macro-ciclo de chefe. Quebra com o early-game repetitivo de cada run.
  - **Open world:** o jogador controla o ritmo; o design oferece "convites" de intensidade. Quebra com mapa sem densidade.
  - **Simulador/idle:** ritmo de "check-in", com loop curto de coleta e upgrade. Quebra com espera sem decisão.
  - **Party game:** minijogos curtos (segundos a poucos minutos) com placar entre eles como descanso.
  - **Público jovem:** ciclos curtos, recompensa logo e respiros sem punição.
- **Falhas:** curva plana (tudo médio); pico sem vale (fadiga); tutorial longo antes do primeiro pico, quando o hook chega tarde; clímax que não supera os picos anteriores.

### Gaps
- Não encontrei dados públicos atuais (2025–2026) de telemetria de ritmo com curvas reais de jogos comerciais. L4D (2009) segue como referência primária.
- O livro de Schell não foi lido diretamente; as perguntas da lente vêm de transcrição de terceiros.

---

## Camada Roblox (específico da plataforma, separado do núcleo)

### Takeaway
O Roblox **regula a aleatoriedade paga** de forma detalhada:
- odds numéricas antes da compra, somando exatamente 100%;
- odds atualizadas dinamicamente com pity e boosts;
- `PolicyService.ArePaidRandomItemsRestricted` com 6 tratamentos aceitos;
- proibição de trocar ou vender resultados.

A plataforma também proíbe urgência falsa e recomenda linguagem não apelativa com menores. As métricas oficiais de foco inicial são **D1** e **tempo médio de sessão**. A plataforma reporta horas totais, não duração de sessão por experiência.

### Cited Findings
- **Definição e abrangência:** qualquer resultado aleatório comprado com Robux, direta ou indiretamente (moeda in-game comprada com Robux). Categorias:
  - cápsula: roleta, ovo, baú;
  - aprimoramento: poção de duração aleatória, upgrade com chance de falha;
  - combinação: fundir ovos raros;
  - modificadores de probabilidade: luck boost, **pity systems**, drops aumentados, rate-up.
  
  **[primária lida]** — [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items.md)
- **Divulgação:**
  - Exibir **antes** do gasto "all possible outcomes and the actual numerical odds".
  - As porcentagens devem somar **exatamente 100%**. Pode haver arredondamento a 4 ou mais casas após o primeiro dígito não zero, com aviso.
  - Itens com a mesma odd podem ter um cabeçalho único.
  - Pop-up é permitido, mas o botão precisa de rótulo descritivo: um "(i)" isolado **não basta**.
  - Se um resultado só pode ser obtido uma vez, as odds restantes devem refletir a situação **daquele usuário**.
  - Itens que alteram odds precisam ser explicados numericamente antes da compra, e as odds devem ser atualizadas enquanto estão ativos.
  
  **[primária lida]** — [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items.md)
- **Usuários restritos** (`ArePaidRandomItemsRestricted == true`, via `PolicyService:GetPolicyInfoForPlayerAsync`). Tratamentos aceitos:
  1. caminho gratuito e ganhável, como ovos grátis em marcos;
  2. ordem fixa e divulgada;
  3. compra direta do resultado com preço pelo valor esperado (exemplo: caixa de 10 Robux com 5% de chance de espada rara → espada vendida por 200 Robux);
  4. remover ou ocultar;
  5. bloquear com mensagem;
  6. remover o usuário das áreas com o item.
  
  **[primária lida]** — [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items.md)
- **Troca:** se há itens aleatórios pagos, os usuários não podem trocar nem vender os resultados por Robux, dinheiro real ou qualquer coisa de valor. Com `IsPaidItemTradingAllowed`, a troca de itens pagos é controlada por usuário. **[primária lida + snippet]** — [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items.md)
- **Aleatoriedade gratuita:** recompensas aleatórias obtidas **sem** Robux nem moeda comprada (por exemplo, uma chave achada jogando) **não exigem** divulgação de odds. **[primária lida]** — [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items.md)
- **A página de API do PolicyService** mostra a assinatura `GetPolicyInfoForPlayerAsync(player): Dictionary` (yield) e exemplos com `pcall` que checam `ArePaidRandomItemsRestricted` e `IsEligibleToPurchaseCommerceProduct`. **Não** lista o esquema completo de campos. **[primária lida]** — [PolicyService API](https://create.roblox.com/docs/reference/engine/classes/PolicyService)
- **Monetização e ética** **[primária lida]** — [Monetization](https://create.roblox.com/docs/production/monetization.md):
  - "Users must never be misled, confused, or pressured into purchases in ways they did not intend".
  - Com menores, evitar "pushy or urgent messages": trocar "GET IT NOW" por "View Item", "LAST CHANCE, ACT NOW" por "See Price" e "BUY BEFORE IT'S GONE!" por "Open Shop".
  - Proibido desconto falso (sempre "em promoção") ou curto demais, escassez falsa e countdown impreciso ou que reinicia.
  - Mecânicas de **appointment/timers** que podem ser pagas para encurtar "are unpopular with Roblox users".
  - É obrigatório integrar o `PolicyService` para cumprir compliance.
- **Analytics de engajamento** **[primária lida]** — [Engagement analytics](https://create.roblox.com/docs/production/analytics/engagement.md):
  - "Average session time is the total time users spend in your game divided by the number of sessions", ligado à retenção.
  - Métrica "New User First Session Retention": quantos ainda jogam X minutos após o primeiro join.
  - Recomendações oficiais: diversão nos **primeiros 5 minutos**, entrar na ação rápido com instruções contextuais curtas e itens ou moeda iniciais, jogo em grupo, objetivos de curto, médio e longo prazo e sistema de progressão.
  - A página **não** traz números de benchmark.
- D1 e tempo médio de sessão são as métricas para focar primeiro. Os benchmarks de "experiências similares" são atualizados diariamente e **não** são sinal direto do algoritmo de descoberta. A Open Cloud expõe `AverageSessionLengthMinutes`. **[snippet]** — [Analytics get started](https://create.roblox.com/docs/production/analytics/get-started); [Metrics](https://create.roblox.com/docs/cloud/guides/analytics/metrics)
- **Dados de plataforma, Q3 2026:** DAU médio de cerca de **138 milhões** (−9% a/a; +12% t/t) e cerca de **34 bilhões de horas** engajadas (−15% a/a). O 10-Q define as horas como soma das durações de sessão. **[snippet]** — [10-Q Q3 2026 (SEC)](https://www.sec.gov/Archives/edgar/data/0001315098/000162828026068253/rblx-20260930.htm); [GamesBeat](https://gamesbeat.com/roblox-grows-revenues-in-q3-by-16-but-stock-falls-in-after-hours-trading/)
- Isso dá cerca de 34e9 h ÷ (138e6 DAU × 92 dias) ≈ **2,7 h por DAU por dia**, somando **todas** as experiências. **[cálculo próprio a partir de snippet; não é métrica reportada nem duração de sessão por jogo]**

### Inferences
- **Para a skill (específico do Roblox):**
  1. Qualquer ovo, roleta ou baú pago precisa de UI de odds pronta desde o protótipo, com soma de 100%, rótulo descritivo e atualização dinâmica com pity e boost.
  2. O fluxo de `PolicyService` precisa de fallback desenhado. O tratamento 3, compra direta pelo valor esperado, preserva a receita e é o mais limpo.
  3. Recompensa variável **gratuita** (ovos por marco, baús com chave) é livre de divulgação e é o melhor lugar para a "surpresa".
  4. Pity é permitido, mas entra no cálculo das odds exibidas.
- **Sessão:** a plataforma não divulga duração de sessão por experiência. Use o benchmark de "experiências similares" do dashboard e a métrica de retenção na primeira sessão para calibrar o ritmo dos primeiros 5 minutos.
- **Público:** a ênfase oficial em linguagem não apelativa com menores e em timers impopulares reforça as regras éticas de 2.7. Evite energia e espera paga como ritmo principal.

### Gaps
- **Datas de atualização conflitam.** Os fetches mostram "2026-12-04T23:21Z" em todas as páginas, o que provavelmente é carimbo de build e não de conteúdo. Um snippet de busca indicou 2026-10-15 para a página de itens aleatórios pagos. Revalidar antes de publicar.
- O esquema completo de campos de `GetPolicyInfoForPlayerAsync` não está na página de API lida. `IsPaidItemTradingAllowed` aparece só na página de política.
- As consequências por descumprimento não são descritas na página de política.
- Não encontrei benchmarks numéricos públicos de D1 ou de duração de sessão por gênero no Roblox (só dentro do dashboard do criador).
- Os números do Q3 2026 vêm de snippets, inclusive do 10-Q. Não abri o documento da SEC.
