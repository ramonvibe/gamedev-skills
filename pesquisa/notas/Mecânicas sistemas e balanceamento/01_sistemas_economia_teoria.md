# Design de sistemas, economias de jogo e teoria dos jogos aplicada (subtópicos 1.9, 3.1, 3.2) com camada Roblox

Data de referência: 4 de dezembro de 2026. Pesquisa feita com WebSearch/WebFetch. O WebFetch devolve um resumo do conteúdo gerado por um modelo pequeno, não o texto bruto. Por isso, "primária lida" significa aqui a página oficial lida via extração automática. Números e frases citadas foram conferidos só nesse nível.

**Legenda do tipo de fonte e do acesso** (em cada afirmação):
- **[P-lida]**: fonte primária (documentação oficial, post do próprio desenvolvedor, relatório oficial) lida pelo fetch.
- **[S-lida]**: fonte secundária (imprensa, wiki da comunidade, blog de terceiros) lida pelo fetch.
- **[snippet]**: só trecho ou resumo de resultado de busca. Não deve ser promovido a fato; precisa de verificação.
- **[histórico]**: material antigo (antes de ~2020) ou regra que já não vale. Serve como lição de design, não como estado atual.
- **(Roblox)**: fato específico da plataforma Roblox. Todo o resto é núcleo agnóstico de engine.

---

## 1.9 Teoria dos jogos matemática aplicada ao design: Nash, dilemas, soma zero, estratégias dominantes, intransitividade (pedra-papel-tesoura) e detecção de estratégias degeneradas

### Takeaway
O designer usa a teoria dos jogos como ferramenta de auditoria. Primeiro modela as escolhas como uma matriz de payoff, depois procura estratégias dominantes (que indicam degeneração) e calcula o equilíbrio de Nash do mix. O alvo típico de "balanceado" num sistema intransitivo é um equilíbrio em que todas as opções são jogadas com probabilidade positiva, de preferência uniforme. O equilíbrio sempre existe; o difícil é que ele seja interessante.

### Cited Findings
- No livro *Game Balance* (Schreiber & Romero, Routledge) há um capítulo chamado "Intransitive Mechanics and Payoff Matrices" — [Routledge](https://www.routledge.com/Game-Balance/Schreiber-Romero/p/book/9781315156422) [snippet: só o índice; o método do capítulo não foi lido].
- Notas informais de um curso de Schreiber (2010) descrevem o método assim: mecânicas intransitivas são aquelas em que "não há uma única estratégia dominante, porque tudo pode ser vencido por outra coisa". Monta-se a matriz de payoff com r, p, s (probabilidades de o oponente jogar pedra, papel, tesoura), extraem-se 3 equações, cada uma igualada a 0, e "a melhor estratégia é a de maior payoff" — [bowling-bash.blogspot.com](https://bowling-bash.blogspot.com/2011/05/literature-game-balance-ch9.html) [snippet de notas de terceiros; histórico].
- Slides de balanceamento afirmam que qualquer jogo pode ser representado por uma matriz de payoff e que, no caso soma zero, "a soma deve ser 0: um jogador ganha, outro perde" — [SlideShare](https://www.slideshare.net/slideshow/game-development-game-balance-22808970/22808970) [snippet].
- Toda variante finita de pedra-papel-tesoura tem equilíbrio de Nash; o problema prático é encontrar um equilíbrio específico — [arXiv 2410.13560](https://arxiv.org/html/2410.13560v1) [snippet de resumo].
- Definição acadêmica de jogabilidade: um jogo RPS é "k-playable" se existe um equilíbrio de Nash em que cada objeto tem probabilidade positiva de ser jogado por k jogadores. É "balanceado" se existe um equilíbrio em que cada jogador joga uniformemente todas as estratégias, e "fortemente balanceado" se isso vale para todo equilíbrio — [arXiv 2511.00374](https://arxiv.org/html/2511.00374v1) [snippet].
- Önal & Bülbül (J. Universal Computer Science, 2025) modelam a escolha de unidades como jogo simétrico de soma zero e ajustam atributos computacionalmente até que a estratégia uniforme seja um equilíbrio de Nash aproximado. A ideia é reduzir patches repetidos de balanceamento — [DOAJ](https://doaj.org/article/3b46154a7ae848a98475c90b52240564); [JUCS](https://lib.jucs.org/article_preview.php?id=121185) [snippet/resumo].
- Ratings do tipo Elo assumem transitividade; existe literatura específica sobre Elo na presença de intransitividade — [arXiv 2412.14427](https://arxiv.org/pdf/2412.14427) [snippet, só título].
- Uso de teoria dos jogos em economia de jogo: o diário de dev de Path of Exile (2011) explica que o escambo funciona porque cada jogador valoriza os orbs de forma diferente. Uma troca é aceita quando atende uma necessidade imediata ou quando os itens têm valor "aproximadamente igual" e podem ser repassados — [PoE Dev Diary](https://pathofexile.com/forum/view-thread/55102) [P-lida; histórico, 2011].
- Caso de incentivo degenerado: Jay Wilson (ex-diretor de Diablo III) disse na GDC 2013 que as casas de leilão "really hurt the game" porque tornaram o dinheiro um motivador mais forte do que derrotar Diablo. Para o jogador, a estratégia ótima virou comprar no leilão em vez de jogar — [PC Gamer](https://www.pcgamer.com/au/diablo-3-auction-house-jay-wilson); [GamesRadar](https://gamesradar.com/diablo-iiis-auction-houses-hurt-game-ex-director-says) [snippet de secundária; histórico].

### Inferences
Matemática padrão, não tirada de uma fonte específica desta pesquisa:
- **Procedimento de auditoria de estratégias degeneradas:**
  1. Liste as opções do jogador (unidades, builds, rotas de farm, itens).
  2. Monte a matriz de payoff (vitória %, recurso/minuto ou dano/segundo contra cada contra-escolha).
  3. Elimine iterativamente as estratégias estritamente dominadas. Se sobrar uma só, o sistema é degenerado.
  4. Resolva o mix de equilíbrio. Para matriz soma zero simétrica 3x3, imponha que o payoff esperado de cada opção pura seja igual, com r+p+s=1.
  5. Se alguma opção tem peso 0 no equilíbrio, ela é "morta" e precisa de buff ou de nicho.
- **Matriz com custo:** em RPS ponderado (por exemplo, pedra vence tesoura por 2 e os outros pares por 1), o equilíbrio deixa de ser 1/3 cada. É assim que o designer usa custo ou recompensa assimétrica para empurrar a meta para uma distribuição alvo. A mesma técnica vale para preço de unidades em tower defense ou de cartas.
- **Dominância em economia:** uma rota de ganho (farm A vs. farm B) é degenerada se rende mais recurso/minuto com risco igual ou menor. A matriz "ação x recompensa/minuto x risco" é a versão econômica da matriz de payoff. É a base do teste "melhor rota de farm" descrito na seção de testes abaixo.
- **Dilema do prisioneiro em economias multijogador:** cooperar (não inundar o mercado, não fazer undercut) é ótimo para o grupo, mas trair é dominante para o indivíduo. Por isso preços de commodities sem custo de produção tendem ao piso. Antecipe isso com taxas de listagem, limites de compra ou sinks no ato de vender.
- **Soma zero vs. soma positiva:** PvP ranqueado é quase soma zero (ponto de um é perda do outro). Economias com faucets são soma positiva (a riqueza total cresce), o que gera inflação se os sinks não acompanharem (ver 3.1/3.2).

### Gaps
- Não li o capítulo de Schreiber & Romero nem a série "Game Balance Concepts" original; a URL tentada do curso deu 404. O método está descrito a partir de notas de terceiros.
- Não encontrei uma fonte primária de designer de jogo comercial (GDC) que mostre a matriz de payoff usada num jogo publicado. A ligação prática fica como inferência.
- Não achei material sobre teoria dos jogos aplicada especificamente a jogos Roblox.

---

## 3.1 Design de sistemas: recursos, fontes e sorvedouros (faucets/drains), loops de feedback, dependências, modelagem estilo Machinations (Dormans), diagramas de estoque e fluxo, simular antes de construir

### Takeaway
Modele a "economia interna" (Adams & Dormans) como grafo de nós: fontes, pools/estoques, conversores, trocadores, sorvedouros e gates. Ligue tudo por conexões de recurso e de estado. Identifique os loops de feedback positivo (motor, bola de neve) e negativo (fricção, estabilizador). Depois rode Monte Carlo (Machinations) ou uma planilha tick a tick antes de implementar. A pergunta central é sempre se a soma dos faucets menos a dos sinks por jogador, por hora, fica onde o design quer.

### Cited Findings
- Machinations foi criado por Joris Dormans para projetar, documentar, simular e testar a economia interna de um jogo; os diagramas destacam estruturas de feedback, que em grande parte determinam o comportamento dinâmico. O livro *Game Mechanics: Advanced Game Design* (Adams & Dormans) traz uma biblioteca de padrões no Apêndice B — [O'Reilly cap. 5](https://www.oreilly.com/library/view/game-mechanics-advanced/9780132946728/ch05.html); [capítulo-amostra Peachpit (PDF)](https://ptgmedia.pearsoncmg.com/imprint_downloads/peachpit/peachpit/samplechapters/0321820274/0321820274_gamemechanics_ch05section.pdf); [Game Developer, "Machinations"](https://gamedeveloper.com/design/the-designer-s-notebook-machinations-a-new-way-to-design-game-mechanics) [snippet; livro de 2012, conceitos ainda válidos].
- Padrões de "motor" (resumo de terceiros que reproduz figuras do livro) [snippet de resumo secundário; conferir no livro] — [Internal Economy Design Patterns](https://library-sigma-mauve.vercel.app/details/game-design/mechanics/Internal-Economy-Design-Patterns):
  - **Static Engine:** fonte de taxa fixa ou imprevisível; efeito previsível no balanço; dá menos controle ao jogador.
  - **Dynamic Engine:** a taxa de produção é movida por um loop de feedback; aumenta a dificuldade porque o loop precisa ser mantido.
  - **Converter Engine:** construir aumenta a saída do motor e cria um feedback positivo construtivo; mais etapas dão mais espaço de ajuste, mas tornam o loop mais difícil de manter. Um Static Engine fraco pode servir de fonte constante para resolver deadlocks.
  - **Static Friction:** contrapeso simples a um motor; favorece a estratégia de longo prazo; feedback indireto e lento.
- Nós da ferramenta Machinations atual (nomes oficiais da documentação): Sources, Pools, Drains (sinks), Converters & Traders, Gates, Trigger gates, Mixed gates, Sorting gates, Registers, Delays & Queues, End conditions. Conexões: Resource connections e State connections, mais Activators, Triggers e Labels/types/intervals. Simulação: Play modes, Trigger modes, "Monte Carlo forecasts", Charts e um indicador de precisão — [Machinations docs](https://machinations.io/docs/) [P-lida, só a lista de títulos].
- Na documentação de Monte Carlo do Machinations: o método se apoia na Lei dos Grandes Números. O usuário define a duração de cada Play e quantos Plays um Forecast executa. A aleatoriedade é mantida no modelo ("Machinations maintains randomness as part of the equation"). O exemplo de estimar π vai de 3,0377 com 1.000 lançamentos a 3,1360 com 3.000, ilustrando que é preciso rodar amostras suficientes antes de confiar — [Machinations: Monte Carlo](https://machinations.io/docs/the-monte-carlo-simulations) [P-lida].
- Modelo de Raph Koster (2004): "uma torneira de dinheiro entrando no jogo, uma grande pia onde o dinheiro circula e um conjunto de ralos por onde ele sai". A inflação ocorre quando os faucets despejam mais dinheiro ou itens negociáveis do que os sinks conseguem retirar — [Raph Koster, Astromech Stats](https://www.raphkoster.com/games/essays/astromech-stats-economy-stats/) [snippet; histórico, 2004].
- Koster sobre Ultima Online: "não havia nem de longe ralos suficientes" mesmo com decaimento de itens, e o acúmulo (hoarding) virou problema — [Raph Koster, The evolution of UO's economy](https://www.raphkoster.com/?p=16263) [snippet; histórico]. Análise fundadora: Zachary Booth Simpson, 1999, "The In-game Economics of Ultima Online" — [cópia arquivada (gwern)](https://gwern.net/doc/economics/mechanism-design/1999-04-07-simpson-theingameconomicsofultimaonline.html) [snippet; histórico].
- Respostas comuns de feedback negativo citadas por fontes secundárias: retornos decrescentes, taxas progressivas, custos escalonados, tetos e sinks explícitos de moeda — [resultado agregado de busca sobre mudflation; Game Developer, "The F-words of MMOs: Faucets"](https://gamedeveloper.com/design/the-f-words-of-mmos-faucets) [snippet].
- Incrementais/idle: Anthony Pecorella (Kongregate) propõe custos que crescem exponencialmente enquanto a produção cresce de forma linear ou polinomial. Exemplo de AdVenture Capitalist: Lemonade Stand com taxa 1,07, custo base 4, produção base 1,67/s; com 10 unidades, o próximo custo fica em ≈7,87. Outro exemplo da série usa custo 5 × 1,1^n — [Game Developer, "The Math of Idle Games, Part I"](https://gamedeveloper.com/design/the-math-of-idle-games-part-i); [Part II](https://www.gamedeveloper.com/game-platforms/the-math-of-idle-games-part-ii) [snippet; o blog original da Kongregate deu 404]. O fator 1,15 aparece em outro autor, não em Pecorella [snippet].

### Inferences
Fórmulas padrão de modelagem, deduzidas e não citadas:
- **Custo do n-ésimo item** (idle/tycoon): `custo(n) = base × r^n`.
- **Compra em lote de k unidades com n possuídas** (série geométrica): `base × r^n × (r^k − 1)/(r − 1)`.
- **Máximo que se pode comprar com dinheiro D:** `k = floor( log( D×(r−1)/(base×r^n) + 1 ) / log r )`.
- Com produção linear em n e custo exponencial, o tempo até a próxima compra cresce. Esse "muro" é o que motiva o prestígio/rebirth, que é feedback negativo com reset.
- **Balanço de estoque e fluxo por tick:** `Estoque(t+1) = Estoque(t) + Σ faucets(t) − Σ sinks(t)`.
- **Indicador mínimo de saúde por jogador ativo:** `delta_líquido/hora = (fontes − sorvedouros)/horas jogadas`.
  - Positivo e crescente: inflação.
  - Negativo: deflação/escassez.
  - Essa é a mesma métrica do painel de Economia do Roblox (ver seção Roblox).
- **Simular antes de construir, sem Machinations:** planilha com uma linha por minuto/sessão e colunas para cada pool, faucet (taxa × multiplicadores) e sink (preços × probabilidade de compra). Depois:
  - rode perfis de jogador (casual 20 min/dia, médio, "no-life", pagante);
  - adicione um bot "ótimo" que sempre escolhe a ação de maior retorno/minuto, que é o detector de estratégia dominante da seção 1.9;
  - em Monte Carlo (script Python/Luau offline), sorteie drops e rode milhares de sessões para ver a distribuição de tempo até o marco X (mediana e p90), não só a média.
- **Dependências:** desenhe o grafo de dependências (recurso A é insumo de B). Um nó com muitas arestas de entrada vira gargalo, e quem controla o gargalo controla o ritmo. Um nó sem sink fica com valor zero no longo prazo.
- **Feedback positivo** (rico fica mais rico) gera crescimento e "snowball": bom em idle, ruim em PvP. **Feedback negativo** (rubber-band, custos crescentes, taxas) gera estabilidade e justiça.

### Gaps
- Não li o texto completo do capítulo 5 nem do Apêndice B de Adams & Dormans; os padrões vêm de resumo de terceiros.
- Não li a tese de Dormans ("Engineering Emergence", 2012), que só apareceu como link de repositório sem conteúdo.
- As páginas individuais do Machinations sobre nós e modos de tempo (síncrono/assíncrono/turnos) não foram lidas.
- Os artigos de Pecorella foram vistos só em snippet; a fórmula de bulk-buy acima é dedução matemática, não citação dele.

---

## 3.2 Economia: moedas (soft/hard), inflação/deflação, lojas, trocas, sinks/faucets, economias jogador-a-jogador (EVE, Path of Exile, RuneScape GE), dinheiro real, bots e dupes

### Takeaway
Economias saudáveis medem continuamente oferta de moeda, velocidade, índices de preço e o balanço faucet/sink (modelo do EVE MER). Elas embutem sinks no próprio uso (PoE: a moeda é item consumível), limitam a vazão de mercados (RuneScape: buy limits contra bots) e evitam que o mercado substitua o loop central (Diablo III). Itens duplicados, bots e RMT são sobretudo problemas de integridade de dados e de incentivo, não de preço.

### Cited Findings
**Medição — EVE Online (CCP)**
- O Monthly Economic Report (MER) de março de 2026 (publicado em 14/04/2026 pelo "EVE Online Economic Council") cobre:
  - produção, mineração e destruição (valor e localização);
  - estatísticas regionais;
  - oferta de ISK com visão geral de sinks e faucets, histórico dos maiores faucets de commodities, maiores sinks/faucets e quebra por serviços;
  - money supply e money velocity;
  - índices de preço (CPI, índice de minerais, índices de produtor primário e secundário, índice de naves e módulos).
  
  Os dados brutos são distribuídos em zip. Manchetes do mês: "Total ISK Faucets increased by 17%" e "All indices continue to decline" — [EVE Online MER março 2026](https://www.eveonline.com/news/view/monthly-economic-report-march-2026) [P-lida; os valores das séries estão só nos gráficos].
- O MER de novembro de 2024 foi corrigido porque "o cálculo total de sinks e faucets estava errado" — [MER nov/2024](https://forums.eveonline.com/t/monthly-economic-report-november-2024/470982.md) [snippet]. Em 2021 a CCP ampliou as categorias do gráfico — [MER fev/2021](https://forums.eveonline.com/t/monthly-economic-report-february-2021/302188) [snippet].
- Comentário de jogador (não oficial): o "Active ISK delta" inclui ações de GM, como reversão de RMT e banimentos — [fórum EVE, jul/2019](https://forums.eveonline.com/t/monthly-economic-report-july-2019/185170.md) [snippet; opinião].

**Moeda como item com sink embutido — Path of Exile (GGG)**
- Diário de dev "Rethinking Gold as a Currency" (Chris, GGG, 07/02/2011) [P-lida; histórico, mas ainda define o desenho do jogo] — [PoE forum](https://pathofexile.com/forum/view-thread/55102):
  - Problemas do ouro: exige gastos obrigatórios contra inflação (reparo, revive, poções), um fardo especialmente para jogadores pobres; é fácil de farmar para venda ("gold farmers"); torna o progresso linear e previsível ("treadmill"); um preço comum em ouro faz o jogador se sentir lesado em trocas.
  - Critérios para moeda: homogeneidade, utilidade, escassez e manuseabilidade.
  - Cada orb tem uso de crafting. Como quem recebe geralmente consome o orb, "cada um age como seu próprio sink" — é o argumento central contra inflação.
  - O diário se opõe a item binding porque atrapalha o comércio.
  - As afirmações se baseiam em observação do alfa, não em dados quantitativos.
- Hoje, no endgame de PoE1, a maioria das transações exige Chaos Orbs — [PC Gamer](https://pcgamer.com/Path-of-exile-how-to-trade) [snippet]. **Conflito:** fontes divergem sobre se PoE2 tem ouro como moeda de vendedor — [VideoGamer](https://www.videogamer.com/?p=1126135) [snippet] vs. outras [snippet]. Não resolvido.

**Limites de vazão anti-bot — RuneScape / Old School RuneScape (Jagex)**
- O Grand Exchange tem buy limits por item a cada 4 horas para impedir que bens botados ou do mercado negro entrem na economia, já que muitas contas são banidas antes de usar os itens — [OSRS Wiki, buy limits](https://oldschool.runescape.wiki/w/RuneScape:Grand_Exchange_Market_Watch/Buying_limits) [snippet de wiki da comunidade].
- RuneScape (2011): limite de troca de 25.000 moedas/dia para contas novas sem histórico de membro, como medida anti-gold-farming. A wiki o marca como mantido "para referência histórica" — [RuneScape Wiki, Trade limit](https://runescape.wiki/w/Trade_limit) [snippet; histórico].
- Antes do free trade, ofertas eram limitadas a ±5% do preço de mercado. A wiki diz que, desde as melhorias do GE de 27/07/2026, o preço de mercado pode variar até 20% por recálculo — [OSRS Wiki, Grand Exchange](https://oldschool.runescape.wiki/w/Grand_Exchange_tax) [snippet; conferir a data, que é recente]. A Jagex nunca publicou o algoritmo exato de preço do GE — [snippet, mesma wiki].
- A Jagex reconheceu problemas de buy limits em itens consumidos mais rápido do que o limite permite — [Jagex, GE improvements preview](https://secure.runescape.com/m=news/road-to-restoration---ge-improvements-preview) [snippet].

**Dinheiro real — Diablo III (Blizzard)** [histórico, 2012–2014]
- Segundo Jay Wilson, a casa de leilão com dinheiro real (RMAH) visava segurança contra fraude e comércio externo, não lucro; ele ficaria surpreso se tivesse rendido mais de US$ 10–15 milhões.
- A remoção demorou porque o recurso estava "na caixa" e havia receio jurídico.
- As casas de leilão (ouro e real) foram removidas em março de 2014.
- Fontes: [GamesRadar](https://www.gamesradar.com/blizzard-didnt-remove-diablo-3s-real-money-auction-house-right-away-because-it-was-on-the-box); [PC Gamer](https://www.pcgamer.com/diablo-3-took-so-long-to-get-rid-of-its-auction-house-because-it-was-on-the-box); [TIME](https://time.com/2917262/r-i-p-diablo-3-auction-house-and-may-you-never-return) [snippet de secundárias].

**Economia virtual como economia real — Castronova** [histórico, 2001–2005]
- Castronova analisou Norrath (EverQuest) como uma economia nacional: produção, oferta de trabalho, renda, inflação, comércio exterior e câmbio (via eBay).
- Estimou o PNB per capita acima do da Índia e da China.
- Cerca de 1/3 dos jogadores adultos passava mais tempo semanal no jogo do que no emprego.
- Norrath tinha deflação.
- Fontes: [CESifo WP 618](https://www.cesifo.org/DocDL/cesifo_wp618.pdf); [Slate](https://www.slate.com/id/2078053/); [Minneapolis Fed, resenha de *Synthetic Worlds*](https://minneapolisfed.org/article/2006/synthetic-worlds-the-business-and-culture-of-online-games) [snippet].

**Mudflation**
- Inflação em mundos virtuais, que mistura traços reais e próprios do jogo; ocorre sobretudo quando se cria conteúdo de nível alto. Expansões são uma solução parcial (Koster) — [Raph Koster](https://www.raphkoster.com/?p=941); [Boing Boing](https://boingboing.net/2007/01/19/mudflation-inflation.html) [snippet; histórico].

### Inferences
- **Indicadores para qualquer economia com moeda soft,** no modelo do MER:
  - oferta total de moeda (M);
  - velocidade (volume transacionado ÷ M);
  - índice de preço de uma cesta fixa de itens (CPI do jogo);
  - faucets e sinks por categoria;
  - saldo médio da carteira por coorte (novato, veterano, pagante).
- **Sinal de inflação:** M sobe mais rápido que a produção de bens e o CPI sobe. **Sinal de deflação/estagnação:** velocidade cai e M se concentra em poucos jogadores (hoarding).
- **Soft vs. hard:**
  - A moeda soft vem do jogo e deve ter sinks fortes e frequentes.
  - A moeda hard vem de dinheiro real e deve ter preços estáveis e poucos caminhos de conversão soft→hard. Se houver conversão hard→soft, ela ancora o valor da soft em dinheiro real.
  - Qualquer caminho soft→hard ou item→dinheiro real cria incentivo a bots, RMT e fraude, como mostram Diablo III e o diário de PoE.
- **Mercados jogador-a-jogador:** o designer controla a vazão (limites por janela de tempo, contas novas restritas), o atrito (taxa de listagem ou de venda, que é um sink proporcional à atividade) e o descobrimento de preço (bandas ±X%). Cada controle troca liberdade por estabilidade.
- **Dupe vs. inflação:** inflação é desequilíbrio de projeto. Dupe é falha de integridade (o mesmo item existe duas vezes porque duas cópias de estado foram salvas). O conserto é técnico (locking, transação atômica, ID único por item), não de balanceamento.
- **Testes:**
  1. Simulação de coortes (3.1).
  2. "Bot ótimo" que explora a melhor rota.
  3. Teste de reentrada rápida entre servidores durante uma troca (dupe).
  4. Auditoria de conservação: Σ itens antes = Σ itens depois em cada troca, com log.
  5. Alertas de outlier (jogador com ganho/hora acima do p99).
  6. Reconciliação periódica entre logs de compra e inventários.

### Gaps
- Não li uma palestra GDC primária sobre a economia do EVE (por exemplo, de Eyjólfur Guðmundsson) nem o postmortem completo de Diablo III; só coberturas de imprensa.
- Não encontrei dados quantitativos publicados sobre dupes ou bots em jogos comerciais.
- O papel atual do ouro em PoE2 ficou sem resolução (fontes conflitantes).
- A regra de ±20% no GE de 2026 é só snippet de wiki.

---

## Contextos x sensação-alvo x técnicas x o que quebra x como testar (1.9, 3.1, 3.2 cruzados)

### Takeaway
Cada gênero quer uma sensação econômica diferente. Simulator/idle quer crescimento sem fim, tycoon quer construção e otimização, MMO com trocas quer um mercado vivo e significativo, PvP competitivo quer justiça, roguelike quer escassez e decisões tensas, e F2P live quer progresso contínuo com monetização que não destrua a justiça. As mesmas ferramentas (matriz de payoff, stock-and-flow, faucet/sink) são calibradas de modo oposto em cada um.

### Cited Findings
- Idle/simulator: custo exponencial vs. produção linear/polinomial (Pecorella; AdVenture Capitalist com taxa 1,07) — [Game Developer](https://gamedeveloper.com/design/the-math-of-idle-games-part-i) [snippet].
- MMO com trocas, com moeda como consumível: Path of Exile — [PoE Dev Diary](https://pathofexile.com/forum/view-thread/55102) [P-lida; histórico]. Medição macro: EVE MER — [EVE](https://www.eveonline.com/news/view/monthly-economic-report-march-2026) [P-lida]. Vazão anti-bot: OSRS — [OSRS Wiki](https://oldschool.runescape.wiki/w/RuneScape:Grand_Exchange_Market_Watch/Buying_limits) [snippet].
- Risco de o mercado substituir o loop central em ARPG de loot: Diablo III — [PC Gamer](https://www.pcgamer.com/au/diablo-3-auction-house-jay-wilson) [snippet; histórico].
- PvP/unidades: balanceamento visando a estratégia uniforme como equilíbrio de Nash — [DOAJ/JUCS 2025](https://doaj.org/article/3b46154a7ae848a98475c90b52240564) [snippet].
- F2P/Roblox: o painel oficial manda manter o líquido fontes−sorvedouros perto de zero e vigiar o saldo médio de pagantes vs. não pagantes — [Roblox Economy events](https://create.roblox.com/docs/production/analytics/economy-events) [P-lida] (Roblox).

### Inferences
Síntese de design a partir das fontes acima. Os exemplos citam jogos publicados como referência, não como modelo a copiar.

| Contexto | Sensação-alvo | Técnicas que a produzem | O que quebra | Como testar |
|---|---|---|---|---|
| **Simulator/idle (inclui "simulators" de Roblox)** | Crescimento, números subindo, "só mais um upgrade" | Custo `base×r^n` com produção linear; marcos multiplicativos; prestígio/rebirth com multiplicador permanente (feedback positivo controlado + reset) | Muro de progresso cedo demais (r alto); multiplicadores que se compõem e explodem (overflow, tédio); boosts pagos que tornam o free irrelevante | Planilha de tempo até o próximo upgrade por n; curva de tempo até o rebirth k; checar overflow de número (usar notação ou big-number) |
| **Tycoon** | Construção, otimização, posse | Converter engines (Dormans); dependências produção→processamento→venda; manutenção como sink | Uma linha de produção dominante (matriz lucro/min); nenhuma razão para gastar após o "max" | Bot ótimo + matriz lucro/min por construção; verificar se todo nó tem sink |
| **MMO/jogo com trocas** | Mercado vivo, valor percebido, especialização | Moeda consumível (PoE); taxas de transação; buy limits (OSRS); medição macro (EVE MER) | Inflação/mudflation; dupes; bots e RMT; hoarding | Painel M, velocidade, CPI; conservação por troca; teste de reentrada (dupe); detecção de outliers |
| **PvP competitivo** | Justiça, maestria, "perdi porque joguei pior" | Matriz de payoff; intransitividade; equilíbrio uniforme como alvo; feedback negativo (comeback) | Estratégia dominante; pay-to-win; snowball | Taxa de escolha e vitória por opção (opções com pick ~0 = mortas); resolver o equilíbrio da matriz; simular partidas |
| **Roguelike (economia de run)** | Escassez, trade-offs tensos, cada moeda importa | Faucets fixos por andar; lojas com preço alto relativo; reset de economia por run; meta-progressão separada | Build dominante; ouro sobrando no fim (sinks fracos); meta-progressão trivializando a run | Monte Carlo de runs: distribuição de ouro não gasto, taxa de vitória por build |
| **F2P live** | Progresso contínuo, recompensa diária, compra que "vale" | Duas moedas (soft/hard); recompensas temporizadas; ofertas contextuais; eventos com sinks temporários | Inflação da soft; pagantes saturados (nada a comprar); percepção de pay-to-win; violação de regras de loot box | Segmentação pagante vs. não pagante; saldo médio por coorte; teste A/B de preços; auditoria de odds |

### Gaps
- Não encontrei fontes primárias sobre economia de run em roguelikes (por exemplo, postmortems de Slay the Spire ou Balatro); a linha "Roguelike" é inferência de design.
- Faltam postmortems publicados de tycoons e simulators de Roblox com números.

---

## Camada Roblox: Robux, developer products, passes, assinaturas, DevEx, itens aleatórios pagos, trocas, DataStore/MemoryStore, autoridade do servidor, ProcessReceipt, AnalyticsService

### Takeaway (Roblox)
Na Roblox, a integridade econômica depende de:
1. Um único `ProcessReceipt` idempotente, que grava o `PurchaseId` no perfil do jogador antes de devolver `PurchaseGranted`.
2. Session locking dos dados do jogador (via `UpdateAsync` e metadados), sem o qual a troca entre servidores gera dupes.
3. Toda lógica de moeda no servidor.
4. Cumprimento das regras de paid random items e trading via `PolicyService`.
5. Medição de fontes e sorvedouros com `AnalyticsService:LogEconomyEvent`.

### Cited Findings
**Developer products e ProcessReceipt** (Roblox) — [Developer products](https://create.roblox.com/docs/production/monetization/developer-products) [P-lida]
- O callback é atribuído uma vez, por um script de servidor (`MarketplaceService.ProcessReceipt = ...`, num `Script` em `ServerScriptService`).
- O callback processa também compras feitas fora da experiência.
- `receiptInfo` traz o ID do produto, o usuário, a moeda e o valor exato de Robux pago (inclusive em testes de otimização de preço).
- Retornos: `PurchaseGranted` após entregar; `NotProcessedYet` se não deu, e a nova tentativa ocorre "the next time the user joins the game". O exemplo também devolve `NotProcessedYet` se o jogador não está no servidor.
- Não use `PromptProductPurchaseFinished` para conceder itens: o disparo não significa compra bem-sucedida.
- A Roblox verifica continuamente as implementações de ProcessReceipt. Se detectar problema num produto Listed, ele deixa de aparecer fora do jogo até a correção.
- Preço de 1 a 1 bilhão de Robux.
- "Starting May 30, 2026, cross-game developer product sales will be disabled" (data já passada em dez/2026).
- Recompensas aleatórias seguem a política de itens virtuais aleatórios.

**Dados do jogador, session locking e compras** (Roblox) — [Implement player data and purchasing systems](https://create.roblox.com/docs/cloud-services/data-stores/player-data-purchasing) [P-lida]
- O lock é gravado atomicamente nos metadados da chave dentro do mesmo `UpdateAsync()`. A amostra usa um GUID `LockId`. Outros servidores "do not proceed" se o lock existe. Um lock expirado sem renovação pode ser assumido por qualquer servidor. O regime depende de o servidor sempre liberar o lock.
- Autosave a cada 180 s (padrão da amostra), com primeiro save escalonado aleatoriamente. Em `PlayerRemoving`: salvar e liberar o lock. Em `BindToClose`: salvar todos em paralelo; os callbacks têm só 30 s.
- Anti-dupla concessão: verificar se o `PurchaseId` já foi processado, conceder, gravar o `PurchaseId` e salvar. Devolver `PurchaseGranted` só após o save; se o save falhar, devolver `NotProcessedYet`.
- Se o load falhar, usa-se dado default marcado como "errored", que nunca é salvo, para não sobrescrever dados reais.
- Fila de requisições por chave, para que retries não reordenem writes.
- Sem session locking, trocar de servidor rapidamente gera saves desatualizados, "a common source of item duplication exploits".
- A própria Roblox avisa que o código de referência "has not proven itself over a long period of time" e não deve ser usado "as-is" sem testes extensos.

**Semântica do DataStore** (Roblox) — [Data stores](https://create.roblox.com/docs/cloud-services/data-stores) [P-lida]
- `SetAsync` pode causar inconsistência se dois servidores gravarem a mesma chave e conta só no limite de escrita.
- `UpdateAsync` lê o valor do servidor que atualizou por último antes de escrever; é mais lento; conta em leitura e escrita. Retornar `nil` cancela. O callback não pode ceder (yield).
- `IncrementAsync` é descrito como conveniência; a página não detalha atomicidade.
- `GetAsync` pode estar fora de sincronia por cache.
- Envolver toda chamada em `pcall`. Acesso ao DataStore só no servidor.
- Não habilitar acesso do Studio em jogo ao vivo, porque o Studio usa os mesmos data stores de produção.
- `DataStoreKeyInfo` expõe Version, CreatedTime, UpdatedTime e metadados. Ao gravar, é preciso sempre repassar os metadados, senão eles se perdem.

**MemoryStore** (Roblox) — [Memory stores](https://create.roblox.com/docs/cloud-services/memory-stores) [P-lida]
- Três estruturas: sorted map, queue, hash map.
- Usos listados: trocas e leilões entre servidores (sorted map), matchmaking (queue), inventários compartilhados (hash map), leaderboards e cache.
- Expiração padrão e máxima de 45 dias (3.888.000 s).
- Cota de memória: 64 KB + 1,2 KB × usuários. Requisições: 1000 + 120 × usuários concorrentes por minuto.
- `UpdateAsync` em sorted map e hash map pode retornar `DataUpdateConflict`; usar backoff exponencial.
- É efêmero, não durável: dado persistente vai para DataStore.
- Não achei fonte oficial recomendando o MemoryStore como armazenamento de session lock [snippet de busca]. Há implementações comunitárias — [gist](https://gist.github.com/OttoHatt/51e109cf156ac72edd674c06d80291d3) [snippet].
- A comunidade cita ProfileStore/ProfileService como soluções prontas de session locking contra dupes de troca — [ProfileStore (GitHub)](https://github.com/ISFOR1/ProfileStore); [DevForum "Session locking explained"](https://devforum.roblox.com/t/session-locking-explained-datastore/846799/1) [snippet; comunidade, não oficial].

**Passes** (Roblox) — [Passes](https://create.roblox.com/docs/production/monetization/passes) [P-lida]
- Compra única; o que se compra repetidamente é developer product.
- Checar com `UserOwnsGamePassAsync`. Durante um free trial, ele retorna true; para concessões permanentes, use `GetPassOwnershipAsync` e o campo `Owned` (`Active` indica acesso atual).
- `PromptGamePassPurchaseFinished` dispara com sucesso também quando um trial começa.
- Não cachear "possui pass" na sessão e não salvar benefícios concedidos pelo pass; aplicá-los em runtime.
- A Roblox não guarda histórico de compra de passes por usuário; o criador é responsável.
- **Free trials:** um por pass por jogador, um ativo por vez, duração de uma sessão; disponíveis a partir de 2 de dezembro de 2026, desativados por padrão em passes novos.
- Vendas cross-game de passes desativadas desde 30/05/2026.
- Passes promovidos em promoção: preço >49 e <801 Robux; não podem conceder paid random items.

**Assinaturas** (Roblox) — [Subscriptions](https://create.roblox.com/docs/production/monetization/subscriptions) [P-lida]
- Preço em Robux (mínimo 49, regional pricing ligado e obrigatório) ou em moeda local ($2,99 / $4,99 / $7,99 / $9,99 / $14,99).
- Receita: Robux, 70% por mês; moeda local, 70% no 1º mês e 100% depois. Exemplo: $5 dá 350 e depois 500 Robux/mês.
- Hold: 30 dias (moeda local) ou cerca de 5 dias (Robux).
- Status por `MarketplaceService:GetUserSubscriptionStatusAsync` (servidor) e `Players.UserSubscriptionStatusChanged`.
- Assinatura de tier único (sem Bronze/Prata/Ouro mutuamente exclusivos). Até 50 por experiência.
- Benefícios iguais em todas as plataformas; não revogar benefícios durante o período; não exigir tarefas extras (battle passes são exceção).
- Preço em Robux pode mudar a cada 60 dias, com aviso de 30 dias para aumentos.

**DevEx** (Roblox)
- Taxa padrão: US$ 0,0038 por Earned Robux (US$ 114 por 30.000). Antes de 05/09/2025 era 0,0035, e saldos ganhos antes dessa data são convertidos à taxa antiga — [Developer Exchange](https://create.roblox.com/docs/production/monetization/developer-exchange) [snippet de página oficial; não li a página inteira].
- Taxa 18+ de 0,0054 para gasto de jogadores dos EUA verificados com 18+ em jogos elegíveis, anunciada como aumento de 42% "starting June 8" — [Roblox 18+ DevEx rate](https://create.roblox.com/docs/production/monetization/18-plus-devex-rate); [Roblox Newsroom, abr/2026](https://about.roblox.com/en-au/newsroom/2026/04/roblox-fuels-high-fidelity-games-over-18-players-increases-qualifying-devex-rate-42) [snippet].
- Sites de terceiros ainda citam US$ 350 por 100k (taxa antiga) — [snippet].

**Paid random items e trading** (Roblox) — [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items) [P-lida]
- Escopo: aleatoriedade comprada direta ou indiretamente com Robux, incluindo moeda do jogo comprada com Robux. Abrange cápsulas (roleta, ovos, baús), itens de aprimoramento, combinação e modificadores de probabilidade (luck boosts, pity, rate-up).
- Mostrar todos os resultados com odds numéricas em %, somando exatamente 100%, antes da compra.
- Um ícone "(i)" sem palavra descritiva não basta.
- Se um resultado só pode ser obtido uma vez, atualizar as odds restantes para o usuário. Luck boosts devem ter efeito numérico explicado, e as odds devem atualizar enquanto estiverem ativos.
- Aleatoriedade obtida sem pagamento não exige disclosure.
- Quando `PolicyService:GetPolicyInfoForPlayerAsync()` retorna `ArePaidRandomItemsRestricted = true`, o usuário não pode interagir com geradores pagos. O criador deve fazer uma destas:
  - oferecer um caminho gratuito;
  - usar ordem pré-determinada divulgada;
  - vender resultados diretamente por valor esperado (exemplo: caixa de 10 Robux com 5% de chance de espada rara → espada direta por 200 Robux);
  - ocultar;
  - bloquear com mensagem;
  - afastar o usuário dessas áreas.
- `IsPaidItemTradingAllowed` controla se o usuário pode trocar itens comprados com Robux ou com moeda do jogo. Para usuários restritos, não se deve permitir trocar resultados de paid random items ou outros itens pagos.
- **Regras de Conduta** (Roblox) — [Roblox Rules of Conduct](https://en.help.roblox.com/hc/en-us/articles/203313410-Roblox-Rules-of-Conduct) [snippet]:
  - proíbem trocar dinheiro real, Robux ou itens de valor em conexão com jogos de azar;
  - proíbem vender itens com descrição enganosa;
  - proíbem venda de contas.
- Que trocar itens do jogo por dinheiro real fora da plataforma seja proibido aparece só em post de comunidade — [DevForum](https://devforum.roblox.com/t/is-it-allowed-to-sell-ingame-benefits-for-real-money/3799704) [snippet; não confirmado no texto dos Termos].

**Analytics de economia** (Roblox) — [Economy events](https://create.roblox.com/docs/production/analytics/economy-events) [P-lida]
- `AnalyticsService:LogEconomyEvent(player, flowType, currency, amount, endingBalance, transactionType, itemSku?)`, só do servidor e só em jogos publicados (não funciona no Studio).
- `Enum.AnalyticsEconomyFlowType`: `Source` ou `Sink`. O valor é sempre positivo; o painel mostra sinks como negativos.
- Tipos de transação padrão: IAP, TimedReward, Onboarding (fontes); Shop e Gameplay (fonte ou sink); ContextualPurchase (sink). Tipos customizados são permitidos.
- Gráficos aceitam até 5 moedas e até 3 campos customizados.
- O painel traz fontes/sorvedouros por categoria (o líquido "deve ficar perto de zero"; se crescer, adicionar sinks), saldo médio da carteira para usuários, pagantes e não pagantes (se crescer, sobretudo nos pagantes, adicionar sinks), top fontes/sorvedouros e uma visão combinada.
- A página oficial "Balance virtual economies" referenciada por esta deu 404 na URL tentada.

### Inferences (Roblox)
- **Autoridade do servidor:**
  - O cliente só pede ("quero comprar X na loja"). O servidor valida o preço numa tabela própria, verifica o saldo, debita, credita e registra (`LogEconomyEvent`).
  - Qualquer RemoteEvent que aceite quantidade, preço ou ID de item vindo do cliente é vetor de exploit.
  - Isso decorre de as APIs de DataStore e Analytics serem só de servidor, mas a regra geral de nunca confiar no cliente não foi lida aqui em página oficial específica.
- **Ordem segura do ProcessReceipt:**
  1. Esperar o perfil carregar (com session lock).
  2. Se `PurchaseId` já estiver em `purchaseHistory`, devolver `PurchaseGranted`.
  3. Senão, conceder, gravar o `PurchaseId` e salvar com sucesso.
  4. Só então devolver `PurchaseGranted`; se qualquer etapa falhar, devolver `NotProcessedYet`.
- **Trocas entre jogadores no mesmo servidor:**
  - Ambas as partes precisam ter perfis com session lock.
  - Debitar e creditar na memória do servidor dentro de um único passo sem yield.
  - Dar a cada item único um UID e registrar a troca.
  - Salvar os dois perfis.
  - Teste de dupe: um jogador troca e sai ou reentra imediatamente em outro servidor. O item não pode existir nos dois inventários.
- **Trocas entre servidores** (leilão/mercado global): MemoryStore sorted map como livro de ofertas (efêmero, com `UpdateAsync` e backoff), mas a liquidação final precisa ir para o DataStore com locking. Tratar a expiração de 45 dias e a perda possível do MemoryStore como falhas esperadas.
- **Hard currency em Roblox** é tipicamente uma moeda do jogo comprada com Robux via developer product. Se ela compra aleatoriedade, toda a cadeia cai na política de paid random items (odds visíveis antes de gastar a moeda, rotas alternativas para usuários restritos). Desenhar desde o início a "versão determinística" (venda direta por valor esperado) evita retrabalho.
- **Benefícios de pass/assinatura** devem ser aplicados em runtime e não persistidos (trials e cancelamentos). Multiplicadores de moeda vindos de pass entram no modelo de faucets como fonte condicionada ao pagamento. Vigie no painel o saldo médio de pagantes vs. não pagantes para ver se o pass está quebrando a economia.
- O DevEx a US$ 0,0038 por Robux é útil para estimar quanto um faucet/sink pago representa em receita real ao planejar preços, mas não deve entrar na lógica do jogo.

### Gaps (Roblox)
- **Percentual de receita do criador para passes e developer products:** as páginas lidas não informam e não confirmei o "70%" comum.
- **"Balance virtual economies":** a URL tentada deu 404; não sei se a página foi movida ou removida.
- **Termos de Uso sobre venda de itens por dinheiro real fora da plataforma e itens limited/UGC em experiências:** o texto atual não foi lido. Também não pesquisei regras atuais de limiteds/UGC trading ligadas a experiências.
- **Atomicidade de `IncrementAsync` e limites numéricos do DataStore** (orçamentos de requisição, tamanho de valor): não confirmados nesta pesquisa; estão na página de limites, não lida.
- **MemoryStore para session lock:** não há recomendação oficial encontrada.
- **Página "Event tracking limitations" do AnalyticsService:** não lida.
