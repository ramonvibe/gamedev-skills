# 3.13 Mecânicas por gênero (núcleo agnóstico de engine + camada Roblox)

> Data de corte: dezembro de 2026. Rótulos de acesso usados em cada achado:
> **[primária lida]** página oficial ou do próprio autor, lida por fetch (o texto chegou via extração automática, não por leitura humana integral);
> **[secundária lida]** jornalismo ou blog de terceiros lido por fetch;
> **[snippet]** só resumo de resultado de busca, não lido. Não é fato confirmado e deve ser verificado antes de virar regra numa skill;
> **[histórico]** material com mais de 3 anos ou anterior a mudanças conhecidas de plataforma.
> Tudo em "Inferências" é síntese do pesquisador ou conhecimento de design geral **não verificado nesta pesquisa**. A skill pode usar como hipótese de partida, nunca como valor canônico.
> Jogos citados servem só como exemplos de princípio. Não se sugere copiar nenhum deles.

## Pergunta 1: Loop central, mecânicas definidoras e parâmetros ajustáveis por gênero (núcleo agnóstico)

### Takeaway
Só alguns gêneros têm parâmetros publicados por quem os fez: idle/incremental (fórmulas de custo exponencial e prestígio), plataforma de precisão (janelas de perdão), deckbuilder roguelike (métricas de pick rate e win-deck rate), luta (vocabulário de frame data) e ritmo (janelas de julgamento em ms, só de implementações individuais). Nos demais gêneros a pesquisa achou princípios e nenhum número confiável. A skill deve tratar valores numéricos como pontos de partida ligados a um jogo específico, nunca como padrão do gênero.

### Cited Findings

**Idle / incremental (a base mais bem documentada)**
- O custo do próximo gerador cresce exponencialmente com a quantidade possuída: `custo_próx = custo_base × taxa^possuídos`. A produção cresce linearmente: `produção = (produção_base × possuídos) × multiplicadores`. [primária lida, 2016, histórico, mas é a referência canônica] — [Pecorella, The Math of Idle Games Part I (Game Developer/Kongregate)](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-i)
- Exemplo com contexto: na barraca de limonada de AdVenture Capitalist, taxa de crescimento = 1,07, custo base ≈ 3,738 e produção base = 1,67/s. Multiplicadores x2 entram em 25 e 50 unidades. Esse valor vale para um gerador de um jogo e não é padrão do gênero. [primária lida, histórico] — [Pecorella Part I](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-i)
- Crescimento exponencial sempre alcança o polinomial, por isso o começo é rápido e depois desacelera. O balanceamento decide *quando* a parede chega. A fórmula de compra em lote é `custo = b × r^k(r^n − 1)/(r − 1)` e o máximo acessível é `floor(log_r(c(r−1)/(b×r^k) + 1))`. As duas quebram se custos ou expoentes mudarem ao longo do jogo. [primária lida, histórico] — [Pecorella Part I](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-i)
- Modo de falha: o gerador mais novo domina e os antigos viram irrelevantes, então as decisões deixam de importar. A correção é variar os limiares de multiplicador por gerador, para que a prioridade mude entre geradores. [primária lida, histórico] — [Pecorella Part I](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-i)
- Fórmulas de moeda de prestígio publicadas, com o ganho de ganhos necessário para dobrar a moeda:

  | Jogo | Fórmula | Ganhos para dobrar a moeda |
  |---|---|---|
  | Realm Grinder | `p = (√(1+8·c_max/10¹²) − 1)/2` | ~4x |
  | AdVenture Capitalist | `p = 150·√(c_vida/10¹⁵)` | ~3–4x |
  | Cookie Clicker | `p = ∛(c_vida/10¹²)` | ~8x |
  | Egg, Inc. | `Δp = (c_run/10⁶)^0,14` | ~128x |

  A maioria dos prestígios usa expoentes fracionários (raiz quadrada ou cúbica), não logaritmo verdadeiro. [primária lida, histórico] — [Pecorella, Part III](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-iii)
- Há duas famílias de prestígio. Sistemas baseados em ganhos de vida ou máximos exigem avançar além da run anterior. Sistemas "desde o reset" tratam cada run de forma independente e precisam de curvas muito mais achatadas. Se não forem achatadas, incentivam resets repetidos no mesmo ponto. O Egg, Inc. usa uma curva achatada para empurrar ao jogo ativo e limita o ganho offline a 2 h. [primária lida, histórico] — [Pecorella Part III](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-iii)
- Conselho do autor: deixar os ciclos de prestígio "irregulares" (trechos rápidos e lentos), usar planilhas como guia aproximado e não como simulação, e descobrir onde está a diversão do jogo (desbloquear features, conquistas ou otimizar o prestígio). O modelo de exemplo tem o primeiro prestígio por volta de 120 min, que é dado de modelo e não recomendação. [primária lida, histórico] — [Pecorella Part III](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-iii)
- As planilhas do autor estão em kon.gg/idle-math-spreadsheets. As palestras GDC relacionadas são "Idle Games: Mechanics and Monetization" (2015), "Idle Chatter" (2016) e "Quest for Progress" (GDC Europe 2016). [snippet] — [GDC Vault, Quest for Progress](https://gdcvault.com/play/1023876/Quest-for-Progress-The-Math)

**Plataforma de precisão**
- Técnicas de perdão em Celeste: coyote time; jump buffering (o pulo sai no frame exato do pouso); gravidade 0,5x no ápice enquanto o pulo está segurado; correção de quina no pulo e no dash; "pop" em plataformas semissólidas; o momento de plataformas móveis guardado por "alguns frames"; wall jump a até 2 px da parede (1/4 de tile em resolução de 320×180); super wall jump a ~5 px ("acho", segundo a autora); e reembolso de stamina quando o jogador converte o tipo de pulo depois do fato. A justificativa é deixar "tudo um pouco a favor do jogador". [primária lida] — [Maddy Thorson, Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)
- A autora diz que não inventou nenhuma dessas técnicas, porque são convenções do gênero. Uma wiki de fãs fala em 5 frames de coyote time. [snippet; o valor em frames não vem da autora] — [GameSpot](https://www.gamespot.com/articles/celeste-dev-explains-how-they-made-their-game-feel/1100-6474775/)

**Deckbuilder / roguelike de cartas**
- Métricas centrais de Slay the Spire: pick rate (com que frequência a carta é escolhida quando oferecida) e presença em decks vencedores. Pick rate muito baixo quer dizer que a carta "basicamente não existe no jogo". A equipe também media o dano médio sofrido por inimigo. [secundária lida, 2018, histórico] — [Game Developer, How Slay the Spire's devs use data](https://gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder)
- Princípios da mesma fonte:
  - Cartas eram adicionadas em lotes para formar arquétipos e depois refinadas uma a uma. A equipe aceitava descartar arquétipos inteiros.
  - Combo infinito é "a coisa número 1 que tentamos tornar muito rara". O caso Dual Wield passou de "duplica o topo do deck" para "qualquer carta da mão" e depois para "só Skills".
  - Num jogo single-player os decks não precisam ser equilibrados entre si, então dá para priorizar diversão.
  - O feedback qualitativo vinha por um bot do Discord, e um post bem argumentado vale mais que muitos pedidos de nerf.
  - Os dashboards foram de 3 gráficos para mais de 90.

  [secundária lida, histórico] — [Game Developer](https://gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder)
- Na palestra GDC 2019, a meta de balanceamento era "toda carta tem seu lugar", com viabilidade em vez de poder igual. O mesmo vale para relíquias, eventos e monstros. [snippet] — [GDC 2019 news](https://gdconf.com/news/learn-slay-spires-successful-metrics-driven-approach-game-balancing-gdc-2019)

**Tower defense**
- Estrutura analisada em Kingdom Rush:
  - Quatro torres base com papéis distintos: rápida e barata, dano mágico que ignora armadura, dano em área e bloqueio corpo a corpo.
  - Cada upgrade final tem um ponto cego deliberado.
  - Pontos de construção limitados impedem spam.
  - Caminhos divididos forçam dividir dinheiro.
  - Inimigos voadores ignoram bloqueio.
  - Ondas iniciais ensinam.
  - Há uma onda-clímax designada.
  - Ondas tardias punem depender de um tipo de torre só.
  - Fases de respiro dão pausas na campanha.

  [secundária lida, blog de 2013, histórico] — [David Harlow, Kingdom Rush – the wonderful Campaign level design](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Alavancas de economia na mesma análise:
  - Chamar a onda mais cedo troca segurança por ouro bônus e recarga de magia.
  - Inimigo que escapa ainda paga recompensa mas custa vidas.
  - Inimigos invocados não pagam ouro, o que impede farm.
  - Magias com recargas muito diferentes: 80 s e 10 s.

  [secundária lida, histórico] — [Harlow](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- Cada torre pode ser melhorada três vezes antes de escolher entre dois upgrades finais. [snippet, Wikipedia] — [Kingdom Rush (Wikipedia)](https://en.wikipedia.org/wiki/Kingdom_Rush)

**Luta**
- Vocabulário e relações de frame data:
  - Um golpe tem startup, ativo e recuperação.
  - Hitstun costuma ser maior que blockstun, então um golpe pode ser seguro no acerto e punível na defesa.
  - Um link funciona quando o hitstun é maior que a recuperação mais o startup seguinte.
  - Golpes rápidos e curtos tendem a ser "plus" e golpes lentos e longos tendem a ser "minus".
  - Golpes de alto dano costumam ser inseguros na defesa.
  - Golpe rápido e longo precisa de um custo.
  - Para evitar infinitos, golpes tardios da cadeia não devem voltar para os iniciais, e pushback e recuperação servem de freio.

  [secundária lida, blog de designer] — [critpoints, Frame data patterns that game designers should know](https://critpoints.net/2023/02/20/frame-data-patterns-that-game-designers-should-know)
- A convenção da Capcom conta o primeiro frame ativo dentro do startup. [snippet] — [Capcom SFV column](https://game.capcom.com/cfn/sfv/column/131432?lang=en)

**Ritmo**
- Não existe padrão de janela de julgamento. Exemplos de implementações isoladas:
  - Perfect 45 ms e Great 90 ms.
  - Perfect 20, Great 50, Good 100 ms; acima disso é miss (tutorial).

  Boas práticas citadas: a posição do áudio é a única fonte de verdade do relógio; janelas devem ser dados ajustáveis; deve haver calibração de latência por dispositivo; não se deve alterar janelas silenciosamente conforme o desempenho. [snippet, fontes de tutorial/dev] — [DEV, fair rhythm judgement windows](https://dev.to/skywalker_2de7de5f97df567/building-fair-rhythm-game-judgement-windows-in-javascript-1og9); [Wireframe, latency](https://wireframe.raspberrypi.com/articles/latency-what-it-is-and-how-to-minimise-it)

**Battle royale**
- Características centrais segundo o criador de PUBG: mapa grande e aberto com zona jogável que muda dinamicamente; dano incremental fora do círculo; o círculo final pode cair em qualquer lugar, então o level design é mínimo e "realista" em vez de arenas fechadas; loot e círculo aleatórios, com a aleatoriedade se equilibrando ao longo de muitas partidas. A forma circular veio porque quadrados eram difíceis de programar. [snippet] — [Unreal Engine developer interview](https://www.unrealengine.com/developer-interviews/playerunknown-s-battlegrounds-takes-aim-at-the-battle-royale-crown); [Game Developer, PUBG maps](https://gamedeveloper.com/design/designing-the-giant-battle-royale-maps-of-i-playerunknown-s-battlegrounds-i-)
- Não achei fórmula oficial de tempo de encolhimento ou de spawn de loot. [lacuna confirmada pela busca]

**Terror**
- Nove lições de Thomas Grip (Frictional):
  1. O terror em si não é prazeroso, e jumpscare sozinho irrita.
  2. O jogador tenta "otimizar o medo para longe".
  3. Sustos sozinhos não fazem o jogo, e "menos é mais".
  4. Gameplay muito divertida compete com o medo, por isso cortar combate e loot aumentou a tensão em Amnesia.
  5. A narrativa faz o jogador reinterpretar espaços e assustar a si mesmo.
  6. O mundo precisa parecer real, e glitches quebram a imersão.
  7. Manter vago, com saúde ou sanidade pouco explícitas.
  8. O jogador precisa de um papel definido.
  9. Agência, ou seja, escolhas voluntárias e incertas, aumenta a ansiedade.

  [primária lida, 2019] — [Frictional Games, 9 Years, 9 Lessons on Horror](https://frictionalgames.blogspot.com/2019/10/9-years-9-lessons-on-horror.html?m=1)

**Roguelike / roguelite**
- Dead Cells (palestra GDC 2019 "What the F*n!?") apresentou "trapaças" a favor do jogador para ser hardcore sem rage-quit, permadeath "modernizada", progressão metroidvania sem backtracking, e controle e travessia sem ajudas. [snippet] — [GDC news, Dead Cells](https://gdconf.com/news/get-game-design-tips-and-tricks-dead-cells-dev-gdc-2019); [Game Developer video](https://gamedeveloper.com/design/video-how-cheating-and-making-player-life-easier-helped-i-dead-cells-i-shine)
- Hades foi pensado como "roguelike narrativo". O gênero recompensa conhecimento de tentativas fracassadas, e a Supergiant fez disso o centro da narrativa, usando a estrutura de runs para dosar revelações. [snippet] — [Game Developer, Hades narrative rewards](https://gamedeveloper.com/design/how-supergiant-weaves-narrative-rewards-into-i-hades-i-cycle-of-perpetual-death)

**4X / estratégia**
- Soren Johnson (postmortem de Old World, GDC 2022): o late game se arrasta por volume de decisões, e decisões frequentes raramente são interessantes. A equipe escondeu mecânicas fortes atrás de leis de late game em vez de cortá-las, e defendeu "um custo para cada ação". [snippet] — [Game Developer press, Old World postmortem](https://www.gamedeveloper.com/press-release/soren-johnson-delivers-my-elephant-in-the-room-an-old-world-postmortem-at-gdc-2022); [designer-notes.com](https://www.designer-notes.com/2023/03)
- Um resumo de fórum atribui a Johnson a ideia de que 4X baseado em conquistar mapa tem efeito "bola de neve" inerente. [snippet secundário de fórum; não promover] — [CivFanatics](https://forums.civfanatics.com/threads/old-world-designer-notes-11-soren-johnson-on-the-game-end.673707/post-16170509)

**Corrida**
- Em kart, os itens vêm de distribuições ponderadas pela situação na corrida. Segundo a wiki, Mario Kart 8 usa a distância até o líder. Uma análise de fãs diz que Mario Kart World voltou a usar posição. Não há confirmação oficial. [snippet] — [MarioWiki MK8 item distributions](https://www.mariowiki.com/Mario_Kart_8_item_probability_distributions); [Nintendo Soup](https://nintendosoup.com/?p=274466)
- Rubber banding como requisito de design, porque o líder não pode errar sem ser ultrapassado. [snippet] — [Game Developer, Rubber banding as a design requirement](https://gamedeveloper.com/design/rubber-banding-as-a-design-requirement)

### Inferências
(Síntese do pesquisador e conhecimento geral de design, **não verificado nesta pesquisa**. Use como hipótese de partida.)

| Gênero | Loop central | Parâmetros que se ajustam | Falhas típicas |
|---|---|---|---|
| Plataforma | ler obstáculo → executar → morrer ou avançar → checkpoint | altura e duração do pulo, gravidade de subida e descida, controle aéreo, coyote time, buffer, distância de checkpoint, tempo de respawn | pulo "flutuante", respawn lento, punir sem ensinar, câmera que esconde o pouso |
| Corrida | largar → disputar posição → otimizar trajetória → resultado | aceleração, velocidade máxima, drift, catch-up (rubber band ou itens), largura de pista, duração da volta | líder inalcançável, catch-up que anula a habilidade, colisões injustas por lag |
| Esporte | posse → construir jogada → finalizar → reiniciar | velocidade relativa, assistências de passe e chute, duração da partida, tamanho do time | IA de companheiros burra, "meta" de uma jogada só |
| Ritmo | ouvir → antecipar → acertar no tempo → feedback e pontuação | janelas de julgamento, offset, densidade de notas, perdão de combo | latência não calibrada, chart que não segue a música |
| Cartas / deckbuilding | escolher carta → montar sinergia → resolver encontro → recompensa | tamanho de mão e deck, energia, raridade, frequência de remoção de carta, oferta de 3 escolhas | infinitos, arquétipo dominante, cartas mortas (pick rate baixo) |
| Tower defense | planejar → posicionar → onda → recompensa → upgrade | custo e DPS por tipo, alcance, slots, composição de onda, ouro por kill, vidas | uma torre resolve tudo, ondas sem variação de resistência, falta de leitura do caminho |
| RTS | coletar → construir → produzir → combater → expandir | taxa de coleta, tempo de build, contadores, APM exigido | snowball precoce, macro ou micro excessivo para o público |
| 4X | explorar → expandir → explorar recursos → exterminar | custo de expansão, ritmo de pesquisa, condições de vitória | late game arrastado, bola de neve, microgestão |
| Roguelike/lite | run → escolhas sob risco → morte → meta-progressão → nova run | duração da run, densidade de escolhas, poder da meta-progressão, variância | meta-progressão que substitui a habilidade, runs longas demais, RNG que decide a run cedo |
| RPG | missão → combate ou exploração → XP e loot → build | curva de XP, escala de dano, raridade de loot, economia | grind sem decisão, builds dominantes, inflação |
| Luta | neutro → abertura → combo → reset ou oki | frame data, dano por combo, meter, hitbox e hurtbox | infinitos, golpe sem risco, netcode ruim |
| FPS/TPS | localizar → posicionar → atirar → sobreviver ou respawn | TTK, recuo, dispersão, mobilidade, respawn, tamanho do mapa | TTK baixo demais (sem reação) ou alto demais (sem impacto), spawn kill |
| Terror | explorar → antecipar → ameaça → fuga ou alívio | frequência de sustos, recursos escassos, visibilidade, som | ameaça previsível, combate forte demais, excesso de sustos |
| Idle | gerar → comprar gerador → multiplicador → parede → prestígio | taxa de custo, multiplicadores, curva de prestígio, limite offline | gerador novo domina, parede sem perspectiva, números sem significado |
| Visual novel | ler → escolher → consequência → rota | número de ramificações, sinalização de escolha, ritmo do texto | escolhas cosméticas sem aviso, paredes de texto |
| Metroidvania | explorar → bloqueio → habilidade → reabrir áreas | gating por habilidade, mapa, backtracking, atalhos | perder-se sem pista, backtracking vazio |
| MOBA | farm → nível e itens → teamfight → objetivo → base | duração da partida, ouro e XP por lane, tempo de respawn, kit de heróis | snowball, partidas longas demais, toxicidade |
| Battle royale | pousar → lootear → rotacionar → combater → círculo final | ritmo de encolhimento, dano da zona, densidade de loot, número de jogadores | tempo morto longo, loot que decide a partida, fim anticlimático |
| Party | minigame curto → placar → próximo | duração, aleatoriedade vs. habilidade, catch-up | regras pouco claras, vencedor óbvio cedo |
| Educativo | desafio → aplicar o conceito → feedback → domínio | dificuldade adaptativa, frequência de feedback | "chocolate com brócolis" (aprender não é a mecânica) |

- Padrão transversal: os gêneros mais bem documentados (idle, deckbuilder, plataforma) compartilham "medir, então ajustar com dado e sensação". Isso vem da equipe de Slay the Spire e da postura de Celeste de deixar o jogo um pouco a favor do jogador, que também aparece nas "trapaças" de Dead Cells.

### Gaps
- Sem fonte primária lida para RTS, MOBA, metroidvania, visual novel, party, educativo, esporte, FPS (TTK) e RPG. As linhas da tabela para esses gêneros vêm só do conhecimento do pesquisador.
- Valores de coyote time em frames não estão na fonte primária de Celeste.
- Os parâmetros de zona de BR não têm fonte oficial.
- As janelas de julgamento de ritmo são só exemplos isolados.
- Os vídeos e slides do GDC Vault (Slay the Spire, Dead Cells, Idle) estão bloqueados ou não foram lidos.

## Pergunta 2: Convenções esperadas, o que pode ser quebrado, hibridização e erros comuns

### Takeaway
As fontes mostram que quebrar convenções funciona quando o jogo compensa a perda. Hades transformou a morte em avanço narrativo, Dead Cells tirou o backtracking do metroidvania e Frictional tirou o combate do terror. O erro mais citado entre gêneros é deixar uma opção dominante (gerador mais novo, carta infinita, torre única) ou deixar que a mecânica divertida apague a emoção-alvo.

### Cited Findings
- **Convenção quebrável com compensação (roguelite):** Hades não devolve o jogador "à tela de título". Usa a run para avançar personagens e narrativa. [snippet] — [Game Developer, Hades](https://gamedeveloper.com/design/how-supergiant-weaves-narrative-rewards-into-i-hades-i-cycle-of-perpetual-death)
- **Híbrido roguelike + metroidvania:** Dead Cells evitou backtracking e trouxe habilidades de estilo metroidvania para dentro de runs com permadeath. [snippet] — [GDC news](https://gdconf.com/news/get-game-design-tips-and-tricks-dead-cells-dev-gdc-2019)
- **Expectativa vs. emoção (terror):** gameplay "divertida demais" neutraliza o medo, e a convenção de combate pode ser cortada. A convenção de mostrar o monstro também pode ser quebrada, porque o medo está na antecipação. [primária lida] — [Frictional, 9 Lessons](https://frictionalgames.blogspot.com/2019/10/9-years-9-lessons-on-horror.html?m=1)
- **Convenção de gênero como "dívida" (plataforma):** a autora de Celeste diz que não inventou nenhuma das técnicas de perdão. São expectativas implícitas dos jogadores do gênero. [primária lida] — [Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)
- **Erro: opção dominante.**
  - No idle, o gerador mais novo torna os antigos irrelevantes. [primária lida, histórico] — [Pecorella I](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-i)
  - No deckbuilder, os infinitos. [secundária lida] — [Game Developer, StS](https://gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder)
  - No TD, depender de um tipo de torre deixa armadura e resistência mágica sem resposta, e a torre "Sorcerer" é considerada forte demais. [secundária lida, histórico] — [Harlow](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- **Erro: excesso de decisões rotineiras (4X):** decisões frequentes raramente são interessantes. [snippet] — [designer-notes.com](https://www.designer-notes.com/2023/03)
- **Catch-up em corrida é controverso:** jogadores percebem o sistema de itens ponderado como "armado" contra o líder. [snippet, fontes de baixa autoridade] — [cheatcc](https://www.cheatcc.com/articles/why-mario-kart-s-rubber-band-ai-feels-rigged-not-just-hard/); [Medium, Mario Kart Tour](https://medium.com/game-design-post/mario-kart-tours-rubber-banding-is-at-odds-with-its-monetisation-1f5b43909348)
- **Erro: modelo ≠ comportamento real (idle):** modelos de planilha não preveem bem quando o jogador vai resetar. [primária lida, histórico] — [Pecorella III](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-iii)
- **Erro: mundo que "quebra" (terror):** exploits e glitches destroem a imersão necessária ao medo. [primária lida] — [Frictional](https://frictionalgames.blogspot.com/2019/10/9-years-9-lessons-on-horror.html?m=1)

### Inferências
- Uma regra prática para a skill: antes de quebrar uma convenção, nomeie a **função** que ela cumpre (por exemplo, o backtracking do metroidvania dá domínio do espaço) e diga o que substitui essa função.
- Híbridos comuns que uma skill pode listar como padrões (não verificados aqui): roguelite + deckbuilder, roguelite + metroidvania, TD + coleção (gacha), idle + RPG, BR + qualquer gênero de combate, simulador + tycoon (comum em Roblox), terror + party (sobrevivência assimétrica 1 vs. todos).
- O erro "opção dominante" aparece em três gêneros documentados com a mesma solução: medir uso e efeito (pick rate e win-deck rate), introduzir contra-pressão (inimigos resistentes, multiplicadores alternados) e tornar raro em vez de remover.

### Gaps
- Faltam fontes primárias sobre convenções de MOBA, FPS, party e educativo.
- Não há estudo acadêmico de taxonomia de gêneros lido nesta rodada.

## Pergunta 3: Subgêneros e contextos: sensação-alvo, técnicas, o que quebra e como testar

### Takeaway
As fontes dão sensação e técnica de forma explícita para três contextos. A plataforma de precisão busca dificuldade que parece justa, e isso vem de janelas de perdão invisíveis. O terror atmosférico busca dread, que vem de antecipação, vagueza e agência. O deckbuilder busca descoberta de sinergias, que vem de arquétipos medidos por pick rate. Para os outros contextos, o texto abaixo é inferência.

### Cited Findings
- **Plataforma de precisão, "difícil mas gentil":** técnicas de perdão que alargam janelas de tempo e posição. Quebra a sensação: perceber injustiça (morrer "no ar" ao sair da borda). [primária lida] — [Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)
- **Terror atmosférico, dread e ansiedade:** espaçar sustos, manter vago, papel definido, escolhas incertas. Quebram a sensação: excesso de sustos, otimização pelo jogador, gameplay "divertida demais", glitches. [primária lida] — [Frictional](https://frictionalgames.blogspot.com/2019/10/9-years-9-lessons-on-horror.html?m=1)
- **Deckbuilder roguelike, descoberta e sinergia:** arquétipos em lotes e eliminação de infinitos. Teste: telemetria de pick rate e presença em decks vencedores, mais feedback qualitativo marcado com tags. [secundária lida] — [Game Developer, StS](https://gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder)
- **Idle, "subir a escada":** prestígio dá sensação de poder e mantém os números administráveis. Teste: planilha como guia aproximado e observar quando jogadores resetam de fato. [primária lida, histórico] — [Pecorella III](https://www.gamedeveloper.com/design/the-math-of-idle-games-part-iii)
- **TD de campanha, maestria tática:** ensinar com as primeiras ondas, ter onda-clímax e fases de respiro. Teste: jogar a fase sem estrelas e sem upgrades meta como linha de base. [secundária lida, histórico] — [Harlow](https://www.gamedeveloper.com/design/kingdom-rush---the-wonderful-campaign-level-design)
- **Ritmo, "sincronia":** teste com calibração de offset por dispositivo. Em TV com sistema de som, a latência pode ser tão alta que a calibração sozinha não resolve. [snippet] — [DEV](https://dev.to/skywalker_2de7de5f97df567/building-fair-rhythm-game-judgement-windows-in-javascript-1og9)
- **Battle royale, justiça e tensão crescente:** aleatoriedade de loot e círculo que "se equilibra" ao longo de muitas partidas. [snippet] — [Unreal Engine interview](https://www.unrealengine.com/developer-interviews/playerunknown-s-battlegrounds-takes-aim-at-the-battle-royale-crown)

### Inferências
(Não verificado nesta pesquisa. Hipóteses de trabalho para a skill.)

| Contexto | Sensação-alvo | Técnicas que produzem | O que quebra | Como testar |
|---|---|---|---|---|
| Obby clássico / tower obby | progresso visível e "só mais um estágio" | checkpoints frequentes, dificuldade em serrote, estágios temáticos curtos | checkpoints esparsos, saltos com física inconsistente | heatmap de mortes por estágio, taxa de abandono por checkpoint |
| Runner | fluxo e velocidade | ritmo de obstáculos legível, aceleração gradual | obstáculo surgindo sem tempo de reação | medir o tempo entre o obstáculo aparecer e o impacto |
| Terror de perseguição (1 vs. todos) | pânico em grupo | assimetria de velocidade e informação, esconderijos | o monstro sempre vence ou nunca vence | taxa de vitória por papel |
| Terror de corredor / escape | tensão controlada | entidades com regras aprendíveis, recursos limitados | regras ilegíveis, susto repetido | entrevistas pós-sessão e taxa de morte por entidade |
| Luta "battlegrounds" | poder espetacular | moveset com cooldowns, efeitos grandes, ragdoll | stun-lock sem saída, golpe sem risco | win rate por kit, duração de combos |
| FPS arena | maestria mecânica | TTK médio, mapas com linhas de visão controladas | spawn kill, arma dominante | uso e eficiência de K/D por arma |
| Corrida arcade | "estou quase lá" | catch-up moderado, atalhos | catch-up que pune a habilidade | distribuição de margens de vitória |
| Party/minigame | riso e caos | regras ensináveis em segundos, rodadas curtas | regras confusas, vencedor decidido cedo | tempo até a primeira ação correta |
| Tycoon | construção e ownership | ver o patrimônio crescer fisicamente | parede de custo longa sem novidade | tempo entre unlocks |
| Simulador incremental | números subindo e coleção | multiplicadores, pets, rebirth | o gerador mais novo anula os anteriores | curva de tempo por rebirth |
| Roleplay/hangout | expressão e pertencimento | espaços com props, empregos, casas e veículos, emotes | falta de "verbos" sociais, mundo vazio | sessões por amigo, tempo em grupo |

- Método de teste transversal: definir a sensação em uma frase e, para cada técnica, uma métrica observável e uma pergunta de entrevista. Telemetria mostra comportamento e entrevista mostra sensação (como a equipe de Slay the Spire combinou dados e Discord).

### Gaps
- Não achei fonte primária sobre sensação e técnicas de obby, roleplay, battlegrounds, tycoon ou simulador como design. Só guias comerciais (snippets) descrevem os loops.

## Pergunta 4: Camada Roblox: gêneros nativos, loops, monetização conforme as regras, restrições técnicas e dados oficiais

### Takeaway
A Roblox mantém uma taxonomia oficial de gênero e subgênero baseada no **loop central, não no tema**. Por isso terror não é gênero oficial, e "Survival: 1 vs All / Escape" é o mais próximo. Os dados oficiais (2024 e 2025) apontam roleplay e simulação como líderes em busca, terror como o crescimento mais forte em 2024, e preferências por dispositivo: mobile favorece terror, escape e obby, enquanto PC favorece RPG e luta. Para monetização, a regra oficial mais concreta é divulgar odds de itens aleatórios pagos. Os dados de popularidade são em grande parte de 2024 e 2025 e devem ser tratados como datados.

### Cited Findings

**Taxonomia oficial (Creator Hub)** [primária lida] — [Roblox Docs, Experience genres](https://create.roblox.com/docs/production/publishing/experience-genres)
- Gêneros e subgêneros:
  - Action: Battlegrounds & Fighting, Music & Rhythm, Open World Action
  - Adventure: Exploration, Scavenger Hunt, Story
  - Education
  - Entertainment
  - Obby & platformer: Classic Obby, Runner, Tower Obby
  - Party & casual: Childhood Game, Coloring & Drawing, Minigame, Quiz
  - Puzzle: Escape Room, Match & Merge, Word
  - RPG: Action, Open World & Survival, Turn-based
  - Roleplay & avatar sim: Animal Sim, Dress Up, Life, Morph Roleplay, Pet Care
  - Shooter: Battle Royale, Deathmatch, PvE
  - Shopping
  - Simulation: Idle, Incremental Simulator, Physics Sim, Sandbox, Tycoon, Vehicle Sim
  - Social
  - Sports & racing: Racing, Sports
  - Strategy: Board & Card Games, Tower Defense
  - Survival: 1 vs All, Escape
  - Utility & other
- Definições oficiais relevantes:
  - Tycoon: "gerenciar um negócio ou base, frequentemente coletando dinheiro de droppers para upgrades".
  - Incremental Simulator: "ações repetitivas aumentam um contador, desbloqueando novas capacidades".
  - Idle: "pouco ou nenhum input".
  - 1 vs All: "papéis assimétricos, um é 'it'".
  - Tower Obby: "subir através de plataformas e obstáculos".
- Regras: escolher pelo propósito principal ou loop central; o gênero só pode ser trocado uma vez a cada 3 meses; a Roblox pode reclassificar o jogo, e existe apelação por universe ID. Os charts por gênero levam alguns dias para atualizar.
- O tema "horror" atravessa vários gêneros. A Roblox disse que pretendia expor temas em 2025. [snippet do anúncio no DevForum; não confirmei se isso foi implementado] — [DevForum, Introducing Improved Genres](https://devforum.roblox.com/t/introducing-improved-genres-and-new-subgenres/3173148)

**Dados oficiais de popularidade**
- **Julho de 2024** [primária lida, histórico, dados do 1º tri de 2024] — [Roblox Genre Insights](https://about.roblox.com/newsroom/2024/07/roblox-genre-insights-what-will-you-create-next)
  - Gêneros estabelecidos: roleplay/lifesim (Brookhaven com mais de 50 bi de visitas), battlegrounds/competição em times (BedWars com mais de 9 bi) e plataforma.
  - Terror com "crescimento extremamente alto" (DOORS com mais de 5 bi de visitas em ~2 anos).
  - Quatro oportunidades com volume de busca: open world action (14 mi buscas no tri), esportes (13,5 mi), direção e corrida (~12,5 mi) e "co-opetição social" (7,5 mi).
  - Conselhos:
    - Tornar o jogo multiplayer.
    - Em esportes, oferecer versões realistas e arcade e localizar (por exemplo, Brasil e futebol).
    - Em corrida, fazer PvP ou corridas em grupo grande.
    - Criar momentos compartilháveis (física engraçada, jumpscare, habilidades poderosas).
- **Dezembro de 2025, "Roblox Replay"** [primária lida] — [Roblox Newsroom, Replay: decoded search & style](https://about.roblox.com/newsroom/2025/12/roblox-replay-decoded-search-style)
  - Roleplay e simulação "lideram" as buscas, e buscas amplas por "horror" e "roleplay" são especialmente populares.
  - Buscas por terror sobem muito antes do Halloween.
  - Mobile favorece terror, escape e obby. Tablet favorece títulos criativos. Console favorece ação e licenciados. PC favorece experiências "complexas, guiadas por mecânicas", incluindo RPG e luta.
  - Nichos regionais: anime no Japão, "futebol" no Brasil, roleplay de serviços de emergência na Alemanha e "wall hop" na Indonésia e Filipinas.
  - Grow a Garden teve 21,6 mi de usuários simultâneos (julho) e Steal a Brainrot mais de 25 mi (setembro).
  - Mais de 50 mi de buscas por dia. Em 2024 os usuários jogaram em média 21 experiências por mês.
  - A metodologia de busca usou amostra de 1% entre 01/01 e 09/11/2025.
- **Resultados do 3º tri de 2026** (anunciados em 29/10/2026): receita de ~US$ 1,57 bi (+16% a/a), bookings de ~US$ 1,70 bi (−12% a/a), DAU de 138 mi (−9% a/a, +12% t/t) e 30,3 mi de pagantes únicos mensais (−16%). Não há quebra por gênero. [snippet de imprensa secundária; uma fonte diverge e cita −15% de DAU, que parece confundir com horas] — [GamesBeat](https://gamesbeat.com/roblox-grows-revenues-in-q3-by-16-but-stock-falls-in-after-hours-trading/); [gaming.net](https://gaming.net/roblox-q3-revenue-rises-16-as-bookings-fall-12-to-1-7-billion)
- **Dado de terceiros, não oficial:** Newzoo com Gamefam aponta "Roleplay & Avatar Sim" como o gênero dominante, com 116 mi de visitas diárias (início de 2021 a meados de 2025). [snippet, terceiro] — [GameDevReports, Newzoo Roblox 2025](https://gamedevreports.substack.com/p/newzoo-roblox-as-a-platform-in-2025)

**Monetização conforme as regras (oficial)**
- Itens aleatórios pagos, ou seja, comprados com Robux ou com moeda comprável por Robux (roletas, ovos, baús, boosts de sorte, pity, modificadores de probabilidade), exigem:
  - Mostrar todos os resultados com odds numéricas que somam 100% antes da compra, inclusive quando a compra é indireta (chaves, tickets).
  - Usar um botão descritivo para a lista quando ela não cabe na tela. Um "(i)" sozinho não basta.
  - Para usuários inelegíveis (via PolicyService): oferecer caminho gratuito ou ordem fixa e divulgada, e bloquear a troca dos resultados.
  - Recompensas obtidas jogando, sem gasto, não exigem divulgação.

  [snippet do resumo da página oficial; ler a página antes de codificar regras] — [Roblox Docs, Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items)
- Instrumentos: developer products (compra repetível), passes (compra única; repasse de 70% na própria experiência, segundo a página), assinaturas recorrentes e anúncios de vídeo recompensado (6–30 s, elegibilidade em expansão desde dezembro de 2025). [snippet] — [Roblox Docs, Monetize](https://create.roblox.com/docs/production/monetization); [DevForum, Ads for Creators recap](https://devforum.roblox.com/t/ads-for-creators-rdc-recap-and-what%E2%80%99s-next/3929106)
- Os Engagement-Based Payouts (Premium) foram substituídos pelo **Creator Rewards** a partir de 24/07/2025, com Daily Engagement Rewards e Audience Expansion Rewards (exige DAU médio de 100 no período de retenção de 60 dias). Uma página antiga ainda descreve o EBP como ativo, o que é um conflito provavelmente causado por página desatualizada. [snippet] — [DevForum, Introducing Creator Rewards](https://devforum.roblox.com/t/introducing-creator-rewards-earn-more-by-growing-the-community/3777628); [Roblox Docs, EBP](https://create.roblox.com/docs/production/monetization/engagement-based-payouts)
- Segundo um post de usuário, os Termos do Criador de abril de 2026 exigem cumprir leis sobre loot boxes, *dark patterns* e recursos potencialmente viciantes. Não li o texto oficial. [snippet] — [DevForum, Terms of Use April 2026](https://devforum.roblox.com/t/updates-to-the-roblox-terms-of-use-april-2026/4548394?page=2)
- Contexto regulatório, não regra da Roblox:
  - Um estudo da Universidade de Sydney (2026) examinou 15 jogos de maior receita e encontrou 14 práticas de monetização enganosas, injustas ou que induzem ao erro, envolvendo valor real, chance de recompensa e consequências de não gastar.
  - Houve audiência no Senado dos EUA em 2026 com depoimento crítico.

  [snippet] — [Univ. of Sydney news](https://www.sydney.edu.au/news-opinion/news/2026/05/17/inside-the-pay-to-play-world-of-roblox-targeting-children-.html); [Senate testimony PDF](https://www.judiciary.senate.gov/imo/media/doc/7ee48461-d814-439c-b127-18439c1095b1/2026-11-17-PM_Testimony_James_ed7bc575-5003-475f-b4bf-6b9a58f4204b.pdf)
- Novas regras de publicidade dentro de jogos: ferramentas de registro e rotulagem desde 15/04/2026, obrigatórias desde 04/05/2026. [snippet] — [PocketGamer.biz](https://www.pocketgamer.biz/roblox-to-take-cut-of-in-game-brand-deals-from-2027-under-new-advertising-rules)

**Maturidade de conteúdo (relevante para terror e luta)**
- Violência e elementos assustadores precisam ser declarados no Maturity & Compliance Questionnaire.
- Rótulos Minimal e Mild são elegíveis para Roblox Kids (5–8) e Roblox Select (9–15). Restricted é só para maiores de 18 verificados.
- Mudar o conteúdo exige refazer o questionário.
- Segundo um aviso no DevForum, experiências sem classificação ficam impossíveis de jogar depois de 30/09 (de 2025, pela data do post).

[snippet] — [Roblox Docs, Content maturity](https://create.roblox.com/docs/production/promotion/content-maturity); [DevForum, Unrated experiences](https://devforum.roblox.com/t/important-updates-unrated-experiences-and-changes-to-experience-pages/3899317)

**Restrições técnicas**
- Em abril de 2023, a Roblox abriu servidores de até **200 jogadores** para todos (no beta anterior chegava a 700).
- Fila de entrada por ordem de chegada para servidores cheios.
- Slots sociais reservados: até 20 em lugares com 100 ou menos jogadores, e até 20% do máximo acima de 100.

[primária lida, staff DevForum 2023, histórico; não confirmei o limite atual em 2026] — [DevForum, Experience Join Improvements](https://devforum.roblox.com/t/experience-join-improvements-server-size-join-queues-and-social-slots-reservations/2294621)
- Mobile:
  - Dispositivos de entrada têm limites apertados de memória e podem fechar por falta de memória, então reduzir memória amplia o público endereçável.
  - O Device Simulator do Studio não simula desempenho e infla a memória. Medir em hardware real com MicroProfiler e Developer Console e checar *thermal throttling* em sessões de 10–15 min.
  - Streaming reduz memória e tempo de entrada.
  - O Performance Dashboard mostra crashes por categoria de dispositivo.

[snippet do resumo de páginas oficiais] — [Roblox Docs, Design for performance](https://create.roblox.com/docs/performance-optimization/design); [Roblox Docs, Test on hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware)

**Loops nativos (observação da comunidade, não oficial)**
- Tycoon: ganhar → gastar → expandir, com droppers, esteiras e coletores. Rebirth reseta em troca de multiplicadores permanentes. No simulador, o dropper é substituído por uma ação direta de ganho e o jogo depende muito mais da camada de prestígio. Um template padrão de obby não segura o jogador depois da primeira sessão. [snippet; fontes comerciais com viés de marketing] — [creation.dev, tycoon](https://www.creation.dev/learn/how-to-make-tycoon-roblox); [generalistprogrammer, simulator](https://generalistprogrammer.com/tutorials/how-to-make-a-roblox-simulator-game)

### Inferências
- **Oficial vs. comunidade:** taxonomia, regras de odds, maturidade, Creator Rewards, servidor de 200 (2023) e os relatórios de 2024 e 2025 são oficiais. Os loops de tycoon e simulador, os "battlegrounds de anime" como padrão e os modelos de monetização por jogo vêm de observação da comunidade. A skill deve marcar essa diferença.
- **Ponte com o núcleo:** "Incremental Simulator" e "Tycoon" na Roblox são parentes diretos do idle. As fórmulas de Pecorella (custo exponencial, multiplicadores alternados, curva de prestígio) se aplicam ao *rebirth*, com o cuidado de que rebirth "desde o reset" pede curva achatada. "Battlegrounds & Fighting" pede frame data, cooldowns e risco por golpe, adaptados à latência de rede. "Survival 1 vs All / Escape" é onde mora o terror e pede as lições de Frictional, ajustadas para grupo, onde o medo vira tensão social e humor compartilhável. A Roblox cita jumpscares como "momentos compartilháveis".
- **Monetização segura (síntese):**
  - Preferir passes e produtos com valor claro.
  - Se houver ovos ou roletas pagas, divulgar odds antes de qualquer gasto, inclusive em moeda intermediária.
  - Oferecer caminho gratuito para usuários inelegíveis.
  - Não usar modal de Premium como paywall.
  - Evitar padrões que o estudo de Sydney critica (ocultar valor real, pressionar com consequências de não gastar). O endurecimento regulatório de 2026 sugere tratar isso como regra, não só boa prática.
- **Mobile primeiro para obby e terror:** o dado oficial de 2025 mostra mobile favorecendo terror, escape e obby. Esses gêneros precisam de controle por toque testado (pulo e câmera) e de orçamento de memória baixo. Luta e RPG complexos tendem a PC, então o mapeamento de habilidades para toque é um risco de design.
- **Tamanho de servidor por gênero (hipótese):** roleplay e hangout se beneficiam de servidores maiores com slots sociais. Terror e party funcionam com grupos pequenos. BR é limitado pelo teto do servidor e pela memória no mobile.

### Gaps
- Não confirmei o limite atual de jogadores por servidor em 2026. A fonte lida é de 2023.
- Não li as páginas oficiais de paid random items, monetização, performance e maturidade por inteiro. Tenho só resumos de busca.
- Não há dados oficiais por gênero de receita, DAU ou retenção em 2026. O resultado do 3º tri não quebra por gênero.
- Não achei regra oficial dedicada a "dark patterns" além da menção nos Termos (não lidos).
- Não há fonte oficial sobre o subgênero "anime battlegrounds" como estrutura de design. Só existe a categoria "Battlegrounds & Fighting".
- O Creator Rewards (regras do Daily Engagement) não foi verificado na página oficial.
