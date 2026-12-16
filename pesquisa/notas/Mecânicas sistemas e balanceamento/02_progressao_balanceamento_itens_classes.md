# Progressão, balanceamento, itens/loot e personagens/classes (subtópicos 3.3, 3.4, 3.5, 3.7)

> **Legenda de fonte** (vale para todo o arquivo):
> - **[P]** primária lida: página oficial ou do autor aberta por fetch. O texto passou por um extrator automático, então as citações literais são as que ele devolveu.
> - **[S]** secundária lida: wiki, imprensa ou guia de terceiros aberto por fetch.
> - **[A]** só resumo ou abstract.
> - **[B]** só snippet de busca: não é fato confirmado e serve apenas de pista.
>
> **Data:** 04/12/2026. Material anterior a 2022 está marcado como **(histórico)**. As ideias continuam valendo, mas os números podem ter mudado.
>
> **Escopo:** o núcleo é independente de engine. A seção "Camada Roblox" separa o que é **[oficial Roblox]** do que é **[observação da comunidade]**.

## 3.3 Progressão: curvas de XP e nível, árvores, desbloqueios, metaprogressão, prestígio/rebirth e ritmo por sessão

### Takeaway
A progressão é um contrato entre o poder do jogador e o desafio. Schreiber modela a dificuldade percebida como (desafio de habilidade + desafio de poder) − (habilidade do jogador + poder do jogador). Por isso a curva de XP nunca deve ser desenhada sozinha: ela é desenhada junto com a curva de desafio e a densidade de recompensas.

Em jogos idle, simuladores e tycoons, o padrão dominante combina:
- **custo exponencial** (base × taxa^qtd);
- **produção linear ou polinomial**;
- **multiplicadores em marcos** para empurrar o jogador para frente;
- **prestígio** com uma moeda que cresce de forma sublinear com os ganhos (raiz quadrada, raiz cúbica ou expoente ~0,14).

A escolha desse expoente define quantas vezes o jogador precisa render mais a cada reset.

### Cited Findings

**Modelo de dificuldade e curvas de poder (Schreiber, Game Balance Concepts, nível 7, 2010, histórico) [P]**
- Fórmula: "PerceivedDifficulty = (SkillChallenge + PowerChallenge) – (PlayerSkill + PlayerPower)". Como a habilidade do jogador sobe com o tempo, "every game must get harder in some way". — [GBC Level 7](https://gamebalanceconcepts.wordpress.com/2010/08/18/level-7-advancement-progression-and-pacing/)
- Padrão típico de PvE dentro de uma área [P]: — [GBC Level 7](https://gamebalanceconcepts.wordpress.com/2010/08/18/level-7-advancement-progression-and-pacing/)
  1. salto de dificuldade ao entrar na área;
  2. ganho gradual de poder (níveis e drops);
  3. pico no chefe;
  4. salto de poder com o loot do chefe ou com a área nova.
- Em RPGs, duas forças agem juntas: vencer dá nível (feedback positivo) e os inimigos ficam mais fortes, exigindo mais vitórias por nível (feedback negativo). O ganho líquido fica "close to linear". As áreas tendem a ficar um pouco mais longas ao longo do jogo. — [GBC Level 7](https://gamebalanceconcepts.wordpress.com/2010/08/18/level-7-advancement-progression-and-pacing/) [P]
- Cronograma de recompensas [P]: — [GBC Level 7](https://gamebalanceconcepts.wordpress.com/2010/08/18/level-7-advancement-progression-and-pacing/)
  - recompensas devem seguir ações deliberadas do jogador;
  - "Giving too many big rewards in a small space of time diminishes their impact";
  - cronogramas aleatórios podem ser mais fortes que fixos, desde que ligados à ação do jogador;
  - pity timers são uma opção;
  - três tipos de recompensa devem ser intercalados: aumento de poder, transição de nível (espaçada numa curva levemente crescente) e história.
- PvE mede progresso em termos **absolutos**; PvP mede em termos **relativos** ao oponente. [P] — [GBC Level 7](https://gamebalanceconcepts.wordpress.com/2010/08/18/level-7-advancement-progression-and-pacing/)
  - Feedback positivo serve para "get the game to end quickly".
  - Feedback negativo serve para "let players who are behind catch up".
  - Handicaps devem ser, em geral, voluntários.
- Ritmo e público [P]: — [GBC Level 7](https://gamebalanceconcepts.wordpress.com/2010/08/18/level-7-advancement-progression-and-pacing/)
  - jogos mais curtos combinam com público casual ou jovem;
  - em jogos sem fim (MMO), a transição para o "elder game" deve ser cronometrada, porque a virada brusca causa churn;
  - testadores viram experts e julgam mal o modo "fácil", por isso use testadores novos ("Kleenex testers").
- Diagnóstico de grind [P]: — [GBC Level 7](https://gamebalanceconcepts.wordpress.com/2010/08/18/level-7-advancement-progression-and-pacing/)
  - plote o poder do jogador contra o poder do inimigo no tempo;
  - meça mortes, onde elas se concentram e o tempo de primeira conclusão de cada fase;
  - procure trechos longos sem recompensa e fases desproporcionais;
  - às vezes um power-up faltando resolve o que parece problema de curva de nível.

**Curva de XP clássica de MMO: RuneScape [S]**
- Nível 99 exige 13.034.431 XP. O nível 92 (6.517.253 XP) é "quase a metade". — [OSRS Wiki, Experience table](https://oldschool.runescape.wiki/w/Experience_table) (snippet [B], confirmado por várias fontes no resultado de busca)
- A partir do nível ~30, o fator exponencial domina e o XP exigido **dobra a cada 7 níveis**. O módulo da wiki acumula floor(nível + 300 × 2^(nível/7)) por nível. O snippet não mostra a normalização final, então confira no módulo antes de usar. — [OSRS Wiki, Module:Experience](https://oldschool.runescape.wiki/w/Module:Experience) [B]

**Matemática de idle e incremental (Pecorella/Kongregate, 2016–2017, histórico, mas ainda a referência canônica) [P]**
- Custos e produção: — [Game Developer, Math of Idle Games I](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-i)
  - custo do próximo gerador = custo_base × taxa^possuídos;
  - produção = (produção_base × possuídos) × multiplicadores;
  - exemplo: no AdVenture Capitalist, o Lemonade Stand tem taxa 1,07, base ~4 e 1,67/s.
- Exponencial sempre ultrapassa polinomial. No começo a renda supera os custos; depois a espera fica proibitiva. Multiplicadores existem para "temporariamente" aproximar a produção dos custos ou passá-los. Exemplo: ×2 acumulativo aos 25 e aos 50 stands. [P] — [mesma fonte](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-i)
- Compra em lote (b = base, r = taxa, k = possuídos, n = quantidade, c = moeda): [P] — [mesma fonte](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-i)
  - custo = b·r^k·(r^n − 1)/(r − 1);
  - máximo comprável = floor(log_r(c(r − 1)/(b·r^k) + 1)).
- Fórmulas de prestígio publicadas [P]: — [Game Developer, Math of Idle Games III](https://gamedeveloper.com/design/the-math-of-idle-games-part-iii)

  | Jogo | Fórmula | Para dobrar o prestígio |
  |---|---|---|
  | Realm Grinder | p = (√(1 + 8·c_M/10¹²) − 1)/2 | ~4× os ganhos da run anterior |
  | AdVenture Capitalist | p = 150·√(c_L/10¹⁵) | ~3–4× |
  | Cookie Clicker | p = ∛(c_L/10¹²) | ~8× |
  | Egg, Inc. | Δp = (c_R/10⁶)^0,14 | ~128× (o jogo limita ganho offline a 2 h) |

  Curvas planas têm retorno decrescente rápido dentro da run.
- Ritmo de prestígio [P]: — [mesma fonte](https://gamedeveloper.com/design/the-math-of-idle-games-part-iii)
  - resets e runs devem alternar trechos lentos e rápidos;
  - há rajadas de compra nos limiares de multiplicador;
  - a planilha serve para "sentir" o sistema, não como simulação precisa;
  - prever quando o jogador reseta é difícil, então varie o modelo dentro de faixas razoáveis.
- O reset com multiplicador foi popularizado por Cookie Clicker (Orteil). [B] — [Game Developer, Part III (snippet)](https://gamedeveloper.com/design/the-math-of-idle-games-part-iii)

**Roblox, documentação oficial [P]**
- O core loop tem três camadas: interação minuto a minuto, ações mais repetidas e "progression engine". "Without a progression system, a game becomes repetitive, boring, and shallow." O único exemplo é uma árvore de upgrades de action RPG. — [Roblox Creator Docs, Core loops](https://create.roblox.com/docs/production/game-design/core-loops)

### Inferences

**Formas de curva e sensação** (inferência minha a partir de Schreiber e Pecorella; a aritmética é verificável):

| Forma | Fórmula | Sensação |
|---|---|---|
| Linear | XP(n) = a·n | Ritmo constante. Os níveis perdem peso porque o ganho por inimigo cresce. Serve para jogos curtos ou para público jovem, que precisa de recompensas frequentes. |
| Polinomial | XP(n) = a·n^k, k ≈ 2–3 | Desaceleração suave e previsível. É o padrão de RPG porque compensa o XP maior por inimigo de nível alto e deixa o ganho líquido "quase linear", como no GBC. |
| Exponencial | XP(n) = a·r^n | Cria um teto prático. O nível máximo vira um feito de dedicação (como em RuneScape, onde dobra a cada 7 níveis). Também gera paredes de grind se a produção não acompanhar. |

- **Simulador, idle e rebirth:** a parede é intencional. O jogador deve "bater no teto", sentir lentidão e ganhar o reset como alívio e crescimento. O expoente da moeda de prestígio controla a sensação:
  - raiz quadrada (~4× por dobra) dá prestígios frequentes;
  - expoente 0,14 (~128×) dá prestígios raros e marcantes.

**Contextos e sensações:**

| Contexto | Sensação-alvo | Técnica | O que quebra | Como testar |
|---|---|---|---|---|
| Simulador ou idle com rebirth | Crescimento ("números sobem") | Custo exponencial, multiplicador em marco, prestígio sublinear | Muro sem multiplicador à vista; prestígio que não acelera a run seguinte | Planilha da run tempo × compra; simular N runs com alvos de reset variados |
| RPG ou PvE cooperativo | Domínio e crescimento | XP polinomial, saltos por área e chefe | Grind (poder < desafio) ou trivialidade (poder > desafio) | Gráfico de poder × desafio; mortes e tempo por fase |
| Roguelike de runs | Descoberta mais crescimento lento | Metaprogressão entre runs (ver Gaps) | Meta dominando a habilidade e tornando runs triviais | Taxa de vitória por número de runs |
| PvP competitivo | Justiça | Progressão relativa e curta dentro da partida; nada de poder permanente pago | Progressão persistente que dá vantagem | Taxa de vitória por nível de conta ou gasto |
| Público jovem | Crescimento frequente e legível | Partidas mais curtas, recompensas pequenas e frequentes | Recompensas raras e opacas | Testadores novos do público-alvo |

- **Ritmo por sessão:** alinhe cada "salto" (nível, área, rebirth) a uma sessão típica, para a sessão terminar num pico, não no meio de um muro. Isso é inferência; não há fonte com número de minutos.

### Gaps
- Não consegui abrir as fórmulas oficiais dos grupos de experiência de Pokémon: Bulbapedia deu 403 e a Fandom deu 402. Ficam fora por falta de fonte lida.
- Não achei fonte primária sobre a metaprogressão de Hades (Mirror of Night, God Mode). A busca só trouxe material narrativo [B]. Um design de metaprogressão para roguelikes precisa de pesquisa dirigida (GDC Vault, Supergiant, Slay the Spire/Mega Crit).
- O nível 6 do GBC ("Situational Balance") e os níveis sobre progressão em planilha e personagens não foram lidos. O livro Schreiber & Romero (2021) tem capítulos sobre progressão PvE e PvP (snippet [B], [Routledge](https://www.routledge.com/Game-Balance/Schreiber-Romero/p/book/9781315156422)), mas não li o texto.
- Não achei estudo revisado por pares específico sobre curvas de XP ou duração de sessão.

## 3.4 Balanceamento: curvas de custo, DPS/TTK, intransitividade, counters, saúde do metagame, simulação, telemetria e prática de patches

### Takeaway
Balanceamento tem três camadas:
1. **Transitiva:** curva de custo. Converta tudo num recurso central e iguale custo e benefício.
2. **Intransitiva:** counters. Resolva a matriz de payoff para achar a mistura ótima, sabendo que é frágil.
3. **Viva:** telemetria por faixa de habilidade, com métricas diferentes por faixa.

Estúdios com jogos ao vivo usam faixas de win rate em torno de 45–55% (Overwatch 2, oficial; Clash Royale, via terceiros) ou limiares por tier (Riot). Também declaram que dados mostram **o quê**, mas não **por quê**. Frustração e falta de contrajogo também justificam mudanças.

### Cited Findings

**Curvas de custo (GBC nível 3, 2010, histórico) [P]**
- "We want the costs and benefits to be equal, numerically." Tudo é convertido no recurso central. A forma da curva pode ser linear (rara), crescente, decrescente ou customizada com saltos em limiares. Exemplo de salto: mana em Magic, por volta de 5. — [GBC Level 3](https://gamebalanceconcepts.wordpress.com/2010/07/21/level-3-transitive-mechanics-and-cost-curves/)
- Método [P]: — [GBC Level 3](https://gamebalanceconcepts.wordpress.com/2010/07/21/level-3-transitive-mechanics-and-cost-curves/)
  1. listar todos os custos e benefícios;
  2. precificar primeiro objetos que fazem uma só coisa;
  3. combinar efeitos (a soma pode valer mais, menos ou igual);
  4. isolar incógnitas por pares que diferem numa variável só, ou por "chute e verificação".
- Exemplo derivado de Magic 2011 [P]: 1 mana incolor ≈ 1 ponto de poder ou resistência; Defender = +1 custo; Deathtouch ≈ +3. — [GBC Level 3](https://gamebalanceconcepts.wordpress.com/2010/07/21/level-3-transitive-mechanics-and-cost-curves/)
- Regras práticas [P]: — [GBC Level 3](https://gamebalanceconcepts.wordpress.com/2010/07/21/level-3-transitive-mechanics-and-cost-curves/)
  - "it's better to make an object too weak than to make it too strong", porque "A sufficiently overpowered object ruins the balance of the entire game";
  - uma escolha entre dois benefícios custa pelo menos o mais caro deles;
  - benefício restrito nunca é custo.
- **Power creep** ("escalation of power") [P]: em jogos com expansões, pequenos excessos se acumulam e as melhores opções viram a nova linha de base. Inflar poder de propósito para forçar compras arrisca perder jogadores. — [GBC Level 3](https://gamebalanceconcepts.wordpress.com/2010/07/21/level-3-transitive-mechanics-and-cost-curves/)

**Intransitividade (GBC nível 9, 2010, histórico) [P]**
- Passos: — [GBC Level 9](https://gamebalanceconcepts.wordpress.com/2010/09/01/level-9-intransitive-mechanics/)
  1. montar a tabela de payoff;
  2. remover opções dominadas, repetindo até não sobrar nenhuma;
  3. igualar os payoffs esperados (em jogo simétrico de soma zero, todos valem 0);
  4. somar probabilidades = 1;
  5. resolver o sistema linear (no Excel, MMULT/MINVERSE).
- Resultados dos exemplos [P]: — [GBC Level 9](https://gamebalanceconcepts.wordpress.com/2010/09/01/level-9-intransitive-mechanics/)
  - Pedra-papel-tesoura normal: 1/3 cada.
  - Pedra valendo vitória dupla: Pedra 1/4, Papel 1/2, Tesoura 1/4.
  - Counters de RTS com custos (Cavaleiro 50g, Arqueiro 75g, Voador 100g): 14/37, 10/37, 13/37.
  - Uma opção nova não dominada pode criar infinitos equilíbrios, o que é mau design.
  - A mecânica intransitiva "is very fragile".

**Métricas e estatística (GBC nível 8, 2010, histórico) [P]**
- Ferramentas e cuidados: média, mediana, desvio-padrão, CORREL; tamanho e representatividade da amostra; descartar outliers ao estudar jogo normal e investigá-los ao caçar exploits. — [GBC Level 8](https://gamebalanceconcepts.wordpress.com/2010/08/25/level-8-metrics-and-statistics/)
- Uma estratégia dominante pode levar meses para emergir. [P] — [GBC Level 8](https://gamebalanceconcepts.wordpress.com/2010/08/25/level-8-metrics-and-statistics/)
- Citações [P]: "statistics can tell us that *something* is happening, but it can't tell us *why*"; correlação ≠ causalidade (exemplo da Factory em Puerto Rico). — [GBC Level 8](https://gamebalanceconcepts.wordpress.com/2010/08/25/level-8-metrics-and-statistics/)

**Riot / League of Legends: framework de balanceamento**
- **2019 (histórico) [P].** — [LoL dev: champion balance framework, 30/05/2019](https://www.leagueoflegends.com/en-us/news/dev/dev-champion-balance-framework/)

  | Faixa | Fraco (buff) | Forte (nerf) |
  |---|---|---|
  | Average (até ~Ouro) | win rate < 49% | win rate > 54,5% se ban < ABR, apertando para 52,5% a 5× ABR (ABR ≈ 7%) |
  | Skilled (top 10%) | win rate < 49% | 54% / 52% |
  | Elite (top 0,1%) | presença < 5% | ban rate ≥ 45% |
  | Pro (5 ligas) | presença < 5% | presença ≥ 90% no patch ou ≥ 80% em patches seguidos |

  - **Nerf** se estiver forte em QUALQUER faixa; **buff** só se estiver fraco em TODAS.
  - Por que métricas diferentes: no Elite, o win rate tem amostra pequena e as escolhas de jogadores hábeis são sinal confiável. No Pro, o balanceamento é feito dentro do meta.
- **Atualização de 2020 (histórico) [P].** — [LoL dev: balance framework update, 30/06/2020](https://www.leagueoflegends.com/en-us/news/dev/dev-balance-framework-update/)
  - O Elite passou de top 0,1% para top 0,5% e ganhou "win rate baseado em ban rate".
  - As faixas Average e Skilled foram apertadas em 0,5%.
  - As faixas Pro foram afrouxadas, porque nerfs mirando o Pro frustravam os demais jogadores.
  - **Salvaguarda contra power creep:** se mais da metade das mudanças forem buffs, nerfar o campeão de maior presença Pro por posição.
  - O framework identifica outliers, mas "doesn't determine how to change a champion".
  - Problemas que não são de poder (ex.: Yuumi, pouca interação) ficam fora do framework.
  - Metas de diversidade (snapshot 10.12): Average 81%, Skilled 87%, Elite 30%, Pro 36%.
- Não achei versão de 2026 do framework. Os números acima podem estar desatualizados. [B] — [busca](https://www.leagueoflegends.com/en-us/news/dev/dev-balance-framework-update/)

**Blizzard / Overwatch 2 [P]**
- Métricas: — [OW2 PvP Beta Analysis](https://overwatch.blizzard.com/en-us/news/23787377/overwatch-2-pvp-beta-analysis-how-data-and-community-feedback-inform-game-balance/) (sem data na página; beta de 2022, histórico)
  - **Usage rate**, e **weighted usage rate** = uso ÷ uso de equilíbrio da função. Sojourn passou de 6×.
  - **Unmirrored win rate**, porque "the more a hero is played, the more their win rate is pushed toward 50%".
- Na mesma análise [P]: — [mesma fonte](https://overwatch.blizzard.com/en-us/news/23787377/overwatch-2-pvp-beta-analysis-how-data-and-community-feedback-inform-game-balance/)
  - mudanças em vida (health pool) historicamente movem mais o win rate;
  - números de heróis com kit novo são tratados com cautela, porque a comunidade ainda está aprendendo;
  - meta declarada: heróis "fun to play without being unfair to play against".
- Prática atual (Temporada 17, autor Scott Kennedy, sem data; provavelmente 2025) [P]: — [Weekly Recall: The Balancing Act](https://overwatch.blizzard.com/en-us/news/24214498)
  - faixa-alvo de **win rate 45–55%**;
  - ban rate por região e tier: "High ban rates are a concrete indicator that a Hero is an issue for a large subset of players", lido com contexto (exemplo: Widowmaker em Havana);
  - meta: "no Hero is ever universally a 'wrong' choice";
  - também mudam regras globais (cura passiva, timer de regeneração) e tamanho de modelo (Bastion −10%; −15% ficou "too cute").
- Kiriko tinha pick rate alto e win rate baixo no topo. Por isso a Blizzard passou a medir mapas, composições e team fights. [B] — [Director's Take](https://overwatch.blizzard.com/en-us/news/23917966)

**Supercell / Clash Royale**
- Princípios de Stefan Engblom (GDC 2017, histórico) [P]: — [Game Developer, 21/03/2017](https://www.gamedeveloper.com/design/-i-clash-royale-i-s-card-balancing-guru-leans-less-on-metrics-more-on-design-intuition)
  - "Make everything FEEL overpowered";
  - "Everything needs a counter. Then counters to the counters.";
  - "buffs are nicer than nerfs";
  - "stay true to the soul of the card";
  - usa principalmente use rate (meta) e win rate (cartas "dormentes");
  - cadência de ~1 rebalanceamento por mês, "no exact science";
  - a intuição pesa mais que as métricas.
- A Supercell combina playtest com use rate e win rate. "Most cards… usage rate between 5% and 15%" no Ultimate Champion. [B] — [Supercell blog (snippets)](https://supercell.com/en/games/clashroyale/blog/release-notes/balance-changes-coming-1)
- A faixa de 45–55% de win rate vem só de leitura de terceiros. [B] — [RoyaleAPI](https://royaleapi.com/blog/season-46-balance-wip)

**Valve**
- Não encontrei fonte primária sobre a prática de patches da Valve (Dota 2) nesta rodada. Ver Gaps.

**Estudo acadêmico [A]**
- Becker & Görlich (ParadigmPlus, 2020) analisaram 14 publicações. Conclusões: "no two authors share identical understandings of 'game balancing'"; há mais de 500 propriedades em 48 conceitos; justiça, flow e satisfação recorrem, mas nenhum conceito é central. — [ParadigmPlus](https://journals.itiud.org/index.php/paradigmplus/article/view/7)

**Livro de referência [B]**
- Schreiber & Romero, *Game Balance*, CRC Press, 2021, ~806 páginas, em três partes: Game Balance, The Mathematics of Balance e Spreadsheets. — [Taylor & Francis](https://www.taylorfrancis.com/books/9781315156422)

### Inferences

**DPS e TTK** (aritmética derivada, não citada; serve de base para a planilha):
- DPS = dano por golpe × golpes por segundo × (1 + chance de crítico × (multiplicador de crítico − 1)) × fator de acerto.
- TTK = (ceil(HP_efetivo ÷ dano por golpe) − 1) × intervalo entre golpes + tempo do primeiro golpe.
- HP_efetivo inclui armadura e escudo.
- **Breakpoints** (número de golpes para matar) importam mais que o DPS médio. Um buff de 5% que muda o número de golpes de 4 para 3 é enorme; um que não muda o número de golpes é quase nada. Teste as mudanças por tabela de golpes por alvo.
- Isso conversa com a observação da Blizzard de que mudar a vida mexe mais no win rate.

**Saúde do metagame:**
- Combine três sinais:
  1. faixa de win rate (45–55%);
  2. sinal de frustração (ban rate);
  3. diversidade (quantos itens ou heróis têm presença relevante).
- A regra da Riot (nerf se forte em qualquer faixa, buff só se fraco em todas) é uma heurística assimétrica contra power creep, aplicável a qualquer jogo com faixas de habilidade.
- **Win rate e popularidade** se distorcem em direções opostas: o mirror puxa o win rate para 50%, e a autosseleção infla o win rate de picks situacionais (exemplo da Symmetra). Por isso, meça o win rate sem mirror e segmentado por contexto.

**Contextos e sensações:**

| Contexto | Sensação | Técnica | O que quebra | Como testar |
|---|---|---|---|---|
| PvP competitivo, hero shooter, MOBA | Justiça e domínio | Faixas por tier, counters em camadas, patches regulares | Build dominante, power creep, nerfs mirando o Pro | Win rate sem mirror por tier, ban rate, diversidade |
| PvE cooperativo | Contribuição e poder compartilhado | Balancear por DPS e TTK do grupo e por papel | Um papel inútil; carry solo | TTK do chefe por composição |
| Simulador, idle | Crescimento | Curva de custo exponencial mais multiplicadores | Muro, ou upgrade que domina todos os outros | Planilha do tempo até a próxima compra |
| Roguelike | Descoberta e variedade de builds | Curva de custo para itens de run, sinergias | Uma build dominante mata a descoberta | Taxa de vitória por item ou build pego, em simulação |

- **Processo recomendado** (inferência com base em GBC 3, 8 e 9, Riot e Supercell):
  1. curva de custo em planilha;
  2. matriz de payoff para os counters;
  3. simulação Monte Carlo ou bots;
  4. playtest com testadores novos;
  5. telemetria por faixa;
  6. patch pequeno, com cadência fixa e notas claras.
- Prefira buffs a nerfs quando possível, mas tenha uma salvaguarda contra a inflação que os buffs causam.

### Gaps
- **Valve:** não encontrei fonte primária (blog ou GDC) sobre a filosofia de patches de Dota 2 ou CS. Precisa de busca dirigida.
- O framework da Riot após 2021 e os números atuais (2026) não foram confirmados.
- A data exata da Weekly Recall da Blizzard não está na página.
- Não li o texto do livro de Schreiber & Romero; só a estrutura via snippet.
- Não achei estudo revisado por pares que valide as faixas de 45–55%. São heurísticas de estúdio.
- Não achei talk da GDC sobre simulação automática de balanceamento (bots ou IA) com acesso ao texto. Fica como lacuna.

## 3.5 Itens: loot tables, taxas de drop, raridade, inventário, equipamento, durabilidade, afixos e proteção contra azar

### Takeaway
Os ARPGs mostram dois polos:
- **Path of Exile:** aquisição aleatória como núcleo, com afixos ponderados e limitados pelo item level.
- **Diablo III Loot 2.0 (2014):** menos drops, porém melhores, ajustados à classe ("smart loot").

A proteção contra azar (bad luck protection, pity) aparece em WoW Legion e em vários jogos Roblox com gacha. Corta a cauda longa da má sorte sem eliminar a surpresa. Em Roblox, qualquer item aleatório **pago** exige divulgar as chances e o efeito numérico do pity.

### Cited Findings
- Path of Exile [S]: — [PoE Wiki, Item level](https://www.poewiki.net/wiki/Ilvl) e [poe2wiki, Tier](https://poe2wiki.net/wiki/Tier)
  - o item level determina quais afixos podem aparecer; o maior requisito de afixo é 86;
  - os tiers mais altos só aparecem em bases de nível alto;
  - em PoE2, os pesos de modificador não estão mais no cliente;
  - a numeração de tier se inverteu entre PoE1 e PoE2, e as fontes divergem.
- Manifesto de Harvest (GGG, 2021, histórico) [B]: "At its core, Path of Exile is a game about the acquisition of powerful items… through random (rather than deterministic) means". Anunciou o nerf do crafting determinístico de Harvest na 3.14. Não consegui abrir: a GameBanshee deu 403. — [GameBanshee (snippet)](https://gamebanshee.com/a9xq6)
- Diablo III Loot 2.0 (2014, histórico) [B]: fala citada: "we're actually dropping fewer items overall"; "smart drop" ajustado ao personagem; buff geral dos lendários; saiu junto com o fim da Auction House. Fontes de imprensa e wiki, não documento oficial. — [Engadget](https://www.engadget.com/2014-02-26-loot-2-0-comes-to-diablo-3-in-massive-new-patch.html); [Diablo Wiki](https://diablo.fandom.com/wiki/Loot_2.0)
- WoW Legion (2016, histórico) [B]: — [Blizzard forums](https://us.forums.blizzard.com/en/wow/t/can-someone-actually-verify-how-much-bad-luck-protection-does-for-the-legendary/1793224/4); [Mein-MMO](https://mein-mmo.de/en/wow-legion-bad-luck-protection-legendary,125904)
  - a blue post confirmou bad luck protection para lendários;
  - cada atividade elegível aumenta a chance, que reseta ao dropar;
  - raid conta mais que dungeon;
  - a partir da 7.2, a proteção é por spec;
  - os números exatos nunca foram publicados.
- Hearthstone [B]: a garantia oficial é um lendário nos primeiros 10 pacotes de um tipo novo. O teto de 40 pacotes é citado pela wiki como "stated by Blizzard", mas fóruns dizem que não foi confirmado. **Conflito.** — [Hearthstone Wiki](https://hearthstone.wiki.gg/wiki/Card_packs); [Blizzard forums](https://us.forums.blizzard.com/en/hearthstone/t/its-official-no-pity-timer/10106)
- Schreiber cita pity timers como opção para garantir recompensa após longa seca. A aleatoriedade ligada à ação do jogador (drop de inimigo derrotado) é mais forte que recompensa fixa. [P] — [GBC Level 7](https://gamebalanceconcepts.wordpress.com/2010/08/18/level-7-advancement-progression-and-pacing/)
- Roblox, tower defense de anime (guias de terceiros) [S/B]: — [Gamezebo](https://www.gamezebo.com/walkthroughs/anime-defenders-pity-guide/); [allthings.how](https://allthings.how/anime-expeditions-trait-reroll-best-methods-and-which-traits-to-keep/); [Pocket Gamer](https://www.pocketgamer.com/roblox/anime-crossover-defense-traits)
  - Anime Defenders: pity de 50 tiragens para o lendário do banner; o pity do banner limitado expira com o banner;
  - Anime Expeditions: reroll de trait custa 1 cristal; o trait mais forte (+350% de dano) tem pity de 1.500 rerolls;
  - Anime Crossover Defense: raridades de trait 0,2% / 1% / 5% / 30% / 63,8%.

### Inferences
- **Loot table em camadas** (inferência; prática comum, sem fonte única lida):
  1. rolar a raridade (tabela ponderada);
  2. rolar a base filtrada pelo nível da área ou item level;
  3. rolar afixos ponderados, filtrados por item level e sem repetir grupo.
- Valor esperado por hora = Σ p(item) × valor(item) × kills/h. Calibre pela curva de custo da seção 3.4.
- **Formas de bad luck protection:**
  - pity duro: garantia na tentativa N;
  - pity suave: chance crescente, como em WoW;
  - proteção contra duplicata, como em Hearthstone.

  Com chance base p, a chance de ficar seco em n tentativas é (1 − p)^n. Com p = 1%, (0,99)^300 ≈ 4,9%: 1 em cada 20 jogadores fica 300 tentativas sem o item. É isso que motiva o pity (aritmética minha).
- "Menos e melhor" (D3) reduz a fricção de inventário e a sensação de lixo. "Aleatório como núcleo" (PoE) mantém a emoção da descoberta e a economia de troca. A escolha depende de haver troca entre jogadores: o crafting determinístico mina o valor do drop.

**Contextos e sensações:**

| Contexto | Sensação | Técnica | O que quebra | Como testar |
|---|---|---|---|---|
| ARPG, RPG de loot | Descoberta, "jackpot" | Afixos ponderados, item level, raridades | Inventário inflado de lixo; drop determinístico demais | Valor esperado por hora; % de drops "úteis" |
| Gacha, simulador de pets (Roblox) | Antecipação | Raridade escalonada, pity, banners | Cauda longa de azar; chance opaca (proibida se for paga em Roblox) | Simular a distribuição de tentativas até X |
| PvP competitivo | Justiça | Itens horizontais (trade-offs), counter-items | Item vertical comprável = pay-to-win | Win rate por item |
| Público jovem | Clareza, crescimento | Poucas raridades com cores claras, pity explícito | Chances minúsculas e complexidade de afixos | Teste de compreensão da UI |

- **Durabilidade:** é um dreno (ver o arquivo de economia, 3.2). Só vale se o reparo for uma decisão interessante. Não achei fonte específica nesta rodada.

### Gaps
- Não li o manifesto de Harvest nem textos oficiais da GGG sobre pesos de afixo. A GameBanshee bloqueou. Tentar pathofexile.com/forum diretamente.
- Não li nenhum documento oficial da Blizzard sobre Loot 2.0 nem números de bad luck protection.
- Durabilidade, tamanho e formato de inventário (grade vs. lista) e equipamento ficaram sem fonte nesta rodada.
- Não achei estudo revisado por pares sobre pity ou loot nesta rodada. A literatura sobre loot boxes existe, mas não foi buscada; provavelmente cabe nos tópicos de monetização e ética.

## 3.7 Personagens e classes: atributos, arquétipos, builds, sinergias, kits, customização, papel e contrajogo

### Takeaway
Um kit saudável tem **forças claras, fraquezas que dão desvantagem moderada (não hard counter) e contrajogo proporcional ao impacto**. A Riot divide o contrajogo em tático (na luta) e estratégico (fora da luta). A Supercell resume como "everything needs a counter, then counters to the counters". A Blizzard verifica que nenhum herói é "universalmente a escolha errada" e que nenhum é injusto de enfrentar.

### Cited Findings
- **Riot, Quick Gameplay Thoughts (14/05/2021, histórico) [P].** — [LoL dev: Quick Gameplay Thoughts May 14](https://www.leagueoflegends.com/en-us/news/dev/quick-gameplay-thoughts-may-14/)
  - Definição de contrajogo: "action, choice, or strategy a player can use to mitigate or overcome an enemy threat". Traz **justiça** (há resposta à derrota) e **profundidade** (lutas de ida e volta).
  - **Tático:** desviar de skillshot, interromper canalização, usar windups longos, posicionar-se atrás de minions. Deve ser "universally accessible".
  - **Estratégico:** itens de counter, invadir o jungle fraco, agrupar contra assassinos.
  - **Fraquezas:** devem gerar "moderate disadvantage, not a hard counter".
  - Excesso de contrajogo tático deixa o kit "clunky".
  - O impacto deve ser proporcional ao contrajogo. Exemplo: a ult de Ashe atordoa mais quanto mais tempo o alvo teve para desviar.
  - Método: "design around strengths". Exemplo: Kayn é forte no late, então é fraco no early.
  - "a counter with no chance of winning removes too much agency".
- **Riot, clareza [B]:** hierarquia visual dentro do kit e entre campeões; skins nunca podem ser pay-to-win e toda habilidade deve ser tão clara quanto a skin base. — [Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)
- **Riot, framework [P]:** o framework de balanceamento não pega problemas de interação. Yuumi era tratada pela falta de interação com o inimigo, não pelo win rate. — [LoL balance framework update](https://www.leagueoflegends.com/en-us/news/dev/dev-balance-framework-update/)
- **Blizzard [P]:** ver a seção 3.4 (Weekly Recall da Temporada 17 e OW2 PvP Beta Analysis). — [Weekly Recall](https://overwatch.blizzard.com/en-us/news/24214498); [OW2 Beta Analysis](https://overwatch.blizzard.com/en-us/news/23787377/overwatch-2-pvp-beta-analysis-how-data-and-community-feedback-inform-game-balance/)
  - mudanças em nível de função (role passives) mantêm a identidade dos papéis;
  - o weighted usage rate mede o herói contra os outros da **mesma função**.
- **Supercell [P]:** — [Game Developer, Engblom](https://www.gamedeveloper.com/design/-i-clash-royale-i-s-card-balancing-guru-leans-less-on-metrics-more-on-design-intuition)
  - cada carta precisa de um propósito claro e de situações em que entregue grande valor;
  - cartas novas devem preencher lacunas de jogo, "not exist only to make money";
  - cartas antigas devem preservar a identidade.
- **Riot, 2025, via imprensa [B]:** o lead Phroxzon chamou counters "frustrantes" como Mel de parte do "secret sauce" de LoL. Leituras de imprensa veem nisso uma volta a kits com bordas mais afiadas. É interpretação. — [PCGamesN](https://www.pcgamesn.com/league-of-legends/phroxzon-debate-mel-balance)

### Inferences

**Checklist de kit** (inferência que reúne Riot, Blizzard e Supercell):
1. **Papel:** que lacuna o personagem ou classe preenche? Se nenhuma, ele não deveria existir.
2. **Fantasia:** a força dele deve "parecer overpowered" na situação certa.
3. **Fraqueza:** declarada e moderada.
4. **Contrajogo:**
   - tático, proporcional ao impacto;
   - estratégico, via itens, composição e mapa.
5. **Clareza:** silhueta e animação legíveis.
6. **Métricas:** win rate sem mirror na faixa de 45–55% por tier; ban rate como sinal de frustração; uso ponderado dentro da função.

**Atributos e builds** (inferência; sem fonte lida):
- Atributos devem ter curvas de custo próprias (GBC 3) e retornos decrescentes para evitar "dump stat" ou "all-in".
- Sinergias multiplicativas (dano × velocidade × crítico) explodem mais rápido que aditivas. Teste combinações extremas em simulação.

**Contextos e sensações:**

| Contexto | Sensação | Técnica | O que quebra | Como testar |
|---|---|---|---|---|
| Hero shooter, MOBA | Justiça e domínio | Kits com forças e fraquezas, contrajogo em duas camadas, identidade de função | Herói sem resposta (frustração); herói inútil | Ban rate, win rate sem mirror, entrevistas |
| RPG de classes, PvE cooperativo | Pertencimento ao grupo | Papéis (tank, cura, dano, suporte), sinergia de grupo | Papel redundante ou obrigatório demais | TTK e falhas de grupo por composição |
| Roguelike | Descoberta de builds | Sinergias entre itens e personagem | Build única dominante | Distribuição de vitórias por arquétipo |
| Customização cosmética | Expressão | Cosméticos sem poder; clareza preservada | Skin que reduz a legibilidade = pay-to-win | Teste de leitura visual com skins |

### Gaps
- Não li fonte primária sobre atributos e builds de RPG (D&D, Diablo, PoE passive tree) nem sobre customização de personagem como sistema.
- Faltam GDC talks de design de heróis (Overwatch, Valorant) com texto acessível.
- Para Roblox, não achei análise de classes em anime fighters. Só existem guias de tier list.

## Camada Roblox: gêneros, rebirth, persistência de dados e regras de monetização

### Takeaway
- **[oficial Roblox]** A Roblox não publica guia de rebirth ou de progressão de simulador. A documentação de game design traz só o conceito de "progression engine".
- **[oficial Roblox]** As regras duras estão em monetização:
  - itens aleatórios pagos (direta ou indiretamente) exigem chances numéricas antes da compra, inclusive o efeito de pity e boosts de sorte;
  - é obrigatório usar PolicyService para bloquear usuários inelegíveis;
  - é proibido pressionar menores;
  - timers removíveis ou adiantáveis são desaconselhados.
- **[oficial Roblox]** Para mudanças de balanceamento em dados persistentes, o DataStore guarda versões por 30 dias (uma por chave por hora UTC). Migrações de esquema são responsabilidade do criador.

### Cited Findings

**Itens aleatórios pagos [oficial Roblox] [P]** — [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items) (sem data na página; ©2026)
- **Abrangência:** qualquer resultado aleatório comprado com Robux ou com moeda comprada com Robux. Inclui ovos, rodas, baús, poções e scrolls de melhoria, combinações, boosts de sorte, pity e rate-up.
- **Exibição das chances:**
  - mostrar todos os resultados com chance numérica em %, somando 100%, antes da compra;
  - arredondamento só com o aviso padrão;
  - um ícone (i) sozinho não basta; use "Info" ou "Details".
- **Atualização dinâmica:**
  - se um resultado só pode ser ganho uma vez, as chances restantes se atualizam;
  - itens que melhoram chances precisam do efeito numérico explicado antes da compra, e "The new odds… must also be dynamically updated when these items are active".
- **Exceção:** recompensas aleatórias ganhas só jogando, sem gastar Robux nem moeda paga, não exigem divulgação.
- **Usuários inelegíveis:** chamar `PolicyService:GetPolicyInfoForPlayerAsync()` e checar `ArePaidRandomItemsRestricted` e `IsPaidItemTradingAllowed`. As opções são:
  - via grátis;
  - ordem fixa divulgada;
  - venda direta pelo valor esperado (exemplo: espada com 5% de chance numa caixa de 10 Robux custa 200 Robux);
  - ocultar o item;
  - bloquear a compra;
  - tirar o usuário da área.
  - Também é proibido permitir troca dos resultados para esses usuários.

**Monetização [oficial Roblox] [P]** — [Monetization](https://create.roblox.com/docs/production/monetization)
- **Transparência e descontos:**
  - produtos "transparent, honest, and user-friendly";
  - descontos reais (item sempre "em promoção" não conta);
  - sem escassez falsa e sem timer que reinicia.
- **Menores:** nada de mensagens urgentes; usar "View Item" em vez de "GET IT NOW".
- **Não recomendado na Roblox:** "appointment mechanics and timers which can be removed or brought forward", porque encerram a diversão cedo.
- **Developer products e compras:** developer products são compras repetíveis, e boosts são citados como uso típico. A Roblox não registra compras automaticamente; o criador deve guardar em DataStore.
- **Pay-to-win:** a página não tem regra explícita sobre pay-to-win nem vantagem competitiva paga.

**Persistência e versionamento [oficial Roblox] [P]** — [Versioning, listing, and caching](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching)
- **O que vira versão:**
  - SetAsync, UpdateAsync e IncrementAsync criam versões;
  - "Successive writes to a key in the same UTC hour permanently overwrite the previous data", ou seja, uma versão por hora por chave;
  - versões antigas expiram 30 dias depois de serem sobrescritas; a mais recente nunca expira.
- **Rollback após uma mudança ruim:**
  1. ListVersionsAsync em ordem decrescente, com tempo máximo antes da mudança;
  2. GetVersionAsync na versão encontrada;
  3. SetAsync com os metadados;
  4. verificar com GetAsync com UseCache = false.
- **Cache e snapshots:** GetAsync faz cache de 4 s. Tire um snapshot via Open Cloud antes de publicar mudanças de lógica; os snapshots são diários.
- Guarde os dados do jogador numa só chave se couberem em 4 MB. Há ferramenta beta de migração para DataStore2 e para o "Berezaa method". [B] — [Best practices](https://create.roblox.com/docs/cloud-services/data-stores/best-practices); [DevForum](https://devforum.roblox.com/t/datastores-migration-packages-for-the-berezaa-method-and-datastore2-module-public-beta/3631514)
- Para mudar o esquema sem perder dados, um script externo lê cada entrada, converte e regrava. [B] — [Open Cloud usage guide](https://create.roblox.com/docs/cloud/guides/usage-data-stores)

**Core loop [oficial Roblox] [P]**
- Só o conceito de "progression engine"; nada sobre simulador, tycoon, tower defense, rebirth ou duração de sessão. — [Core loops](https://create.roblox.com/docs/production/game-design/core-loops)

**Gêneros Roblox [observação da comunidade] [B]** — [DevForum: simulator formulas](https://devforum.roblox.com/t/simulator-formulas/853976); [DevForum: scaling](https://devforum.roblox.com/t/proper-scaling-of-statscurrency-and-prices-for-a-simulator-game/1354994); [Military Base Tycoon notes](https://devforum.roblox.com/t/military-base-tycoon-patch-notes)
- Custo de rebirth exponencial ("price = steepness ^ rebirth").
- Multiplicador linear por rebirth (exemplo: Rebirth N dá ×(N+1)).
- Drenos de fim de jogo para tokens de rebirth (exemplo: até +5% de cash a partir de 50 rebirths).
- Rebirth processado **no servidor** para evitar exploit.
- Tower defense e anime: banners rotativos, pity de 50 a 400 tiragens, rerolls de trait como dreno. Ver a seção 3.5. [S/B]

### Inferences
- **Rebirth em simulador ou tycoon** é o prestígio de Pecorella com outra roupagem: custo exponencial mais multiplicador. A combinação comum de multiplicador **linear** com custo **exponencial** faz cada rebirth valer relativamente menos. Isso exige outra camada (zonas novas, pets, tokens de rebirth) para manter a sensação de crescimento. Inferência que junta a comunidade e Pecorella III.
- **Mudança de balanceamento com dados salvos:**
  - inclua `schemaVersion` no blob do jogador e migre de forma preguiçosa (lazy) ao carregar;
  - nunca reduza valores salvos sem compensação comunicada;
  - tire snapshot antes de publicar e saiba que o rollback só alcança 30 dias e uma versão por hora.

  O padrão `schemaVersion` é inferência e prática comum; a documentação só fala em migrar esquema.
- **Boosts pagos (sorte, XP):**
  - boost de sorte em gacha pago conta como "probability modifier" e exige chances dinâmicas;
  - boost de XP ou moeda não tem regra explícita de pay-to-win;
  - o espírito da página (justo, sem pressão a menores) recomenda deixá-lo fora de PvP competitivo.
- **Público jovem (maioria em Roblox):**
  - recompensas frequentes e legíveis;
  - chances claras;
  - sem timers de pressão;
  - partidas curtas (Schreiber: jogos mais curtos para público jovem).

### Gaps
- Não há documentação oficial da Roblox sobre progressão de simulador, tycoon ou tower defense, nem sobre rebirth. Tudo isso é observação da comunidade.
- Não achei regra oficial explícita sobre pay-to-win ou vantagem competitiva paga na Roblox. Vale buscar nos Community Standards e no "Experience Guidelines" (maturidade).
- Não confirmei se existe GetVersionAtTimeAsync: a página lida não o menciona.
- As páginas da Roblox lidas não têm data de atualização; só ©2026.
- Não achei dados públicos (Roblox ou terceiros confiáveis) sobre a duração típica de sessão por gênero para calibrar o ritmo.
