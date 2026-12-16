# Onboarding/FTUE (2.12) e rejogabilidade (2.13), com camada Roblox

**Corte:** 2026-12-04. Notas para a skill de onboarding e para a seção de rejogabilidade. O núcleo é independente de engine. Tudo o que é do Roblox fica na última seção.

**Rótulos de evidência (fonte + acesso)**
- **[PRIM-LIDA]** Fonte primária lida no texto completo: paper, slides do autor, doc oficial ou post oficial.
- **[DOC]** Creator Docs do Roblox, lido no repositório oficial [Roblox/creator-docs](https://github.com/Roblox/creator-docs), commit `8708297` de 2026-12-04. O link aponta para a página publicada equivalente. A data é a do snapshot, não a de cada página.
- **[DEVFORUM]** Post no DevForum lido por inteiro. A conta aparece na categoria de staff, mas a página não mostra o título de staff.
- **[SEC-LIDA]** Fonte secundária lida no texto completo, como matéria sobre uma palestra ou uma transcrição feita por fãs.
- **[SÓ-RESUMO]** Só vi abstract, título ou ementa.
- **[SNIPPET]** Só vi o trecho do resultado de busca. **Não é fato**: serve como pista para conferir antes de usar.
- **[INFERÊNCIA]** Conclusão minha a partir das fontes citadas.
- **(histórico)** Material de antes de 2020. Os princípios continuam úteis, mas números e plataformas podem estar datados.

Os jogos citados ilustram princípios. Nada aqui sugere copiar fase, sistema ou arte de nenhum deles.

---

## 2.12 Onboarding no núcleo: o que ensinar, como ensinar e como deixar o jogador experiente passar

### Takeaway
O melhor dado empírico disponível (Andersen et al., CHI 2012; mais de 45 mil jogadores) mostra que tutorial só se pagou no jogo mais complexo e incomum. Nesse jogo, o ensino no contexto foi melhor do que o ensino fora de contexto. Bloquear a liberdade do jogador não trouxe ganho, e um botão de ajuda sob demanda chegou a **piorar** progresso e tempo de jogo em um dos jogos. Na prática, o padrão que se repete em Valve, PopCap e Roblox tem cinco partes: ensinar fazendo, um conceito por vez, no momento em que ele é necessário, com pouco texto, e com dica adaptativa só para quem está travado.

### Cited Findings

**Pesquisa: Andersen et al. 2012, "The Impact of Tutorials on Games of Varying Complexity" (CHI '12)** [PRIM-LIDA] (histórico) — [PDF](https://grail.cs.washington.edu/projects/game-abtesting/chi2012/chi2012.pdf)
- O estudo foi um experimento multivariado com mais de 45.000 jogadores em três jogos dos próprios autores: Refraction e Hello Worlds (mais simples e convencionais) e Foldit (complexo e incomum). Quatro variáveis foram testadas: **presença** do tutorial, **sensibilidade ao contexto**, **liberdade** (tutorial bloqueante, com "stencil", ou não bloqueante) e **ajuda sob demanda**. As métricas foram tempo jogado, níveis completados e taxa de retorno.
- **Presença:** em Foldit, o tutorial contextual levou a 75% mais níveis (mediana de 7 contra 4) e 29% mais tempo (660 s contra 510 s) do que nenhum tutorial. O tutorial fora de contexto deu +25% de níveis e +12% de tempo. A taxa de retorno não mudou de forma significativa. Em Refraction não houve efeito significativo. Em Hello Worlds, o tutorial contextual teve taxa de retorno **menor** (17,96% contra 21,60%, p<0,001).
- **Contexto:** em Foldit, o contextual superou o não contextual em 40% de níveis e 16% de tempo. Nos jogos simples, o contexto não fez diferença, porque o próprio tutorial já não fazia.
- **Liberdade:** "não encontramos evidência que apoie a prática de restringir a liberdade do jogador para focar a atenção" em um objeto de interface.
- **Ajuda sob demanda:** em Foldit, sem outro tutorial, o botão de ajuda deu cerca de 12% mais tempo de jogo. Em Refraction, deu 12% **menos** níveis e 15% **menos** tempo. Em Hello Worlds, a taxa de retorno caiu cerca de 3%. Só 31% dos jogadores de Refraction que tinham o botão chegaram a usá-lo. Os autores levantam duas hipóteses sem testá-las: saber que existe ajuda reduz o esforço, ou o jogador só clica em ajuda quando já está frustrado.
- **Conclusão dos autores:** é preciso pesar a complexidade e a "descobribilidade" das mecânicas antes de investir em tutorial, e projetar as primeiras fases para que o jogador experimente e descubra. As quatro hipóteses se mostraram "incorretas ou incompletas", então é preciso **testar** cada implementação de tutorial.
- **Limitações declaradas:** os jogos são gratuitos, em Flash, na Kongregate, e não representam jogos comerciais pagos. Não havia dados demográficos e houve autosseleção. Só foram testados tutoriais de texto com imagens, sem áudio nem vídeo.

**Valve, Portal: postmortem na GDC 2008 (Kim Swift e Erik Wolpaw)** [PRIM-LIDA, slides] (histórico) — [PDF](https://cdn.fastly.steamstatic.com/apps/valve/2008/GDC2008_PortalPostMortem.pdf)
- Os slides recomendam "Watch your playtests", "Adjust gameplay to what players look like they need" e "Playtest Early & Often". Também dizem: "If players can't recall the story, it isn't working".
- No caso do Weighted Companion Cube, a primeira versão tinha um percurso com elevadores sobre ácido. Os jogadores destruíam o cubo e tinham que voltar, e isso foi descrito como "frustrating and annoying". A segunda versão tirou o perigo, criou eventos em que ter o cubo é necessário e deixou o botão sempre visível. Quando o ambiente não bastou, entrou o diálogo: "When all else fails great dialogue is an excellent hint".
- Na sala de incineração, que serve de treino para o chefe, os slides dizem "Perfect Training Location" e "Players Learn Better When Not Stressed".
- Sobre o chefe final, os slides dizem: "The more complex, the longer players would take, resulting in bad pacing". A versão que ficou combina pressão de tempo, impacto visual e drama alto com um **puzzle fácil**.

**Valve, Half-Life 2: comentário dos desenvolvedores** [SEC-LIDA, transcrição de fãs do comentário oficial, lida só em parte, primeiros 100 mil caracteres] (histórico) — [Combine OverWiki](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)
- Charlie Brown fala em "contextualizing tutorials": criar uma cena de história em que o ensino acontece. É a cena da lata com o guarda, que ensina a jogar objetos. O jogador pode obedecer, recusar ou evitar a cena, e por isso ela foi mantida pequena o bastante para responder a cada escolha.
- Adrian Finol diz que às vezes os designers "trap them behind a gate", para que o jogador prove que aprendeu, e tentam disfarçar o portão como parte natural do mundo.
- Eric Smith descreve um caso de "misteaching": ensinar a empilhar objetos para escapar criou um comportamento que depois teve de ser bloqueado.
- David Speyrer conta que um caminho menos óbvio estimulava a exploração, mas confundia. Os testes levaram a ajustes de luz, de layout e a um caixote que apontava o caminho. Já Kerry Davis explica que um caixote no ponto de queda sinaliza que é seguro pular.
- Ted Backman diz que os playtests mostraram que as serras lançadas pela gravity gun precisavam aparecer mais cedo.

**PopCap, Plants vs. Zombies: George Fan na GDC 2012** [SEC-LIDA, matéria de Tom Curtis na Game Developer, 9/3/2012] (histórico) — [Game Developer](https://www.gamedeveloper.com/design/gdc-2012-10-tutorial-tips-from-i-plants-vs-zombies-i-creator-george-fan)
- São dez dicas: (1) misturar o tutorial ao jogo e ensinar "without them ever even realizing"; (2) fazer em vez de ler; (3) espalhar o ensino ao longo do jogo (o dinheiro só aparece depois de cerca de 10 fases, e o Zen Garden perto do fim); (4) fazer o jogador executar a ação uma vez, como uma moeda com uma seta grande; (5) usar no máximo cerca de **8 palavras** na tela; (6) mostrar mensagens sem parar o jogo; (7) usar **mensagens adaptativas**, que só aparecem para quem erra, como plantar do lado errado; (8) evitar ruído, porque mensagens irrelevantes ensinam o jogador a ignorar todas; (9) ensinar pelo visual, com o desenho do personagem indicando a função; (10) aproveitar o que o jogador já sabe, como torres paradas, zumbis lentos e moedas em vez de cérebros.

**Outras palestras**
- Nicolae Berbece, "This is a Talk About Tutorials, Press 'A' to Skip", GDC Europe 2016: a palestra critica pop-ups intrusivos, blocos de texto e diagramas de controle para decorar antes de jogar, e defende o tutorial que o jogador nem percebe [SÓ-RESUMO] — [GDC Vault](https://gdcvault.com/play/1023845/This-is-a-Talk-About)
- Asher Vollmer, "Prime, Teach, Observe: Tutorializing Innovative Mechanics": preparar o jogador, ajudá-lo a internalizar a mecânica e iterar o tutorial [SNIPPET] — [GDC Vault](https://gdcvault.com/play/1020131/Prime-Teach-Observe-Tutorializing-Innovative)
- Sheri Graner Ray, AGDC: tutoriais podem ser uma barreira de entrada; subsistemas "are either taught into the initial tutorial or they are not taught at all" [SNIPPET] — [Game Developer](https://gamedeveloper.com/game-platforms/agdc-graner-ray-on-bringing-in-more-players-with-better-tutorials)

**Nintendo, World 1-1** (todos os itens abaixo são [SNIPPET] ou secundários não lidos; o Iwata Asks falhou por erro de certificado)
- Segundo matérias sobre a entrevista de Miyamoto e Tezuka à Eurogamer em 2015, o primeiro inimigo é um Goomba e não um Koopa, para não frustrar quem morre nos primeiros segundos. O Goomba seria um "cogumelo ruim", parecido com o power-up para o jogador aprender a diferenciar os dois. A meta seria que o jogador "gradually and naturally understand what they're doing" — [HotHardware](https://hothardware.com/news/gaming-legend-shigeru-miyamoto-explains-design-philosophy-behind-super-mario-bros-world-1-1); [Game Developer](https://gamedeveloper.com/design/how-miyamoto-built-i-super-mario-bros-i-legendary-world-1-1). O resumo da busca diz que as fontes divergem sobre se o "cogumelo ruim" foi intenção original ou justificativa posterior.
- Segundo um snippet do Iwata Asks (NSMB Wii), muitos jogadores novos fogem do primeiro Goomba, e o jogo precisa ensinar a desviar de forma natural — [Iwata Asks](https://iwataasks.nintendo.com/interviews/wii/nsmb/0/3)

**Diretriz da plataforma Roblox, que vale também como princípio geral** [DOC] — [Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques)
- A doc descreve três técnicas. **Elementos visuais**: setas, partículas, trilhas e placas no mundo. **Tutoriais contextuais** ("just in time"), disparados pelo jogo normal, que aumentam a retenção do aprendizado, aceleram o onboarding e reduzem a carga cognitiva. **Dicas temporizadas**, que aparecem só para quem demora.
- A dica temporizada deve aparecer depois que a maioria já concluiu o passo. No exemplo hipotético, a maioria aperta o botão em até 10 s, e o destaque surge aos 11 s. A dica aparece só na primeira vez e só para quem precisa.
- O tutorial contextual guarda o ensino de sistemas de meio e fim de jogo (combinação de itens, mercado) para quando o jogador encontra o sistema ou passa a ter os pré-requisitos. Um tutorial longo no início seria esquecido antes do uso.
- Sobre texto, a doc diz: "Players generally don't like to read instructions and skip through text prompts". O visual é mais acessível do que o texto para crianças que ainda estão aprendendo a ler, para o celular (texto pequeno) e para a localização.
- Os dois extremos levam o jogador a sair: "Players who don't understand what to do in the first few minutes are likely to quit, but so are players who are bored by lengthy and prescriptive tutorials".

### Inferences
- **[INFERÊNCIA] Regra de decisão sobre ter ou não um tutorial explícito.** Se a mecânica é convencional no gênero e o erro custa pouco, ensine pelo level design e pelo feedback. Se a mecânica é incomum, o vocabulário é novo ou o erro custa caro (estratégia, simulação), ensine no contexto, um conceito por vez. Em nenhum dos dois casos o padrão deve ser bloquear o jogador ou depender de um botão de ajuda. Isso vem de Andersen 2012 somado a George Fan.
- **[INFERÊNCIA] Padrão de ensino recorrente: apresentar, praticar em segurança, testar, variar.** Apresente o conceito num lugar sem pressão (Portal: "learn better when not stressed"). Deixe o jogador executar a ação uma vez (PvZ, dica 4). Coloque um portão disfarçado que exija o conceito (HL2, Finol). Depois combine o conceito com outros. É o que a comunidade chama informalmente de "teach, test, twist". Não achei fonte primária que use esse nome.
- **[INFERÊNCIA] Como deixar o jogador experiente passar sem um botão "pular tutorial":** (a) mensagens adaptativas que só aparecem para quem erra ou demora (PvZ; dica temporizada do Roblox); (b) portões que contam como concluídos quando o jogador já cumpre o objetivo, por exemplo um passo pulado que marca os anteriores como feitos; (c) tutorial opcional à parte, que Andersen cita como questão em aberto, com Deus Ex como exemplo; (d) para quem volta ao jogo, oferecer um resumo das teclas e do objetivo atual em vez de repetir o tutorial.
- **[INFERÊNCIA] Falhas típicas de onboarding:** muito texto antes da primeira ação; dicas em todo passo, que viram ruído e treinam o jogador a ignorá-las; ensinar algo que depois é proibido ("misteaching"); um sistema periférico ensinado cedo demais e esquecido; uma fase de ensino com punição (o cubo destruído no ácido); um tutorial que esconde a parte divertida.

### Gaps
- Não li a entrevista primária da Eurogamer de 2015 nem o Iwata Asks sobre World 1-1. Tudo sobre World 1-1 aqui é snippet ou fonte secundária.
- Não li a parte do comentário de HL2 sobre a introdução da gravity gun com o Dog nem sobre Ravenholm, que ficou no trecho truncado.
- Não encontrei estudo controlado recente, de 2020 a 2026, que replique Andersen 2012 em jogos comerciais. Os resultados continuam limitados a três jogos gratuitos em Flash.

---

## 2.12 Medição de FTUE: funil, drop-off por passo, tempo até a diversão e benchmarks

### Takeaway
O FTUE se mede como um funil de passos discretos, cada um registrado quando o jogador conclui a ação. O que importa é a maior queda e a mais cedo, sempre lidas junto com a retenção D1 e com o tempo de sessão do primeiro dia. Benchmarks de D1 variam muito por plataforma e gênero. Existe uma divergência entre fontes sobre o D1 mediano de mobile (cerca de 17% contra cerca de 22%). "Tempo até a diversão" é usado como alvo (5 minutos ou menos na doc do Roblox), mas não achei uma definição padronizada nem um estudo que o valide.

### Cited Findings
- **Funil e prioridade:** a maior queda do exemplo Plant é do passo 1 ("In Farm", 100%) para o passo 2 ("Plant Seed", 29,52%). Menos de 3% chegam ao passo 9. A correção que funcionou foi um ícone sobre os vasos indicando que dá para plantar. Primeiro descarte bugs com playtest. Priorize correções de alto impacto, baratas e reaproveitáveis, e a correção de quedas antes de conteúdo novo. Monitore depois do lançamento, porque a melhora deve aparecer em poucos dias. Não existe uma porcentagem "boa" de conclusão, porque depende do gênero e do público. Use o benchmark de D1 como guia e ataque primeiro as quedas maiores e mais cedo — [DEVFORUM, BreakfastCandy, 12/7/2024 e resposta de 15/10/2024](https://devforum.roblox.com/t/improving-onboarding-through-funnel-events/3064458)
- O mesmo post traz uma lista de hipóteses por passo no exemplo de pesca: objetivo pouco claro; local difícil de achar; interface de venda confusa; preço alto demais para a renda inicial; um peixe raro demais ou difícil demais para o onboarding. Cada hipótese vem com sua correção: missão com objetivo explícito, seta no mundo, mudar o local, simplificar a interface, rebalancear a taxa de spawn. As hipóteses devem ser validadas com playtest antes da mudança — [DEVFORUM](https://devforum.roblox.com/t/improving-onboarding-through-funnel-events/3064458)
- Para medir o FTUE, a doc manda listar os passos do core loop e medir a conclusão de cada um. Ela também manda medir os resultados negativos, como perder a primeira batalha contra um NPC. O alvo é chegar à diversão "ideally in 5 minutes or less after entering your game" — [DOC Retention](https://create.roblox.com/docs/production/analytics/retention)
- A métrica do teste A/B do tutorial deve ser a conversão do funil, conferida depois contra o D1 para saber se concluir mais significa voltar mais. A doc dá um exemplo de resultado ambíguo: "D1 retention is unchanged, but onboarding funnel completion dropped 8%" — [DOC Experiments](https://create.roblox.com/docs/production/experiments)
- **Benchmarks de mobile (GameAnalytics, ano de 2024, cerca de 11.600 jogos, iOS e Android, 16 gêneros)** [PRIM-LIDA, página do relatório; alguns valores foram lidos de gráficos pelo extrator e são aproximados]:
  - D1: top 25% entre 26,5% e 27,7%; mediana em torno de 17%; os 25% piores entre 10% e 11,5%.
  - D7: top 25% em torno de 7% a 8%; mediana entre 3,4% e 3,9%.
  - Top 25% de D1 por plataforma: iOS entre 31% e 33%, Android entre 25% e 27%.
  - Sessão mediana de 5 a 6 minutos; top 25% de 8 a 9 minutos.
  - O relatório diz que "Low D1 retention often points to confusing tutorials or unappealing initial gameplay".
  - Fonte: [GameAnalytics](https://gameanalytics.com/reports/2025-mobile-gaming-benchmarks)
- **Divergência:** um resumo de busca atribui à GameAnalytics um D1 mediano "around 22%" no início de 2025 e um top 10% em torno de 40% [SNIPPET] — [gamedevreports](https://gamedevreports.substack.com/p/gameanalytics-mobile-gaming-benchmarks). Isso não bate com os cerca de 17% medianos do ano de 2024 da página lida. Pode ser um período ou uma amostra diferente. Conferir no PDF antes de usar.

### Inferences
- **[INFERÊNCIA] Desenho mínimo de um funil de FTUE em qualquer engine:**
  - Um passo é uma ação concluída: entrou, primeira ação do core loop, primeira recompensa, primeira escolha significativa, fim do primeiro loop, primeira meta de médio prazo à vista.
  - Registre o passo depois que ele foi concluído, sempre no mesmo ponto, e valide no servidor.
  - Corte o funil por dispositivo, idioma, idade, origem do tráfego e se o jogador já conhecia o jogo.
  - Leia em coortes por data de entrada.
  - Anote mudanças de versão, porque um passo alterado invalida a comparação.
- **[INFERÊNCIA] Métricas de "sentimento", porque o funil sozinho não mostra o porquê:**
  - Tempo por passo, com mediana e p90. Um p90 alto pede dica temporizada.
  - Número de tentativas e de falhas por passo.
  - Uso de dicas.
  - Tempo até a primeira recompensa.
  - Tempo até o primeiro momento de diversão, operacionalizado como a primeira conclusão do core loop.
  - Duração da primeira sessão.
  - Taxa de saída no primeiro minuto.
  - Os dados quantitativos devem ser combinados com playtest observado em silêncio, o "watch your playtests" de Portal, e com entrevista curta depois.
- **[INFERÊNCIA] Armadilhas de medição:**
  - Otimizar a conclusão do funil sem olhar o D1, ou seja, empurrar o jogador sem fazê-lo gostar.
  - Mudar passos no meio da janela de análise.
  - Contar passos disparados pelo cliente sem validação.
  - Comparar o próprio D1 com o benchmark de outro gênero ou plataforma.
  - Ler o efeito de um pico de tráfego como efeito de design. A própria doc do Roblox avisa que coortes grandes de novos usuários costumam reter menos.

### Gaps
- Não encontrei definição padronizada nem estudo empírico de "time to first fun". O termo circula como jargão de indústria e o alvo de 5 minutos é diretriz do Roblox, não resultado de pesquisa.
- Não achei benchmarks públicos de conclusão de funil de FTUE por gênero. O post do Roblox diz explicitamente que eles não existem de forma geral.
- Não li o PDF completo da GameAnalytics de 2026 (mobile e PC). O PC fica sem benchmark aqui.

---

## 2.12 Contextos de onboarding: sensação buscada, técnicas, o que quebra e como testar

### Takeaway
A técnica muda com o contexto porque a sensação buscada muda: curiosidade e competência rápida em sessões curtas, segurança e domínio gradual em sistemas complexos, imersão no narrativo, justiça e confiança no competitivo, autonomia sem leitura no público jovem, reorientação rápida para quem volta. A tabela abaixo é uma síntese **[INFERÊNCIA]** apoiada nas fontes das duas seções anteriores e na camada Roblox. As linhas sem fonte direta estão marcadas como inferência de design, a validar em playtest.

### Cited Findings
- O ensino no contexto ajuda quando o jogo é complexo e é neutro quando o jogo é simples — [Andersen 2012, PRIM-LIDA](https://grail.cs.washington.edu/projects/game-abtesting/chi2012/chi2012.pdf)
- Jogadores aprendem melhor sem estresse — [Portal postmortem, PRIM-LIDA](https://cdn.fastly.steamstatic.com/apps/valve/2008/GDC2008_PortalPostMortem.pdf)
- Mensagens adaptativas, no máximo cerca de 8 palavras, sistemas periféricos adiados — [PvZ/George Fan, SEC-LIDA](https://www.gamedeveloper.com/design/gdc-2012-10-tutorial-tips-from-i-plants-vs-zombies-i-creator-george-fan)
- Ensino contextual inserido numa cena de história, com espaço para obedecer ou recusar — [HL2, SEC-LIDA](https://combineoverwiki.net/wiki/Developer_commentary/Half-Life_2)
- Para o público jovem, prefira o visual ao texto, porque parte das crianças ainda está aprendendo a ler — [DOC Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques)
- Em jogos sociais, a doc sugere testar parâmetros de matchmaking durante o FTUE e remover barreiras à interação social — [DOC Onboarding](https://create.roblox.com/docs/production/game-design/onboarding); [DOC Engagement](https://create.roblox.com/docs/production/analytics/engagement)
- Dê itens e moeda iniciais para o jogador usar os sistemas logo, e calibre a quantidade com A/B — [DOC Onboarding](https://create.roblox.com/docs/production/game-design/onboarding)
- O onboarding deve terminar num "moment of joy" e com metas de curto, médio e longo prazo visíveis — [DOC Onboarding](https://create.roblox.com/docs/production/game-design/onboarding)

### Inferences

**[INFERÊNCIA] Matriz de contextos de onboarding**

| Contexto | Sensação buscada | Técnicas que produzem | O que quebra | Como testar |
|---|---|---|---|---|
| **Sessão curta / mobile casual** | Curiosidade imediata e competência rápida | Primeira ação útil em segundos; uma mecânica por vez; mensagens curtas e adaptativas; recompensa no fim do primeiro loop; metas seguintes visíveis | Telas de texto, cadastro ou escolhas antes de jogar; texto pequeno; tutorial bloqueante longo | Funil com tempo por passo; saída no primeiro minuto; playtest no aparelho real com uma mão |
| **Plataforma em que o jogador sai no primeiro minuto (catálogo gratuito, troca sem custo, ex.: Roblox)** | "Entendi o que faço aqui e quero continuar" nos primeiros 60 a 180 s | Promessa da capa cumprida logo no spawn; core loop visível no mundo (placa, trilha); dica temporizada; primeiro "momento de alegria" cedo | Thumbnail ou título que promete outra coisa; spawn vazio ou carregamento longo; menus de compra antes do loop; tutorial longo | Taxa de saída em menos de 60 s e de 61 a 180 s; funil desde a entrada; A/B do primeiro passo |
| **Estratégia ou sistema complexo** | Segurança para errar e domínio gradual ("agora entendo o sistema") | Ensino contextual, um conceito por vez; cenário de treino sem pressão; dificuldade baixa no início; glossário ou consulta que não interrompa o jogo; sistemas avançados liberados depois | Despejar todos os sistemas no início; botão de ajuda como única ajuda (Andersen: pode piorar); bloquear a interface com stencil sem ganho | Teste de compreensão depois do tutorial ("explique o que faz X"); erros por conceito; tempo até a primeira decisão estratégica |
| **Narrativo** | Imersão e curiosidade pela história, sem quebrar a quarta parede | Ensino dentro de uma cena da história (HL2); exposição pelo ambiente e diálogo como dica de último recurso (Portal); NPC reagindo à aproximação | Pop-ups de controle no meio de uma cena dramática; ensino que contradiz a ficção; texto longo antes de jogar | Lembrança da história depois do teste ("If players can't recall the story, it isn't working"); pontos de saída por cena |
| **Competitivo / PvP** | Justiça e confiança ("perdi porque o outro foi melhor") | Treino contra bots ou estande de tiro antes da partida ranqueada; matchmaking separado para iniciantes; ensino de leitura do jogo (som, sinais) | Primeira partida contra veteranos; regras escondidas; morte sem explicação (sem replay ou killcam) | Taxa de abandono depois da primeira derrota; tempo até a primeira vitória; percepção de justiça em questionário |
| **Público jovem (pré-leitor ou leitor iniciante)** | Autonomia sem leitura e segurança | Seta, trilha, brilho e ícones; voz e animação; ações grandes; sem penalidade forte no início | Depender de texto; dicas com pressão comercial; botões pequenos | Playtest observado com a faixa etária (com consentimento dos responsáveis); taxa de travamento por passo sem texto |
| **Social / cooperativo** | Pertencimento e "posso brincar com meu amigo agora" | Entrada direta com amigos; papéis simples para o recém-chegado; o veterano ensinando o novato; atividade conjunta nos primeiros minutos | Tutorial solo obrigatório que separa amigos que entraram juntos; progressão que impede jogar junto | Corte do funil para quem entrou com amigo e quem entrou sozinho; dias de co-play |
| **Jogador que volta depois de semanas** | Reorientação rápida, sem humilhação | Resumo do objetivo atual e das teclas; destaque do que é novo; dica temporizada reativada só para sistemas não usados | Repetir o tutorial inteiro; jogar o jogador direto em conteúdo difícil sem lembrete | Comportamento na sessão de retorno (tempo até a primeira ação útil); conversão do "o que há de novo" |
| **Veterano do gênero ou jogador que já conhece o jogo** | Respeito à competência | Mensagens só para quem erra; passos que contam como concluídos se o jogador já faz a ação; atalho opcional | Tutorial obrigatório e lento; tutorial que trava a liberdade | Comparar a velocidade de conclusão entre segmentos; taxa de uso do "pular" |

- **[INFERÊNCIA] Curiosidade** depende de mistério legível: o jogador vê algo inalcançável e sabe que vai alcançá-lo. **Competência** depende de uma ação bem-sucedida com feedback claro logo no início. **Segurança** depende de errar sem custo no ensino. **Surpresa** depende de uma variação da mecânica depois que o básico foi dominado. Inverter essa ordem, surpreendendo antes de dar competência, tende a ser lido como injustiça.

### Gaps
- Não encontrei pesquisa empírica que separe a eficácia de técnicas de onboarding por contexto, como mobile contra PC ou criança contra adulto. A matriz é síntese de design e precisa ser validada.
- Não encontrei fonte primária sobre o onboarding competitivo, como o treino contra bots em MOBAs ou shooters, dentro do orçamento desta pesquisa.

---

## 2.13 Rejogabilidade: técnicas (NG+, variação, rotas, desafios, colecionáveis, procedural contra autoral) e como medir o valor de replay

### Takeaway
A literatura acadêmica sobre rejogabilidade é pequena. Ela sugere que flow e a consciência das consequências das escolhas aumentam a intenção de rejogar. Na prática, os jogos que se sustentam na repetição combinam três coisas: variação **perceptível** (não só matemática, o problema das "10.000 tigelas de aveia"); progresso persistente, inclusive narrativo, que faz a falha valer a pena (Hades); e camadas de desafio opcionais. A medição usa retenção de longo prazo e dias de jogo por usuário, e também métricas próprias de replay: segunda passada, runs por jogador, variedade de rotas e builds escolhidas, e porcentagem de conteúdo visto.

### Cited Findings
- **Estado da pesquisa:** Yoshimura e Chauveau, "Repeated Pleasures: Motivations for Replaying Story-driven Games", DiGRA 2026, resumo estendido, n válido = 344 estudantes. Os autores afirmam que a pesquisa sobre "replayability" foca sobretudo em escolhas de design e intenção de rejogar, e que os mecanismos subjacentes não estão claros. O texto mede a intenção de rejogar com um item único em escala de 5 pontos ("how likely is it that you will choose a game that you have played before?"), mais motivações (escala de De Grove et al., 2016), transportabilidade e engajamento imaginativo. **O resumo não traz resultados.** [PRIM-LIDA] — [DiGRA](https://dl.digra.org/index.php/dl/article/download/2975/2959/3018)
- O mesmo texto cita trabalhos que não li [SEC-LIDA via a revisão]:
  - Roth et al. (2012, *Cyberpsychology, Behavior, and Social Networking* 15(7)): na segunda exposição a uma história interativa, variáveis como presença e flow **aumentaram**.
  - Jin (2011): a intenção de rejogar é prevista pelo flow.
  - Gamito e Martinho (2021), "Highlight the Path Not Taken to Add Replay Value to Digital Storytelling Games": destacar as consequências das escolhas aumentou o afeto positivo e o replay.
  - Fonte: [DiGRA](https://dl.digra.org/index.php/dl/article/download/2975/2959/3018)
- **Hades (Supergiant):**
  - A meta foi tirar o ferrão da morte: "the moment of death isn't about rage-quitting".
  - Eventos narrativos são disparados por condições da run, como a vida abaixo de um limite, e escolhidos entre vários eventos escritos para aquela situação.
  - Há pesos de prioridade, e a ordem dos encontros com os deuses varia; alguns podem nem acontecer.
  - O progresso narrativo persiste como a meta-progressão.
  - A meta declarada é criar o máximo de momentos em que "the game is paying attention".
  - Fonte: [Game Developer, 13/2/2020, Greg Kasavin à Rock Paper Shotgun] [SEC-LIDA](https://www.gamedeveloper.com/design/how-supergiant-weaves-narrative-rewards-into-i-hades-i-cycle-of-perpetual-death)
- **Variedade só matemática ("10.000 tigelas de aveia", Kate Compton):** um gerador pode produzir muitas saídas únicas que o jogador percebe como iguais. O que importa é a diferença **perceptível** [SNIPPET; não li o ensaio original] — [Rabii e Cook 2023, "Why Oatmeal is Cheap", arXiv](https://arxiv.org/pdf/2305.02131v1.pdf)
- **Spelunky, procedural com peças autorais:**
  - Cada nível é uma grade 4x4 de salas com caminho garantido de cima para baixo.
  - Cada tipo de sala tem cerca de 8 a 16 templates feitos à mão, com "tiles probabilísticos" e enfeites aleatórios.
  - Derek Yu admite que os jogadores logo reconhecem padrões repetidos.
  - Tudo isso é [SNIPPET]: resumos do livro e de palestras, não lidos — [Darius Kazemi, Spelunky Generator Lessons](https://tinysubversions.com/spelunkyGen2/); [Game Developer](https://gamedeveloper.com/design/how-i-spelunky-i-s-designer-set-out-to-create-complexity-with-simplicity)
- **Slay the Spire, desafio em camadas e dados:**
  - 20 níveis de Ascension no primeiro jogo, cada um somando uma restrição às anteriores.
  - Balanceamento guiado por dados de runs coletados num servidor de métricas próprio.
  - No Slay the Spire 2, os playtesters rejeitaram reduzir o pool de cartas ("We need new stuff!") e a Ascension foi condensada em 10 níveis.
  - Tudo isso é [SNIPPET] — [Game Developer](https://gamedeveloper.com/design/how-i-slay-the-spire-i-s-devs-use-data-to-balance-their-roguelike-deck-builder); [PC Gamer](https://www.pcgamer.com/games/roguelike/slay-the-spire-2-dev-says-an-early-idea-was-to-actually-reduce-the-card-pool-but-players-hated-it-we-need-new-stuff/)
- **Andersen 2012 como modelo de medição:** a "taxa de retorno" foi uma das três métricas, ao lado de tempo e progresso, e se comportou de forma diferente das outras duas. Ou seja, mais tempo na primeira sessão não implicou mais retorno [PRIM-LIDA] — [PDF](https://grail.cs.washington.edu/projects/game-abtesting/chi2012/chi2012.pdf)

### Inferences
- **[INFERÊNCIA] Taxonomia de fontes de rejogabilidade, para escolher de propósito:**
  1. **Variação de entrada**: mapa, encontros, ofertas de itens. Procedural funciona melhor com peças autorais combinadas por regras que garantam a jogabilidade (padrão Spelunky).
  2. **Variação de estratégia**: builds, personagens, sinergias. Gera replay se várias estratégias forem viáveis. Se existir uma build dominante, a variação morre. Ver o tópico de balanceamento.
  3. **Rotas e escolhas com consequência**: finais e caminhos. Funciona se o jogador *percebe* o caminho não tomado (Gamito e Martinho).
  4. **Desafio em camadas**: Ascension, modificadores, speedrun, ranking. Atende o jogador dominante sem afastar o iniciante.
  5. **NG+**: manter o poder e remixar o conteúdo (inimigos, posições, novas falas). Só funciona se houver remix. Repetir igual só com números maiores vira tédio.
  6. **Colecionáveis e completude**: funcionam se estiverem ligados a descoberta ou a uma recompensa que mude o jogo. Só checklist cansa.
  7. **Narrativa reativa à repetição**: o "jogo prestando atenção" (Hades).
  8. **Social e emergente**: outros jogadores como fonte de variação.
- **[INFERÊNCIA] Procedural contra autoral:**
  - Procedural dá volume, mas tende à "aveia" se as peças não forem distintas o bastante para o jogador perceber.
  - Autoral dá picos memoráveis, mas se esgota.
  - O híbrido (peças autorais com regras procedurais, eventos autorais com gatilhos sistêmicos) é o padrão dos casos citados.
  - Teste prático para a aveia: mostre a jogadores duas saídas do gerador e peça que digam o que muda. Se não souberem, a variação não é perceptível.
- **[INFERÊNCIA] Como medir o valor de replay:**
  - Taxa de segunda passada ou segunda run, e intervalo até ela.
  - Runs por jogador por semana.
  - Dias de jogo por usuário de D2 a D7 e de D8 a D28, em vez de só o tempo total.
  - Distribuição de escolhas (entropia de personagens, builds e rotas). Concentração alta sugere estratégia dominante.
  - Porcentagem de conteúdo visto por coorte.
  - Retenção depois de terminar o conteúdo principal (o "ending system" do Roblox, D30).
  - Questionário com o item de intenção de rejogar (Yoshimura e Chauveau) e perguntas abertas sobre o que mudaria na próxima vez.
- **[INFERÊNCIA] O que quebra a rejogabilidade:**
  - Variação sem consequência.
  - Meta-progressão que torna as runs triviais.
  - Início longo e fixo que se repete a cada run, ou seja, um onboarding que não pode ser pulado na segunda vez.
  - Colecionáveis sem pista.
  - NG+ sem remix.
  - Build dominante.
  - Falha que apaga tudo sem dar nada (é o contrário de Hades).

### Gaps
- Não li Roth et al. 2012, Jin 2011 nem Gamito e Martinho 2021 no original. Os achados vêm da revisão do resumo da DiGRA 2026.
- Não encontrei fonte primária sobre a história e o design de New Game+ (a origem costuma ser atribuída a Chrono Trigger em fontes secundárias, que não verifiquei).
- Não li o ensaio original de Kate Compton nem fontes primárias de Derek Yu ou da Mega Crit. Esses itens continuam como snippet.
- Não achei métrica padronizada da indústria para "replay value". As métricas acima são propostas minhas.

---

## 2.13 Contextos de rejogabilidade: sensação buscada, técnicas, o que quebra e como testar

### Takeaway
Cada contexto rejoga por um motivo diferente: domínio no roguelike e no competitivo, descoberta e consequência no narrativo, coleção e expressão no simulador e no social, novidade sazonal no live service. A técnica certa é a que alimenta esse motivo. As linhas abaixo são **[INFERÊNCIA]** apoiadas nas fontes da seção anterior e nas diretrizes de D7 e D30 do Roblox.

### Cited Findings
- O D7 depende do sistema de progressão: metas claras de curto e longo prazo, variedade de conteúdo e dificuldade calibrada. O D30 depende do "ending system": atualizações pequenas a cada 2 a 4 semanas, grandes a cada 2 a 3 meses, e sistemas sociais como trocas, grupos, PvP, torneios e rankings — [DOC Retention](https://create.roblox.com/docs/production/analytics/retention)
- O progresso deve durar, mas sem esconder a diversão: "make sure there is still enough content available upfront to ensure new users can still have fun in their first session" — [DOC Engagement](https://create.roblox.com/docs/production/analytics/engagement)
- Narrativa que reage à repetição e torna a morte desejável — [Hades, SEC-LIDA](https://www.gamedeveloper.com/design/how-supergiant-weaves-narrative-rewards-into-i-hades-i-cycle-of-perpetual-death)
- Destacar o caminho não tomado aumenta o replay em jogos de história — [Gamito e Martinho 2021 via DiGRA 2026](https://dl.digra.org/index.php/dl/article/download/2975/2959/3018)

### Inferences

**[INFERÊNCIA] Matriz de contextos de rejogabilidade**

| Contexto | Sensação buscada | Técnicas | O que quebra | Como testar |
|---|---|---|---|---|
| **Roguelike / jogo de runs** | Domínio e "dessa vez vai" | Variação perceptível de entrada; builds viáveis; meta-progressão leve; narrativa ou desbloqueio na morte; camadas de desafio | Variedade que parece aveia; build dominante; início de run longo e fixo; meta-progressão que trivializa | Runs por jogador; entropia de builds; taxa de vitória por camada; tempo até a primeira ação de cada run |
| **Narrativo com escolhas** | Curiosidade pelo "e se" | Escolhas com consequência visível; resumo de caminhos não tomados; pular o que já foi visto; NG+ com conteúdo novo | Escolhas que convergem sem o jogador perceber nada; repetir cenas sem poder pular | Taxa de segunda passada; escolhas diferentes na segunda passada; questionário de intenção de rejogar |
| **Puzzle ou conteúdo autoral** | Competência e completude | Desafios extras (menos movimentos, tempo); colecionáveis ligados a soluções alternativas | Colecionáveis sem pista; replay que exige a mesma solução | Porcentagem de jogadores que voltam a fases resolvidas; uso de dicas na segunda vez |
| **Competitivo** | Domínio e status | Ranking, temporadas, matchmaking justo, variedade de mapas e personagens | Meta estagnado; ranking que pune o novato; desequilíbrio | Dias de jogo por usuário; distribuição de escolhas; abandono depois de uma sequência de derrotas |
| **Simulador, coleção ou tycoon (comum no Roblox)** | Progresso e posse ("minha coleção cresce") | Metas de curto, médio e longo prazo visíveis; coleção com raridades; prestígio ou reset com bônus; eventos | Progresso lento demais ou rápido demais; inflação; coleção sem uso | Distribuição de jogadores por nível (a doc sugere marcar a passagem de nível); tempo por nível |
| **Obby / plataforma de precisão** | Domínio e superação | Checkpoints, tempo, rotas alternativas, variantes difíceis | Dificuldade sem rampa; checkpoints punitivos | Taxa de morte por trecho; abandono por trecho (funil por estágio) |
| **Social, roleplay ou hangout** | Pertencimento e expressão | Novidades frequentes, cosméticos, papéis, eventos ao vivo | Ambiente estático; falta de motivo para voltar com amigos | Dias de co-play; sessões com amigos |
| **Live service / sazonal** | Novidade e antecipação | Cadência de atualização, eventos, passe de temporada | Cadência irregular; FOMO agressivo (ver regras do Roblox) | Retenção por coorte em torno de eventos; D30 |
| **Público jovem** | Descoberta e segurança | Coleções visuais, surpresas, progresso sem punição forte | Pressão de tempo e compra; complexidade alta | Playtest observado; abandono por sessão |

- **[INFERÊNCIA] Curiosidade** sustenta o replay narrativo e de descoberta. **Domínio** sustenta o replay de habilidade (roguelike, competitivo, obby). **Posse e progresso** sustentam o replay de coleção. **Surpresa** sustenta o procedural e os eventos. Misturar os motivos é possível, mas cada sistema deve declarar qual deles alimenta.

### Gaps
- Não encontrei estudos empíricos que comparem técnicas de rejogabilidade por contexto. A matriz é síntese de design.

---

## Camada Roblox: guia oficial, métricas, eventos de funil, localização, descoberta, comportamento nos primeiros minutos e regras

### Takeaway
O Roblox tem guia oficial de onboarding: "Teach the essentials", "Get to the fun quickly", "Leave players wanting more", além de elementos visuais, tutoriais contextuais e dicas temporizadas. A ferramenta completa de medição está em `AnalyticsService`: funis de onboarding e recorrentes, os **Journey events** (novos, ramificados, com gráfico Sankey), o gráfico "New User First Session Retention", retenção D1, D7 e D30 por coorte, e Experiments e Configs para A/B. O ponto decisivo é a descoberta. A recomendação da Home mede a taxa de saída na **primeira sessão** em dois intervalos, menos de 60 s e de 61 a 180 s, e só conta usuários vindos organicamente da Home. Então o FTUE real no Roblox tem 1 a 3 minutos para convencer. O alvo de "diversão em 5 minutos" é o teto, não a meta. As regras de monetização proíbem urgência falsa e pressão sobre menores, e isso vale também dentro do tutorial.

### Cited Findings

**Guia oficial de onboarding** [DOC]
- A doc define o FTUE como "the first few minutes of gameplay" e diz que o sucesso se mede por **D1** e pelos objetivos de onboarding: ensinar o essencial (controles e core loop, o *o quê* e o *porquê*), chegar rápido à diversão (progressão com limiares de XP baixos no começo, motivadores sociais, itens e moeda iniciais) e deixar o jogador querendo mais (metas visíveis de curto, médio e longo prazo e um "moment of joy" no fim). Também recomenda calibrar os limiares de XP com **Configs** e a moeda inicial com **Experiments** — [Onboarding](https://create.roblox.com/docs/production/game-design/onboarding)
- As técnicas são três: elementos visuais (proeminência, destaque, dicas, acessibilidade, imersão, feedback), tutoriais contextuais e dicas temporizadas. A doc sugere testar por A/B se a dica deve esperar 5 s ou 10 s, e aplicar o valor vencedor por Config sem reiniciar servidores — [Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques)
- Na doc de engajamento: "the friction of joining and leaving a game is very low on Roblox, so first impressions are extremely important". Ela pede diversão nos primeiros cinco minutos, evitar tutoriais longos, aprendizado "contextual and action based" e itens iniciais — [Engagement](https://create.roblox.com/docs/production/analytics/engagement)
- O anúncio dos artigos de onboarding foi feito em 28/9/2023, com atualização em 7/12/2023 — [DEVFORUM](https://devforum.roblox.com/t/learn-more-about-first-time-user-experience-onboarding/2621940)

**Métricas no Creator Analytics** [DOC]
- **Retenção:** D1, D7 e D30 por coorte de **data da primeira visita**. A tabela de coortes diárias cobre os 10 primeiros dias e a de coortes semanais, 10 semanas. Há métricas por coorte: tempo de jogo, conversão e receita acumulados em 7 dias, e receita em 30 dias. Uma queda depois de um grande influxo de novos usuários é "typical and temporary". A doc liga o D1 ao core loop, ao FTUE e à performance; o D7 à progressão; e o D30 ao "ending system" — [Retention](https://create.roblox.com/docs/production/analytics/retention)
- **New User First Session Retention:** mostra quantos usuários novos continuam jogando X minutos depois de entrar pela primeira vez e compara com o período anterior. Se cair, a doc manda olhar fricção nova no onboarding e os relatórios de erro e performance — [Engagement](https://create.roblox.com/docs/production/analytics/engagement)

**`AnalyticsService`: funis e jornadas** [DOC]
- As assinaturas conferidas no YAML de referência são:
  - `LogOnboardingFunnelStepEvent(player, step, stepName?, customFields?)`
  - `LogFunnelStepEvent(player, funnelName, funnelSessionId, step, stepName?, customFields?)`
  - `LogJourneyEvent(player, journeyName, nodeName, journeySessionId?, customFields?)`
  - Fonte: [AnalyticsService](https://create.roblox.com/docs/reference/engine/classes/AnalyticsService)
- **Regras do funil:**
  - Os eventos só são enviados **pelo servidor** e em **jogo publicado**, nunca pelo cliente nem no Studio.
  - Registre o passo **depois** que o jogador o conclui.
  - Para o funil começar na entrada, registre o passo 1 em `PlayerAdded`.
  - Um passo repetido conta só a primeira vez, mas consome o rate limit.
  - Registrar o passo 3 marca o 1 e o 2 como concluídos.
  - Os filtros (dispositivo etc.) valem **só no primeiro passo**.
  - As coortes são pela data de entrada no funil.
  - Depois de mudar os passos, ajuste o intervalo de datas, porque o painel mostra um aviso.
  - O progresso salvo expira depois de 180 dias sem eventos.
  - Valide no servidor o passo que o cliente envia por `RemoteEvent`, contra exploiters.
  - Fonte: [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events)
- **Funis recorrentes** (loja, upgrades) usam `funnelSessionId`: um GUID por abertura de loja, ou uma chave como `<playerId>-<itemId>` para upgrades. Só os 10 `funnelSessionId` mais recentes por usuário e funil são acompanhados — [Funnel events](https://create.roblox.com/docs/production/analytics/funnel-events)
- **Limites:** 120 + 20 × CCU requisições por minuto, somando todos os tipos de evento. Até 10 funis, 100 passos por funil, 3 campos customizados e 100 nomes de evento customizado. Os eventos somem do painel 90 dias depois do último dado — [Event types](https://create.roblox.com/docs/production/analytics/event-types)
- **Journey events** (para onboarding com escolhas, mundo aberto e features em qualquer ordem):
  - A configuração fica no Creator Hub, em Analytics → Journeys, ou como Creator Config do tipo `JourneysConfig`, via Open Cloud e MCP do Studio.
  - Cada jornada tem de 2 a 10 estágios e de 1 a 10 nós por estágio. Nós do mesmo estágio são alternativas equivalentes. O Roblox adiciona o estágio 0, `__entry__`.
  - Pular estágios os marca como "skipped". Eventos de estágios anteriores não fazem a jornada voltar.
  - As visões são Sessions e Users, com Sankey, maior queda por nó e estágio, e filtros por idade, plataforma, pagante e novo usuário.
  - Uma nova versão da configuração **não migra** o progresso de quem já entrou.
  - As configurações são processadas uma vez por dia.
  - Fonte: [Journey events](https://create.roblox.com/docs/production/analytics/journey-events)
- **Experiments:** testes A/B dentro do jogo, sobre valores de Config, ou de matchmaking, este último um por vez. Duram de 14 a 60 dias e mostram o efeito mínimo detectável. A configuração fica travada depois de agendada. As métricas incluem D1 e D7, e é possível criar métricas customizadas a partir de funis. Para um tutorial refeito, a doc recomenda usar como meta "Per-user funnel conversion %" e conferir o D1 — [Experiments](https://create.roblox.com/docs/production/experiments)
- Exemplos oficiais de queda no funil: no Plant, de 100% para 29,52% no passo 2 e menos de 3% no passo final — [DEVFORUM, 12/7/2024](https://devforum.roblox.com/t/improving-onboarding-through-funnel-events/3064458)

**Descoberta: como o jogador chega sem contexto** [DOC]
- O sort "Recommended for You", na Home, ranqueia os jogos por sinais medidos **só em usuários que entraram organicamente por ele**. Ads, curadoria, amigos e busca não contam no estágio de ranking. A doc diz que os sinais são médias por usuário, não totais — [Discovery](https://create.roblox.com/docs/discovery)
- Os sinais "most important" são três:
  - Taxa de play-through: quantos jogam depois de ver o jogo.
  - **First play bounce rate**: sinal **negativo**, medido nas faixas de "< 60 seconds" e "61-180 seconds".
  - Dias de jogo e tempo de jogo por usuário, em janelas de D1, D2 a D7 e D8 a D28, com o tempo limitado a 60 min por usuário por dia.
  - Os sinais "important" são co-play intencional, sessões qualificadas, dias com gasto e Robux gastos.
  - Fonte: [Discovery](https://create.roblox.com/docs/discovery)
- A taxa de play-through e o bounce só medem a primeira sessão de usuários vindos da Home. Quem volta entra por outros sorts, como Continue. Tags de gênero e descrição imprecisas "lead to bounces", e um vídeo de gameplay fiel na página do jogo ajuda a ajustar a expectativa — [Discovery FAQ](https://create.roblox.com/docs/discovery-faq)
- **Desalinhamento de metadados:** metadados muito diferentes do conteúdo não são recomendados. O exemplo da doc é uma "dinosaur quest" que na verdade é um obby genérico. Títulos que prometem Robux também perdem exposição. Sem thumbnail customizada, o jogo não recebe impressões da Home — [Discovery](https://create.roblox.com/docs/discovery)
- **Personalização de thumbnail:** com 2 ou mais thumbnails ativas, o algoritmo testa e personaliza qual cada usuário vê. Nos testes, a taxa de play-through qualificada subiu em média 8,5%, e em alguns jogos 50%. Vídeos que mostram mecânicas inexistentes são rejeitados — [Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails)

**Localização do onboarding** [DOC]
- Cada usuário tem a opção de tradução automática. Quando ela está ligada, nome, descrição e texto do jogo são traduzidos mesmo sem a localização habilitada. Tradução manual sempre tem prioridade, e a automática só preenche o que está vazio — [Localization](https://create.roblox.com/docs/production/localization); [Automatic translations](https://create.roblox.com/docs/production/localization/automatic-translations)
- A tradução de imagens com texto está em **beta** e cobre só francês, alemão, indonésio, italiano, coreano, português e espanhol — [Localization](https://create.roblox.com/docs/production/localization)
- A doc de técnicas defende o visual porque não precisa de tradução e evita que a interface quebre quando o texto traduzido fica mais longo — [Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques)

**Regras da plataforma que afetam o tutorial** [DOC]
- Produtos devem ser apresentados de forma "transparent, honest, and user-friendly". O usuário "must never be misled, confused, or pressured into purchases". São proibidos estoque ou prazo falsos e temporizadores imprecisos ou que reiniciam. Com menores, evite linguagem como "GET IT NOW" e "LAST CHANCE, ACT NOW" e prefira "View Item" ou "Open Shop". Itens aleatórios pagos exigem `PolicyService` — [Monetization](https://create.roblox.com/docs/production/monetization)
- Público: as contas **Roblox Kids** (5 a 8 anos) e **Roblox Select** (9 a 15) só acessam jogos que passaram por avaliação: classificação Minimal, Mild ou Moderate e 100 jogadas únicas de jogadores "highly engaged" com idade verificada de 16+ em até 60 dias. No grupo Kids, o chat vem desligado por padrão. Por isso, um onboarding que dependa de chat ou de leitura falha para parte do público — [Kids and Select](https://create.roblox.com/docs/production/publishing/kids-and-select)

**Contexto de público** [SNIPPET; não verificado na carta aos acionistas]
- No 3º trimestre de 2026, o Roblox teria 138 milhões de DAU. Usuários de 18+ seriam 29% dos DAU globais com idade verificada e 37% nos EUA — [gaming.net](https://gaming.net/roblox-q3-revenue-rises-16-as-bookings-fall-12-to-1-7-billion). Há divergência entre as matérias sobre a variação anual.

### Inferences
- **[INFERÊNCIA] Orçamento de tempo do FTUE no Roblox.** O bounce é medido em menos de 60 s e de 61 a 180 s, e só para quem veio da Home, que é o tráfego que decide a distribuição orgânica. O jogo precisa provar em **até 1 minuto** que cumpre o que a thumbnail promete, e entregar o primeiro loop completo com recompensa em **até cerca de 3 minutos**. A meta de "diversão em 5 minutos" das docs de engajamento e retenção é compatível, mas é tarde demais como meta de bounce.
- **[INFERÊNCIA] O onboarding começa na thumbnail.** Thumbnail, título e vídeo formam a expectativa. O spawn deve mostrar exatamente essa fantasia. Uma thumbnail personalizada que promete outra coisa aumenta o play-through e o bounce ao mesmo tempo.
- **[INFERÊNCIA] Comportamento típico nos primeiros minutos** (inferido das docs, não de dados publicados):
  - Muitos jogadores entram sem ler a descrição, vindos de um tile da Home ou de um amigo.
  - Alguns entram junto com amigos.
  - Parte joga no celular, com texto pequeno; parte não lê bem, por ser criança ou usar tradução automática.
  - Sair não custa nada.
  - Consequências: core loop visível no mundo sem texto; primeira ação a poucos passos do spawn; nenhum modal de loja, oferta ou recompensa diária antes da primeira ação do loop; amigos que entram juntos não podem ser separados por um tutorial solo.
- **[INFERÊNCIA] Instrumentação mínima recomendada para um jogo Roblox novo:**
  1. Passo 1 em `PlayerAdded` e passos seguintes nas ações do core loop, todos validados no servidor.
  2. Um campo customizado com a variante de onboarding ou o tipo de entrada (sozinho ou com amigo).
  3. Uma jornada (Journey) se o onboarding tiver ramos, como a escolha de classe.
  4. Um Experiment com a conversão do funil como meta e o D1 como checagem.
  5. Acompanhar o First Session Retention e o bounce da Home a cada atualização.
  - Lembrete: o passo 1 em `PlayerAdded` não pega quem sai antes do servidor processar a entrada, e o funil não mostra o que acontece entre os passos. O tempo por passo pode ir em eventos customizados, observando o limite de 100 nomes.
- **[INFERÊNCIA] Para público misto (Kids, Select e 16+):** ensine por visual e áudio, não por chat nem texto longo. Nenhum passo do tutorial pode ser uma compra nem uma tela de compra com urgência. Itens iniciais devem ser gratuitos e servir ao loop. A recompensa do fim do onboarding não deve ser um "só hoje" falso.
- **[INFERÊNCIA] Localização:** prefira o ensino visual. Onde houver texto, use strings curtas (a regra de cerca de 8 palavras da PvZ ajuda) e evite texto dentro de imagens, porque a tradução de imagem é beta e cobre poucos idiomas. Corte o funil por idioma e por região quando possível, conferindo quais filtros o painel oferece.
- **[INFERÊNCIA] Rejogabilidade no Roblox:** o algoritmo valoriza dias de jogo por usuário de D2 a D7 e de D8 a D28 e o co-play intencional. Então o replay que conta para a descoberta é voltar em dias diferentes, de preferência com amigos, mais do que sessões longas, já que o tempo é limitado a 60 min por dia na métrica. Metas de médio e longo prazo visíveis, cadência de atualização e sistemas sociais são as alavancas que a doc cita.

### Gaps
- Não achei uma explicação oficial de como o "first play bounce rate" é calculado exatamente (o que é "short play session" e se as duas faixas pesam igual), nem a definição exata de "qualified play".
- Não achei dados oficiais publicados sobre o comportamento típico do jogador nos primeiros minutos, como a mediana de tempo da primeira sessão na plataforma ou a parcela de jogadores em celular. A parte de comportamento é inferida. Os números de idade são snippet de imprensa sobre resultados trimestrais.
- Não verifiquei se os funis aceitam corte por idioma ou locale. A doc lista filtros de jogador e de dispositivo sem detalhar.
- Não achei regra específica do Roblox sobre "persuasive design" em tutoriais além das diretrizes de monetização. A política de Community Standards não foi lida nesta rodada.
- Não achei uma palestra recente de staff (RDC 2025 ou 2026) específica sobre FTUE ou tempo até a diversão. O post mais recente de staff lido é de julho de 2024.
- O Luau acima está nos exemplos da doc e não foi executado no Studio.
