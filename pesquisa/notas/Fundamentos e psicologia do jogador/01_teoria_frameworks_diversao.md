# Teoria do jogo, frameworks de design, tipos de diversão, história e análise crítica (subtópicos 1.1, 1.2, 1.5, 1.7, 1.8)

Pesquisa feita em 2026-12-04. Legenda de acesso usada em cada item:
- **[P-lida]** fonte primária lida diretamente (texto completo extraído do PDF/página).
- **[P-extraída]** fonte primária lida por ferramenta de extração que devolve um resumo da página (conteúdo vem da página, mas a redação é de um resumidor automático; citações literais curtas são confiáveis, nuances podem ter se perdido).
- **[resumo]** só o abstract/registro bibliográfico.
- **[secundária]** comentário de terceiros sobre a fonte original.
- **[snippet]** só trecho de resultado de busca; NÃO tratar como fato confirmado.
- **[histórico]** material antigo (anterior a ~2015), útil como fundação mas não como estado atual.

Núcleo agnóstico de engine primeiro; a camada Roblox fica isolada na última seção, marcada como **[ROBLOX]**.

---

## 1.1 Definições de jogo, círculo mágico, ludologia vs narratologia, game studies: o que muda decisões de design e o que é só debate acadêmico

### Takeaway
Das ideias de game studies, só duas mudam decisões práticas com frequência: (a) o círculo mágico entendido como "contexto onde o jogo gera significados novos, mas que vaza para a vida real" (útil para pensar onboarding, regras sociais, trapaça, pressão social e monetização); e (b) a dissolução do falso dilema ludologia vs narratologia (narrativa e mecânica precisam ser projetadas juntas, desde o início). A disputa sobre se o círculo mágico "existe de verdade" e sobre a "vitória" de um lado no debate ludologia/narratologia é, em grande parte, debate acadêmico sem consequência para o designer.

### Cited Findings
- **Círculo mágico, definição de quem cunhou o uso moderno:** Zimmerman define o círculo mágico como "a ideia de que existe uma fronteira entre um jogo e o mundo fora do jogo"; ele e Frank Lantz já usavam o termo em aulas antes de *Rules of Play*; em 1999 definiram como "the artificial context of a game... the shared space of play created by its rules". [P-lida, ensaio de 2012] — [Zimmerman, "Jerked Around by the Magic Circle" (2012)](https://www.ericzimmerman.com/assets/pdfs/MCJ_Zimmerman.pdf)
- Zimmerman admite que ele e Katie Salen "mais ou menos inventaram o conceito", remixando Huizinga e Caillois e reenquadrando-o em termos de semiótica e design; Huizinga não sustenta separação estrita entre jogo e vida e fecha *Homo Ludens* argumentando contra ela. [P-lida] — [Zimmerman 2012](https://www.ericzimmerman.com/assets/pdfs/MCJ_Zimmerman.pdf)
- Versão útil para design, nas palavras dele: quando um jogo é jogado, surgem significados novos que misturam elementos intrínsecos ao jogo e elementos de fora; exemplo do xadrez: antes de jogar, as peças são decoração/assunto; depois de começar, passa a importar se a peça está no meio da casa, quem move, quando; relações sociais mudam (ficam mais adversariais, ou mais quietas). Amizade prévia afeta a partida, ou seja, o círculo não é fechado. [P-lida] — [Zimmerman 2012](https://www.ericzimmerman.com/assets/pdfs/MCJ_Zimmerman.pdf)
- Zimmerman: conceitos de design "derivam seu valor da utilidade para resolver problemas", não da precisão científica; o círculo pode ser pensado como aberto ou fechado conforme o uso. Ele também cita a pergunta de Richard Bartle a pesquisadores: "como sua pesquisa vai me ajudar a fazer um jogo melhor?". [P-lida] — [Zimmerman 2012](https://www.ericzimmerman.com/assets/pdfs/MCJ_Zimmerman.pdf)
- Crítica ao círculo mágico: Mia Consalvo, "There is No Magic Circle", *Games and Culture* 4(4), 2009, pp. 408-417. [resumo/registro bibliográfico via snippet; texto não lido] — [busca, citação em Germaine](https://escholarship.org/content/qt2rk4d9rb/qt2rk4d9rb.pdf)
- Jesper Juul propôs a metáfora alternativa do "puzzle piece" (peça de quebra-cabeça) numa keynote de 2008 (Philosophy of Computer Games), publicada no blog em 2009, para dar nuance ao debate. [snippet] — [Juul, blog](https://jesperjuul.net/ludologist/?p=580); [PDF](https://publishup.uni-potsdam.de/files/2554/digarec01_03.pdf)
- **Ludologia vs narratologia:** Frasca (DiGRA 2003) argumenta que o debate, como costuma ser descrito, "nunca aconteceu": ao cunhar "ludologia" seu objetivo era "mostrar como conceitos básicos de ludologia podiam ser usados junto com a narratologia". [snippet do abstract; paper não lido integralmente] [histórico] — [Frasca 2003, DiGRA DL](https://dl.digra.org/index.php/dl/article/view/64)
- Celia Pearce ("Theory Wars", DiGRA 2003) responde que o paper de Frasca, ao dizer que o debate é espúrio, ao mesmo tempo aprofunda a divisão. [snippet] [histórico] — [Pearce 2003](https://dl.digra.org/index.php/dl/article/download/232/232)
- Um artigo de 2023 (F1000Research) conclui que a oposição ludologia/narratologia é ilusória. [snippet] — [PMC9978239](https://pmc.ncbi.nlm.nih.gov/articles/PMC9978239)
- Do lado do praticante: Wolfgang Walk (2015) critica o MDA justamente por não ter onde colocar estruturas de design narrativo e defende integrar narrative design "from day 1"; cita a "ludo-narrative disconnect" de Clint Hocking como problema quando história embutida e jogo não batem. [P-extraída] — [Walk, "From MDA to DDE", Game Developer, 2015](https://www.gamedeveloper.com/design/from-mda-to-dde)

### Inferences
- Regra prática derivada do círculo mágico: listar explicitamente o que **entra** no círculo vindo de fora (amizades, status do avatar, dinheiro real, reputação em Discord/YouTube) e o que **sai** dele (trocas, humilhação, compras). Esses vazamentos são onde surgem griefing, pressão social para gastar e "tilt" competitivo. Em plataformas sociais com avatar persistente entre jogos (como o Roblox), o círculo é especialmente poroso.
- O debate ludologia/narratologia não precisa ser resolvido pelo designer; a lição que fica é checar a **consonância** entre o que as regras recompensam e o que a ficção afirma (a dissonância de Hocking). É um teste concreto: "a mecânica dominante contradiz o tema?".
- "Definições de jogo" (Huizinga, Caillois, Suits, Juul, Salen & Zimmerman) raramente mudam uma decisão; servem para checar se o projeto tem objetivo, regras, conflito e resultado quantificável, ou se é deliberadamente um "brinquedo"/espaço social (o que muda o tipo de teste a fazer).

### Gaps
- Não li o texto de Consalvo 2009 nem o de Juul 2008 por inteiro; os argumentos estão só como registro/snippet.
- Não verifiquei nesta sessão as definições formais de jogo (Salen & Zimmerman, Juul "Classic Game Model", Suits "lusory attitude", Caillois agon/alea/mimicry/ilinx). São conhecidas, mas ficam sem citação verificada aqui; o redator não deve citá-las com detalhe sem conferir.
- Não encontrei evidência empírica de que adotar um desses conceitos acadêmicos melhore resultados de design; o valor declarado é heurístico (o próprio Zimmerman o diz).

---

## 1.2 MDA, DDE, tétrade elementar, lentes de Schell, "atomic design" (skill atoms), loops e arcos: aplicação, críticas e método prático

### Takeaway
Os frameworks são lentes complementares, não pipelines: MDA separa regras, comportamento em execução e resposta emocional e força o designer a raciocinar de trás para frente a partir da experiência; DDE corrige lacunas do MDA (interface, arte e narrativa dentro do "Design"; experiência sensorial/emocional/intelectual); skill atoms e loops/arcos são as ferramentas mais operacionais para diagnóstico (onde o jogador para de aprender, o que se repete e o que não). Nenhum deles é validado empiricamente como método; valem pela utilidade e devem terminar em playtest.

### Cited Findings
**MDA (Hunicke, LeBlanc, Zubek)** [P-lida] [histórico, 2004]
- Desenvolvido e ensinado no Game Design and Tuning Workshop da GDC, San Jose, 2001-2004. — [MDA paper](https://users.cs.northwestern.edu/~hunicke/MDA.pdf)
- Definições literais: Mechanics = "particular components of the game, at the level of data representation and algorithms"; Dynamics = "run-time behavior of the mechanics acting on player inputs and each others' outputs over time"; Aesthetics = "desirable emotional responses evoked in the player". — [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf)
- Perspectivas opostas: o designer vê M→D→A; o jogador vê A→D→M. Pensar no jogador "encoraja design guiado por experiência (em oposição a guiado por features)". Pequenas mudanças numa camada cascateiam nas outras. — [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf)
- "Games are more like artifacts than media": o conteúdo de um jogo é o seu comportamento. — [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf)
- Método embutido no paper: (1) definir metas estéticas com vocabulário preciso; (2) construir **modelos estéticos** (ex.: jogos competitivos precisam de adversários, todos querendo vencer, e feedback claro de quem está ganhando; se o jogador "sente que não pode vencer", o jogo perde interesse); (3) construir **modelos dinâmicos** (distribuição de 2d6 para prever tempo de volta no tabuleiro do Monopoly; ciclo de feedback positivo em que ricos punem pobres cada vez mais, matando tensão dramática e agência); (4) propor mecânicas (subsídio para quem está atrás, imposto para líderes, pressão de tempo); (5) **tuning** iterativo por playtest. Alerta do próprio paper: impostos com cálculo complexo podem destruir a sensação de investimento porque o jogador não consegue mais acompanhar o placar. — [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf)
- Exemplo de uso para escopo: o mesmo jogo de "babá/esconde-esconde" muda de mecânicas quando muda a estética-alvo e o público (3-7 anos: descoberta > desafio; 7-12: desafio + narrativa por fases + pressão de tempo; adulto/stealth: fantasia + desafio próximo de "submission", IA coordenada). — [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf)
- Inconsistência interna observável: a lista oficial tem 8 estéticas, mas o exemplo de Quake inclui "Competition", que não está na lista. [observação minha sobre P-lida] — [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf)

**Críticas ao MDA e DDE**
- Walk (2015): "90% das 'mecânicas' do MDA não são mecânicas" (código, regras, mundo, estilo, interface no mesmo saco); estilo gráfico é estética mas também é controlado pelo designer; "aesthetics" é termo ambíguo; não há lugar para narrativa; a sequência M→D→A sugere linha do tempo, mas tudo acontece ao mesmo tempo; falta o conceito de conflito/antagonismo. [P-extraída] — [Walk 2015](https://www.gamedeveloper.com/design/from-mda-to-dde)
- Estrutura DDE: **Design** (o que o time controla) = Blueprint (conceito de mundo, regras, estilos de narrativa/personagem/arte/som), Mechanics (código que o jogador não vê: arquitetura, I/O, implementação de regras), Interface (tudo que comunica o jogo: gráficos, som, cutscenes, texto, feedback); **Dynamics** (comportamento em execução, controle só indireto); **Experience** em três jornadas: sentidos, emocional ("cerebellum"), intelectual ("cerebrum": desafios e decisões). Conceito de "player-subject" (avatar mental que decide pelo jogador, via Miguel Sicart) e do sistema como antagonista, "a worthy opponent". Walk não prescreve método formal e declara o framework inacabado. [P-extraída] — [Walk 2015](https://www.gamedeveloper.com/design/from-mda-to-dde)
- Capítulo acadêmico: Walk, Görlich & Barrett, "Design, Dynamics, Experience (DDE): An Advancement of the MDA Framework for Game Design", em *Game Dynamics* (Springer, 2017). O abstract diz que MDA é "provavelmente a abordagem mais aceita e praticada", que foi criticado por várias fraquezas e que outros frameworks propostos não ganharam apoio suficiente para substituí-lo. [resumo/snippet] — [Springer](https://link.springer.com/10.1007/978-3-319-53088-8_3)
- Atenção: uma fonte secundária atribui o DDE a "Walk, Göbel & Effelsberg"; o registro da Springer credita Walk, Görlich e Barrett. Usar o DOI 10.1007/978-3-319-53088-8_3. [snippet, conflito anotado] — [Springer](https://link.springer.com/10.1007/978-3-319-53088-8_3)
- Revisão acadêmica de MDA e tétrade com limitações e sugestão de avaliações empíricas: artigo de 2015 no *Computer Games Journal* (DOI 10.1007/s40869-015-0007-7). [snippet; não lido] — [unpaywall](https://unpaywall.org/10.1007%2Fs40869-015-0007-7)

**Tétrade elementar e lentes (Schell)**
- Tétrade = mecânicas, história, estética, tecnologia; interdependentes; estética tem a relação mais direta com a experiência; tecnologia é a menos visível e limita o possível. 3ª edição: Schell, *The Art of Game Design: A Book of Lenses*, CRC Press, 2019. [secundária/snippet; livro não lido nesta sessão] — [Wikipedia, Elemental tetrad](https://en.wikipedia.org/wiki/Elemental_tetrad); [palestra Schell GDC09 (slides)](https://web.cs.wpi.edu/~rich/courses/imgd4000-d09/lectures/schell-GDC09.pdf)
- Observação: na tétrade, "estética" = aparência/som/sensação, enquanto no MDA "aesthetics" = resposta emocional. Mesma palavra, conceitos diferentes (o mesmo atrito que Walk aponta). [inferência sobre fontes acima]

**Skill atoms / "química do game design" (Daniel Cook)** [P-extraída] [histórico, 2007]
- Skill atom = loop de aquisição de UMA habilidade: Ação → Simulação (estado muda) → Feedback (visual, sonoro ou tátil) → Modelagem (jogador atualiza o modelo mental; progresso dá prazer, maestria dá um pico maior). — [Cook, "The Chemistry of Game Design", 2007](https://www.gamedeveloper.com/design/the-chemistry-of-game-design)
- Skill chain = grafo dirigido de átomos; segundo Cook, notação capaz de modelar "praticamente qualquer jogo"; jogadores só conseguem prever valor uns dois átomos à frente. — [Cook 2007](https://www.gamedeveloper.com/design/the-chemistry-of-game-design)
- Diagnósticos: **burnout** (domina a habilidade mas não há uso interessante para ela; cedo na cadeia, corta grandes pedaços da experiência; tarde, faz habilidades anteriores atrofiarem), **blockage** (falta habilidade prévia ou não domina átomo inicial), **tédio por pré-maestria** (jogador já sabe o que o tutorial ensina). Instrumentar estados de cada átomo (dominado, ativo, queimado) em playtest. — [Cook 2007](https://www.gamedeveloper.com/design/the-chemistry-of-game-design)

**Loops e arcos (Daniel Cook)** [P-extraída] [2012]
- Loop: modelo mental → ação → sistema → feedback → atualiza modelo; fractal, em vários níveis; entrega valor "através do ato de ser exercitado". Arco: "a broken loop you exit immediately"; entrega carga pré-processada, valor despenca após uma exposição. — [Cook, "Loops and Arcs", Lost Garden, 2012](https://lostgarden.com/2012/04/30/loops-and-arcs/)
- Teste prático: "o que se repete e o que não se repete?". Exercício: remover os arcos (puzzles, missões, narrativa não funcional) e ver se os loops restantes ainda formam um jogo jogável. Sequências de arcos dão retenção, mas criam risco de "content treadmill". Cook relaciona modelo de negócio e forma: varejo favoreceu arcos; compras in-app favorecem jogos de loops e vida longa. — [Cook 2012](https://lostgarden.com/2012/04/30/loops-and-arcs/)

### Inferences
**Método prático sugerido (síntese das fontes acima, para a skill):**
1. **Escrever a experiência-alvo primeiro** em 2-4 termos do vocabulário MDA (ou dos 4 Keys), com proporção (ex.: "Challenge > Fellowship > Expression"). Se precisar falar de som/arte/texto, usar a camada Interface do DDE em vez de enfiar em "mecânica".
2. **Modelo estético**: para cada termo, listar as condições necessárias (como o MDA faz para "competição": adversários, desejo de vencer, feedback claro de quem lidera, sensação de que ainda dá para virar).
3. **Modelo dinâmico**: identificar loops de feedback positivo/negativo, distribuições de probabilidade, tempo de sessão previsto; perguntar "que comportamento emergente estas regras produzem?" (camping, sniping, bluffing são exemplos do próprio paper).
4. **Mapear loops e arcos** (Cook 2012) e a **cadeia de skill atoms** (Cook 2007); marcar onde há risco de burnout/blockage.
5. **Escolher mecânicas** que mudem a dinâmica-problema e checar efeitos em cascata.
6. **Verificar com playtest**: observar dinâmicas reais vs previstas; usar o vocabulário para registrar defeitos ("perde-se tensão porque o líder fica inalcançável").
- Na análise de um jogo pronto, inverter a ordem (A→D→M, a perspectiva do jogador): relatar a sensação, achar a dinâmica que a causa, e só então a mecânica.
- Onde os frameworks falham: (a) não preveem quantidades (só nomeiam); (b) o vocabulário de 8 estéticas é taxonomia de autor, não medida; (c) MDA ignora contexto social externo, monetização e plataforma (pontos em que o círculo mágico vaza); (d) não tratam narrativa nem conflito (crítica de Walk); (e) tendem a virar checklist pós-fato ("este jogo tem Fantasy e Discovery") sem poder explicativo, a forma mais comum de análise rasa.

### Gaps
- Não acessei o livro de Schell; número exato de lentes por edição (é conhecido que passa de 100) e o texto das lentes não foram verificados nesta sessão.
- "Atomic design" no sentido de Brad Frost (UI) não foi pesquisado; interpretei "atomic design for games" como skill atoms de Cook. Se a intenção era outra (ex.: "game design atoms"/"verbs" de outros autores), falta pesquisa.
- Não li o capítulo Springer do DDE nem o artigo do *Computer Games Journal* de 2015; as críticas acadêmicas formais ao MDA estão só como abstract/snippet.
- Não encontrei estudo empírico comparando a eficácia de MDA vs DDE vs tétrade no processo de design.
- A venue formal de publicação do paper MDA (comumente citada como workshop da AAAI 2004) não foi confirmada no texto extraído.

---

## 1.5 8 tipos de diversão (MDA), 4 Keys 2 Fun (Lazzaro), teoria da diversão (Koster): evidência, uso e limites

### Takeaway
Das três, só os 4 Keys têm base empírica (qualitativa, pequena, de 2004, feita por consultoria); os 8 tipos de diversão do MDA são uma taxonomia de praticantes sem estudo por trás; a teoria de Koster é um argumento de autor baseado em analogia com aprendizagem/reconhecimento de padrões que o próprio autor relativizou. Todas são úteis como vocabulário para metas e diagnóstico, nenhuma serve como medida ou previsão.

### Cited Findings
**8 tipos de diversão (MDA)** [P-lida] [histórico]
- Lista: Sensation (prazer sensorial), Fantasy (faz-de-conta), Narrative (drama), Challenge (percurso de obstáculos), Fellowship (moldura social), Discovery (território inexplorado), Expression (autodescoberta), Submission (passatempo). O paper diz que a taxonomia "inclui mas não se limita a" esses termos e que não existe "Grand Unified Theory" ou fórmula da diversão. — [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf)
- Mapeamentos do paper: Charades = Fellowship, Expression, Challenge; Quake = Challenge, Sensation, Competition, Fantasy; The Sims = Discovery, Fantasy, Expression, Narrative; Final Fantasy = Fantasy, Narrative, Expression, Discovery, Challenge, Submission. Cada jogo persegue várias estéticas em graus diferentes, o que ajuda a explicar por que agradam a jogadores diferentes, ou ao mesmo jogador em momentos diferentes. — [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf)
- Dinâmicas que geram cada estética, segundo o paper: Challenge ← pressão de tempo, jogo do oponente; Fellowship ← informação compartilhada só entre membros do time, objetivos difíceis de alcançar sozinho; Expression ← sistemas de comprar/construir/ganhar itens, editar níveis/mundos, criar personagens únicos; tensão dramática ← dinâmicas de tensão crescente, liberação e desfecho. — [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf)

**4 Keys 2 Fun (Lazzaro, XEODesign)** [P-lida] [histórico, 2004, versão 2.01 de 2005]
- Método: estudo de campo com 30 adultos (15 hardcore, 15 casual) jogando seus jogos favoritos por 90-120 min onde normalmente jogam, mais 15 não jogadores entrevistados; Contextual Inquiry + método próprio; 45 h de vídeo, questionário, pistas emocionais verbais e não verbais; mais de 2.000 observações agrupadas por afinidade em ~12 modelos. — [Lazzaro 2004, "Why We Play Games"](https://killscreen.com/content/files/xeodesign_whyweplaygames.pdf)
- Limite declarado pela própria autora: está "além da metodologia e escopo deste estudo produzir resultados estatisticamente significativos" ou relações causais. — [Lazzaro 2004](https://killscreen.com/content/files/xeodesign_whyweplaygames.pdf)
- As 4 chaves (nomes de 2004): **Hard Fun** (desafio, estratégia, puzzles; emoções Frustração e Fiero; gostam de "ver quão bom eu sou", vários objetivos, estratégia > sorte); **Easy Fun** (atenção mantida por ambiguidade, incompletude e detalhe; curiosidade, Wonder, Awe, Mystery; repetição e ritmo podem ser hipnóticos); **Altered States** (mudança do estado interno, "games as therapy"; Excitement e Relief; "limpar a mente limpando uma fase"); **The People Factor** (competição, cooperação, performance, espetáculo; Amusement, Schadenfreude, Naches; "são as pessoas que viciam, não o jogo"; "não jogo, mas é divertido assistir"). — [Lazzaro 2004](https://killscreen.com/content/files/xeodesign_whyweplaygames.pdf)
- Versão posterior (capítulo em *Game Usability*, 2008) renomeia a terceira chave como **Serious Fun** (mudar estado interno ou fazer trabalho real) e a quarta como **People Fun**. [snippet; capítulo não lido] — [Game Usability 2008 cap. 20](https://edisciplinas.usp.br/pluginfile.php/7739573/mod_resource/content/1/Game_Usability_2008_cap20_Nicole_Lazzaro.pdf)
- Alegação de mercado: análise da autora de best-sellers (Bejeweled, Halo, GTA, EverQuest, Mario Kart Double Dash) indica que eles geram emoção em pelo menos três das quatro chaves. É afirmação analítica da autora, não teste estatístico. — [Lazzaro 2004](https://killscreen.com/content/files/xeodesign_whyweplaygames.pdf)
- Achado de destaque: jogadores em grupo emocionam-se com mais frequência e intensidade que sozinhos; o grupo adiciona comportamentos, rituais e emoções. — [Lazzaro 2004](https://killscreen.com/content/files/xeodesign_whyweplaygames.pdf)
- Tabela de gatilhos emocionais útil para design: Fiero ("triunfo pessoal sobre adversidade", jogadores levantam os braços; exige esforço), Schadenfreude (deleite com o azar de um rival, sobretudo rival de longo prazo), Naches/Kvell (orgulho por conquista de um pupilo), Wonder (improbabilidade sem sair do possível), Surprise (mudança súbita, emoção mais breve, vira medo ou alívio após interpretação), Fear (ameaça de dano, objeto vindo rápido, perda súbita de apoio). — [Lazzaro 2004](https://killscreen.com/content/files/xeodesign_whyweplaygames.pdf)
- Amostra de jogos observados é de 2003-2004 (Halo, Counter-Strike, Mario Kart, Tetris, Civilization II, EverQuest, Dark Age of Camelot etc.); não há mobile moderno, F2P, live service nem plataformas UGC. — [Lazzaro 2004](https://killscreen.com/content/files/xeodesign_whyweplaygames.pdf)

**Teoria da diversão (Koster)**
- Ideia central: humanos como máquinas de reconhecer padrões; jogos são puzzles sobre aprender padrões; quando dominamos um padrão, tendemos a ficar entediados. [snippet dos slides do keynote de 2003] [histórico] — [Koster, Austin Game Conference 2003 keynote (PDF)](https://www.raphkoster.com/wp-content/uploads/2026/07/Austin-Game-Conference-2003-Keynote-Theory-of-Fun.pdf); [theoryoffun.pdf](https://www.raphkoster.com/gaming/atof/theoryoffun.pdf)
- Dez anos depois (Game Developer, 9/out/2012): Koster mantém que diversão vem de aprendizagem e liga isso à dopamina; diz que a ciência da década "validou" a ideia; separa diversão de deleite, flow e prazer; reconhece que muitos odeiam reduzir tudo a algo "tão mecânico" e que a matemática "tem problemas reais para expressar um monte de coisas"; sugere tentativamente trocar "aprender" por "ser curioso sobre a vida"; põe fora do escopo outras razões para jogar (meditação, exploração de história, conforto, torneios competitivos), que considera válidas. [P-extraída] — [Game Developer 2012](https://www.gamedeveloper.com/design/raph-koster-s-theory-of-fun-ten-years-on)
- Não encontrei nesta sessão a citação literal "fun is just another word for learning"; não usar como citação. [snippet negativo] — [busca](https://www.gamedev.net/blogs/entry/437313-a-theory-of-fun-by-raph-koster)

### Inferences
- **Como usar na prática:** escolher 2-3 estéticas/chaves dominantes e 1-2 secundárias e escrevê-las como pilares de experiência; para cada uma, listar dinâmicas geradoras (tabela do MDA) e gatilhos emocionais (tabela de Lazzaro); no playtest, procurar **sinais observáveis** (Fiero = braços para cima/exclamação após esforço; Easy Fun = jogador para e examina sem objetivo; People Fun = conversa, provocação, espectadores).
- Koster e skill atoms (Cook) convergem: diversão de desafio acaba quando o padrão é dominado e não há uso novo para ele. Isso dá o teste mais útil da teoria: "o que o jogador ainda está aprendendo na hora 1, 5, 20?". Onde não há mais aprendizado, a retenção depende de outra chave (People, Altered States/Submission, Expression).
- Limite comum: as três teorias foram formuladas sobre jogos de PC/console de 2000-2004 e sobre adultos; o público majoritariamente infantil/adolescente e social de plataformas como Roblox não foi estudado nessas fontes. A observação de Lazzaro sobre emoção mais intensa em grupo e a própria doc do Roblox sobre socialização (ver camada Roblox) apontam na mesma direção, mas é convergência, não prova.
- "Submission" (MDA) e "Altered States" (Lazzaro) cobrem o jogo de baixa exigência (idle, simuladores, cozy). Koster explicitamente deixa conforto e meditação fora da teoria dele; usar Koster sozinho para avaliar um jogo cozy ou um simulador incremental leva a diagnósticos errados ("não há aprendizado, logo é ruim").

### Gaps
- Não há replicação independente dos 4 Keys que eu tenha encontrado; não pesquisei estudos de validação psicométrica de taxonomias de diversão.
- Não li o livro de Koster (2004; edição de 10º aniversário em 2013) nem a versão de 2008 de Lazzaro integralmente.
- Não verifiquei dados neurocientíficos citados por Koster; a afirmação de "validação" é dele, não de uma revisão sistemática.
- Teorias de motivação (SDT, flow, Quantic Foundry) pertencem aos subtópicos 1.3/1.4 e não foram pesquisadas aqui.

---

## 1.7 História dos jogos: só o que serve ao designer (por que convenções existem, ciclos recorrentes, preservação)

### Takeaway
A lição de história mais útil para o designer é que convenções nascem de modelos de negócio e de restrições técnicas (fichas de arcade, aluguel, varejo, in-app), e mudam quando o modelo muda; e que crises de qualidade/curadoria geram controles de plataforma. A preservação é precária: a maioria dos jogos clássicos não está disponível, então a referência histórica muitas vezes precisa vir de gravações e documentação, não do jogo.

### Cited Findings
- **Fichas → dificuldade:** ensaios (opinião) argumentam que a dificuldade dos primeiros jogos estava ligada ao modelo coin-op (mais falhas = mais receita) e que o design doméstico herdou a expectativa de "dor e falha" como parte do jogo. [secundária, opinião] — [PopMatters, "Acceptable Levels of Pain"](https://popmatters.com/162161-acceptable-levels-of-pain-at-home-or-in-the-arcade-2495824051.html)
- Reimpressão na Game Developer, baseada em entrevistas com designers de coin-op (1996): em arcade, controles, objetivos, escolhas e razões de derrota devem ser simples e intuitivos já na primeira jogada; preferência por desafios físicos (coordenação olho-mão) sobre mentais. [snippet; artigo não lido] [histórico] — [Game Developer, "We can still learn a lot from coin-op game design"](https://gamedeveloper.com/design/we-can-still-learn-a-lot-from-coin-op-game-design)
- **Modelo de negócio → forma:** Cook (2012) afirma que o varejo favoreceu arcos (conteúdo de passagem única) e que compras in-app favorecem jogos de loops e vida longa; "o mercado e a cultura moldam enormemente a forma dos jogos que fazemos". [P-extraída] — [Cook 2012](https://lostgarden.com/2012/04/30/loops-and-arcs/)
- **Crise de 1983 → curadoria de plataforma:** o Museum of Play (The Strong) afirma que E.T. sozinho não causou a queda, apesar de ser culpado com frequência; fatores incluem excesso de consoles e jogos de baixa qualidade. [snippet] — [Museum of Play, "What video game crash?"](https://www.museumofplay.org/blog/what-video-game-crash/)
- O chip de bloqueio 10NES do NES foi criado em resposta ao crash de 1983, que foi em parte resultado de falta de controle de publicação e de qualidade; cartucho sem chip correspondente não roda; a Tengen (Atari Games) copiou o chip e lançou cartuchos não licenciados em 1988, foi processada. [secundária: Wikipedia; snippet] [histórico] — [Wikipedia, CIC (Nintendo)](https://en.wikipedia.org/wiki/CIC_(Nintendo))
- **Preservação:** estudo da Video Game History Foundation (julho de 2023, Phil Salvador, com a Information School da Universidade de Washington): 87% dos jogos clássicos lançados nos EUA (definidos como anteriores a 2010) estão fora de catálogo; amostra aleatória de 1.500 jogos da MobyGames; jogos anteriores a 1985 com só ~3% ainda à venda; dados válidos até 15/abr/2023. [snippet de várias fontes coerentes + página do VGHF; relatório não lido] — [VGHF, "87% Missing"](https://gamehistory.org/87percent/); [explicador](https://gamehistory.org/study-explainer); [Zenodo, relatório](https://zenodo.org/records/8161056)

### Inferences
- **Regra para a skill:** antes de copiar ou rejeitar uma convenção (vidas, continues, tutorial longo, timers de energia, recompensas diárias), perguntar qual restrição de negócio/tecnologia a criou e se ela ainda vale no projeto. Ex.: vidas limitadas faziam sentido para arrancar fichas; num jogo F2P social, o "custo da falha" é outro (perder o grupo, perder progresso de sessão).
- **Ciclo recorrente observável:** abertura de plataforma → enxurrada de conteúdo de baixa qualidade → perda de confiança → plataforma impõe curadoria/descoberta (seal, algoritmos, gêneros). A taxonomia de gêneros e a revisão de gênero do Roblox (ver camada Roblox) podem ser lidas como uma versão atual desse ciclo de curadoria, mas isso é inferência minha.
- Para análise de referências antigas, como 87% não estão à venda, usar gravações longas de gameplay, manuais e postmortems (com o cuidado de que vídeo não mostra input nem sensação de controle).

### Gaps
- Não encontrei, nesta sessão, uma fonte acadêmica sólida sobre "gerações" de consoles como periodização útil para designers; a divisão por gerações é sobretudo de marketing/hardware e não foi verificada.
- Movimentos (indie dos anos 2000, F2P/mobile, live service, UGC/plataformas) não foram pesquisados com fontes primárias; a dissertação de Clemens (UMN) sobre arcades 1971-1985 apareceu, mas só vi o sumário. — [Clemens, UMN](https://conservancy.umn.edu/bitstream/handle/11299/175401/Clemens_umn_0130E_16337.pdf)
- Um resultado de busca (encyclopedai.stavros.io) tinha referências aparentemente fabricadas e foi descartado.

---

## 1.8 Análise crítica, desconstrução e engenharia reversa de design: métodos concretos e como evitar análise rasa

### Takeaway
Os métodos que funcionam combinam (1) jogar de verdade e em vários níveis de engajamento, (2) separar contexto, visão geral e elementos formais, e (3) reconstruir causalidade experiência←dinâmica←mecânica com ferramentas de diagrama (loops/arcos, skill chains, ciclos de feedback). Análise rasa é a que rotula estéticas sem mostrar a dinâmica e a mecânica que as produzem, ou a que analisa só a primeira hora.

### Cited Findings
- Aarseth, "Playing Research: Methodological approaches to game analysis" (DAC 2003; Artnodes 2007): propõe diferentes "estratos de engajamento" que a análise pela jogabilidade permite, de jogo superficial/leve até jogo especialista e inovador (que inclui inventar regras novas). [secundária via snippet de artigo DiGRA] [histórico] — [DiGRA DL](https://dl.digra.org/index.php/dl/article/download/921/921)
- Consalvo & Dutton (Game Studies, 2006) observam que Aarseth recua de sugestões concretas; o ponto principal dele seria que pesquisadores precisam jogar os jogos; eles citam a tipologia de sete camadas de Konzack e propõem método próprio. [snippet] [histórico] — [Consalvo & Dutton, Game Studies 6(1)](https://gamestudies.org/0601/articles/consalvo_dutton)
- Van Vught & Glas (Transactions of DiGRA, 2018) revisitam Aarseth e deslocam o foco do jogo como objeto para o jogo como processo. [snippet] — [ToDiGRA](https://todigra.org/index.php/todigra/article/download/1767/1767)
- Fernández-Vara, *Introduction to Game Analysis* (Routledge; 1ª ed. 2014, edições posteriores, a 3ª acrescenta IA e streaming): três blocos de análise, contexto, visão geral do jogo (conteúdo e recepção) e elementos formais; estratégias vindas de análise textual. [resumo/descrição da editora] — [Routledge](https://www.routledge.com/Introduction-to-Game-Analysis/Fernandez-Vara/p/book/9781032318349)
- Existe uma proposta de protocolo de transparência para análise de jogos (DiGAP: game analysis, transparency, reporting, protocol). [snippet; não lido] — [ORBi Liège](https://orbi.uliege.be/handle/2268/290129)
- Ferramentas de engenharia reversa já citadas: modelos dinâmicos e ciclos de feedback (MDA, ex. Monopoly), loops vs arcos e o exercício de remover arcos (Cook 2012), skill chains com estados por átomo (Cook 2007). [P-lida/P-extraída] — [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf); [Cook 2012](https://lostgarden.com/2012/04/30/loops-and-arcs/); [Cook 2007](https://www.gamedeveloper.com/design/the-chemistry-of-game-design)
- Método de observação de Lazzaro como modelo de "diário de jogo": jogar no ambiente natural, gravar o que é dito e feito, anotar pistas emocionais verbais e não verbais, agrupar observações por afinidade. [P-lida] — [Lazzaro 2004](https://killscreen.com/content/files/xeodesign_whyweplaygames.pdf)

### Inferences
**Template de teardown proposto (síntese; cada passo apoiado nas fontes citadas):**
1. **Contexto** (Fernández-Vara): plataforma, modelo de negócio, público, ano, o que existia antes. Pergunta histórica: que restrição de negócio explica as convenções observadas? (seção 1.7)
2. **Diário de jogo** (Lazzaro/Aarseth): sessões cronometradas em pelo menos três estratos: primeira sessão como novato, jogo intermediário (várias horas/dias) e jogo de especialista ou observação de especialistas (vídeos, wikis, comunidade). Registrar a cada 5-10 min: o que fiz, o que senti, por quê quis continuar ou parar. Registrar momentos de Fiero, Wonder, tédio, frustração.
3. **Inventário de verbos e mecânicas**: ações disponíveis, recursos, regras, economia.
4. **Mapa de loops e arcos** (Cook 2012): loop de segundos, de sessão, de longo prazo; o que se repete e o que não; testar mentalmente "sem os arcos, sobra jogo?".
5. **Skill chain** (Cook 2007): que habilidades o jogo ensina, em que ordem, onde há risco de burnout/blockage.
6. **Modelos dinâmicos** (MDA): ciclos de feedback (rich-get-richer, catch-up), aleatoriedade, emergência (camping, trocas, griefing).
7. **Experiência** (MDA/4 Keys/DDE): estéticas dominantes, com evidência do diário, não por impressão.
8. **Cadeia causal**: para cada experiência relevante, escrever "Experiência X ← dinâmica Y ← mecânica Z (evidência: entrada do diário N)". Esta é a principal defesa contra análise rasa.
9. **Recepção/comunidade** (Fernández-Vara): o que jogadores e criadores fazem fora do jogo (círculo mágico vazando).
10. **Lições transferíveis**: princípios, nunca "copiar a feature"; para cada lição, dizer em que contexto ela não se aplicaria.

**Sinais de análise rasa (checklist):** só rótulos de estética sem cadeia causal; só a primeira hora; ignorar modelo de negócio e plataforma; confundir o que o jogador sente com o que o designer pretendia; tirar conclusão de uma única fonte (só vídeo, só reviews); "este jogo é viciante" sem identificar o loop e o reforço; tratar sucesso comercial como prova de que cada feature é boa (viés de sobrevivência).

**Verificação de uma análise:** (a) previsão: se a cadeia causal está certa, mudar a mecânica Z deve alterar a dinâmica Y; dá para testar num protótipo; (b) triangulação: diário próprio + observação de outro jogador (think-aloud) + dados públicos/comunidade; (c) contraexemplo: achar um jogo com a mesma mecânica e experiência diferente e explicar por quê.

### Gaps
- Não li Fernández-Vara, Aarseth nem Consalvo & Dutton por inteiro; perguntas específicas desses métodos não foram verificadas.
- Não encontrei templates públicos de teardown de estúdios (ex.: Deconstructor of Fun, GDC "game teardown") nesta sessão; o template acima é síntese minha a partir das fontes citadas, não um método publicado.
- Não pesquisei postmortems da Game Developer como corpus para validar se análises de design pré-lançamento previram problemas reais.

---

## Contextos: como as técnicas mudam por tipo de jogo (sentimento-alvo, técnicas, o que quebra, como testar)

### Takeaway
O mesmo conjunto de frameworks gera perguntas diferentes por contexto: num shooter competitivo a análise gira em torno de Challenge/Fiero e justiça percebida; num cozy, de Submission/Altered States/Expression e ausência de punição; num simulador incremental do Roblox, de loops de progressão, People Fun e prevenção de burnout. Tudo abaixo é inferência aplicada sobre as fontes citadas; os jogos são exemplos de análise, não modelos para copiar.

### Cited Findings
- Modelo estético de competição do MDA: adversários, todos querendo vencer, feedback claro de quem lidera; se o jogador sente que não pode vencer, o interesse cai; ciclos de rich-get-richer matam tensão. [P-lida] — [MDA](https://users.cs.northwestern.edu/~hunicke/MDA.pdf)
- Lazzaro: Hard Fun pede escolha de estratégias e equilíbrio entre dificuldade e habilidade; Mario Kart citado como exemplo de desafio que cobre novato e avançado ("se você não sabe dirigir, pelo menos pode jogar coisas"); Easy Fun vem de ambiguidade, detalhe e ritmo hipnótico; Altered States: "clearing my mind by clearing a level". [P-lida] — [Lazzaro 2004](https://killscreen.com/content/files/xeodesign_whyweplaygames.pdf)
- Koster separa diversão (aprendizado) de conforto e meditação, que ele trata como outras razões válidas para jogar. [P-extraída] — [Game Developer 2012](https://www.gamedeveloper.com/design/raph-koster-s-theory-of-fun-ten-years-on)
- Cook: loops entregam valor por repetição (maestria); arcos, por passagem única; risco de content treadmill. [P-extraída] — [Cook 2012](https://lostgarden.com/2012/04/30/loops-and-arcs/)
- [ROBLOX] Doc oficial descreve simulador como ações simples e repetitivas que geram progresso (clicar até maximizar e trocar por upgrade) e diz que, sem sistema de progressão, um jogo fica "repetitive, boring, and shallow". [P-extraída] — [Design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox); [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)

### Inferences
| Contexto | Sentimento-alvo (vocabulário MDA/Lazzaro) | Técnicas que produzem | O que quebra | Como testar |
|---|---|---|---|---|
| Shooter/arena competitivo (ex. de análise: Quake no MDA, Counter-Strike no estudo de Lazzaro) | Challenge, Competition, Sensation; Fiero, Schadenfreude | Feedback claro de placar; skill chain longa (mira, posição, economia); partidas curtas com chance de virada; leitura do adversário | Ciclo rich-get-richer sem freio; morte sem causa legível; burnout de habilidade sem novo uso; dinâmicas emergentes indesejadas (camping) | Diário + replays; contar viradas por partida; entrevista "por que você morreu?"; mapear skill atoms e quais atrofiam |
| Cozy / baixa pressão | Submission, Expression, Easy Fun, Altered States (relief) | Ausência de falha punitiva; ritmo e repetição; personalização; detalhe e descoberta leve | Introduzir pressão de tempo ou perda; aplicar a régua de Koster ("parou de aprender = ruim"); excesso de arcos que vira treadmill | Observar sinais de relaxamento e "só mais um dia"; perguntar como o jogador se sente depois da sessão (Altered States) |
| Simulador incremental / tycoon (Roblox) [ROBLOX parcial] | Submission + progressão visível; People Fun (exibir, trocar); Expression (pets, base) | Loop de minuto a minuto simples; progressão com números crescentes; desbloqueios em cadeia; espaço social compartilhado | Progressão que para (o doc diz que o jogo fica repetitivo); monetização que bloqueia jogar em grupo; burnout quando novos desbloqueios não mudam o verbo | Curva de tempo até cada desbloqueio; onde jogadores param (mapa de skill/progress atoms); observar crianças jogando, como o doc sugere |
| Obby / plataforma | Challenge, Fiero; Fellowship quando jogado em grupo | Checkpoints; curva de dificuldade; feedback imediato de falha | Falha por colisão injusta ou controle ruim (a mesma queixa histórica sobre ports de arcade); blockage em salto que exige habilidade não ensinada | Taxa de falha por obstáculo; pontos de abandono |
| Roleplay social (Roblox) [ROBLOX parcial] | Fantasy, Expression, Fellowship; People Factor | Ferramentas de expressão e espaços, não objetivos; regras sociais leves; avatar persistente | Mecânicas competitivas que punem quem só quer socializar; vazamentos do círculo mágico (griefing, assédio) | Observar conversas e cenas criadas; quanto tempo sem "objetivo" o jogador fica |
| Horror/sobrevivência assimétrica (ex. de análise: Piggy, citado pela Roblox) | Sensation, Fantasy; Fear, Surprise, Relief; Schadenfreude entre amigos | Ameaça legível; tensão-liberação (dinâmica dramática do MDA); papéis assimétricos | Susto previsível após a primeira vez (arco, não loop); ameaça sem contramedida | Observar reações (Lazzaro: medo, surpresa); medir repetição: o susto ainda funciona na 3ª partida? |

### Gaps
- Não encontrei estudos empíricos específicos de cozy games ou de simuladores Roblox que validem essas associações; a tabela é inferência aplicada.

---

## Camada Roblox [ROBLOX]: o que a documentação oficial diz sobre análise de design, gêneros e experiência do jogador

### Takeaway
A documentação oficial do Roblox oferece pouco sobre teoria de design, mas fixa três coisas que mudam a análise: (1) gêneros são definidos pelo core loop ou propósito principal, não pelo tema; (2) o público é majoritariamente mobile, sensível a atrito, e os mais novos preferem exploração/experimentação/socialização a competição; (3) jogo social é o principal motor de engajamento, e jogos solo têm mais dificuldade. O core loop oficial tem três camadas: interação minuto a minuto, conjunto de ações mais repetido e motor de progressão.

### Cited Findings
- **Core loop oficial:** "the central gameplay through which an entire game is built"; três seções: interação minuto a minuto, conjunto de ações mais repetido, motor de progressão ("Without a progression system, a game becomes repetitive, boring, and shallow"). Exemplo único: action RPG = Explorar → Lutar → Melhorar (árvore de upgrades). A página não dá passos de design ou teste. [P-extraída, acessada 2026-12-04] — [Creator Docs, Core loops](https://create.roblox.com/docs/production/game-design/core-loops)
- **Gêneros na página "Design for Roblox"** (categorias "não exclusivas", nomes "não fixos"): Action (Arsenal; ação single-player é rara e o gênero é menos popular no Roblox que em outras plataformas), Customization (Fashion Famous), Hide and Seek (Piggy), Obby (Tower of Hell), Roleplaying (Brookhaven; roleplay social imaginativo, não RPG de história), Simulator (Bee Swarm Simulator), Survival (Natural Disaster Survival), Tycoon (Lumber Tycoon 2). [P-extraída] — [Design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox)
- **Expectativas do jogador:** "turistas" pulam de jogo em jogo priorizando variedade; "locais" se concentram em poucos jogos e formam quase toda a base engajada; muitos locais começam como turistas. Usuários mais novos se interessam mais por exploração, experimentação e socialização; mais velhos investem mais em engajamento e monetização; "the most important thing is to make sure it is fun to play"; mais novos são menos sensíveis a fidelidade visual; jogos estranhos e inovadores podem ter sucesso mais que em outros lugares; influenciadores levam usuários a jogos novos. [P-extraída] — [Design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox)
- **Padrões de design:** colocar o usuário jogando rápido; tutoriais visuais ("Lengthy, detailed tutorials are liable to bore users"); seguir padrões do gênero reduz o que precisa ser explicado; UI compartilhada (ex.: slots de inventário embaixo); jogo de sucesso em outra plataforma não tem sucesso garantido no Roblox sem ajuste de contexto. [P-extraída] — [Design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox)
- **Social:** convites embutidos em mecânicas (parties, trading); usuários são "evergreen sources of content for each other"; "single-player games often find it harder to build and retain an audience on Roblox"; identidade de avatar comum entre jogos; monetização não deve bloquear jogo em grupo (não tornar servidores privados proibitivamente caros). [P-extraída] — [Design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox)
- **Dispositivos:** "Most users play Roblox on mobile devices, and the audience is sensitive to friction and load times"; UI mobile-first; mapear ações para gamepad/teclado; não conflitar com UI central (chat, lista de jogadores). [P-extraída] — [Design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox)
- **Método de análise sugerido pela própria Roblox:** "Watch kids playing Roblox if you want to understand what makes it work"; estudar normas do gênero e padrões dos jogos mais populares; considerar o contexto de streaming no design. [P-extraída] — [Design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox)
- **Taxonomia oficial de gêneros (publicação):** escolher o gênero que descreve "the primary purpose or core gameplay loop"; subgêneros detalham as mecânicas centrais; troca só a cada três meses; a Roblox pode revisar e mudar gêneros imprecisos, com apelação via suporte (uma vez). 17 gêneros: Action (Battlegrounds & Fighting, Music & Rhythm, Open World Action), Adventure (Exploration, Scavenger Hunt, Story), Education, Entertainment (Music & Audio, Showcase & Hub, Video), Obby & platformer (Classic Obby, Runner, Tower Obby), Party & casual (Childhood Game, Coloring & Drawing, Minigame, Quiz), Puzzle (Escape Room, Match & Merge, Word), RPG (Action RPG, Open World & Survival RPG, Turn-based RPG), Roleplay & avatar sim (Animal Sim, Dress Up, Life, Morph Roleplay, Pet Care), Shooter (Battle Royale, Deathmatch Shooter, PvE Shooter), Shopping (Avatar Shopping), Simulation (Idle, Incremental Simulator, Physics Sim, Sandbox, Tycoon, Vehicle Sim), Social, Sports & racing (Racing, Sports), Strategy (Board & Card Games, Tower Defense), Survival (1 vs All, Escape), Utility & other. [P-extraída, acessada 2026-12-04] — [Creator Docs, Experience genres](https://create.roblox.com/docs/production/publishing/experience-genres)
- Anúncio da taxonomia (DevForum, 2024): um gênero e um subgênero opcional por experiência; gêneros baseados no core loop, não em temas (horror é exemplo de tema que atravessa vários gêneros); Roblox explora "tags" para outras dimensões; limita o número de gêneros para que cada um represente parcela significativa das experiências. [snippet] — [DevForum, "Introducing Improved Genres and New Subgenres"](https://devforum.roblox.com/t/introducing-improved-genres-and-new-subgenres/3173148); [DevForum, "Now Live!"](https://devforum.roblox.com/t/now-live-update-your-genre-and-subgenre/3265896)
- Há um post oficial "Roblox Genre Insights" (julho de 2024) no newsroom. [snippet; não lido] — [Roblox Newsroom](https://about.roblox.com/newsroom/2024/07/roblox-genre-insights-what-will-you-create-next)

### Inferences
- A definição oficial de gênero "pelo core loop, não pelo tema" combina diretamente com MDA/loops: para classificar ou analisar um jogo Roblox, primeiro mapear o loop (minuto a minuto, ação mais repetida, progressão) e só depois falar de tema.
- O core loop oficial em três camadas é uma versão simplificada dos loops de Cook; não trata arcos, skill chains, nem ciclos de feedback. A skill deve complementá-lo com as ferramentas de 1.2.
- "Turistas vs locais" é uma forma Roblox-específica de "estratos de engajamento" (Aarseth): uma análise de jogo Roblox deve cobrir pelo menos a experiência de turista (primeiros minutos, mobile, sem tutorial longo) e a de local (semanas, social, progressão).
- A orientação de que monetização não deve bloquear grupos e de que jogo solo retém pior é consistente com o achado de Lazzaro sobre emoções mais intensas em grupo; isso sustenta dar peso alto a People Fun/Fellowship em projetos Roblox.
- As duas listas oficiais de gêneros (8 na página de design, 17 na de publicação) não batem; a de publicação é a usada nos Charts e deve ser a referência para classificação; a de design é mais antiga em espírito e serve como descrição de padrões.

### Gaps
- Não encontrei, na documentação lida, nada sobre MDA, tipos de diversão ou métodos formais de análise crítica; a Roblox não adota oficialmente nenhum desses frameworks.
- Não verifiquei a data da última atualização das páginas "Design for Roblox" e "Core loops"; partes (lista de 8 gêneros, exemplos como Lumber Tycoon 2) parecem anteriores à taxonomia de 2024.
- Não li o post "Roblox Genre Insights" nem dados oficiais de demografia/dispositivo com números; métricas de retenção e engajamento (Creator Analytics) pertencem a outros subtópicos.
