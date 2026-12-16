# Tópico 2: regras e objetivos, escolha e agência, desafio e dificuldade, falha e punição (subtópicos 2.3 a 2.6)

Data da pesquisa: 2026-12-04. Material anterior a 2020 está marcado como **[histórico]**: os princípios continuam valendo, mas os números vêm de jogos e estudos antigos.

Legenda do tipo de fonte e do acesso:
- **[primária lida]**: li o texto original (paper, slides, documentação oficial).
- **[secundária lida]**: li uma reportagem ou resumo escrito por terceiros.
- **[abstract]**: li só o resumo.
- **[snippet]**: vi só o trecho do buscador. Não vale como fato confirmado.

Divisão: o núcleo (2.3 a 2.6) vale para qualquer engine. Tudo o que é específico do Roblox fica na seção "Camada Roblox".

---

## 2.3 Regras e objetivos: como escrever regras e metas claras e verificar se o jogador entendeu

### Takeaway
A literatura separa três camadas de regra: a lógica interna (constitutiva), a regra escrita ou ensinada (operacional) e a etiqueta não escrita (implícita). Na prática, deixar regras e metas claras é um problema de comunicação e feedback: o jogador precisa saber o que pode fazer, o que acontece quando faz e por que ganhou ou perdeu. Isso se testa observando, não perguntando.

### Cited Findings
- **Três camadas de regra (Salen e Zimmerman, *Rules of Play*, MIT Press, 2003) [secundária lida, só resumos; histórico].**
  - Constitutivas: a estrutura lógica e matemática por baixo do jogo.
  - Operacionais: a regra "como escrita", com as instruções e restrições de um manual.
  - Implícitas: etiqueta e comportamento não escritos (exemplo citado: "não quebrar o console quando morrer").
  - Fontes secundárias apontam que a fronteira entre operacional e implícita é borrada e que esses termos não são padrão na indústria.
  - Fontes: [IxDF](https://ixdf.org/literature/article/the-rules-of-play-directing-gamer-and-user-behaviour); [Chemeketa CIS125G reader](https://computerscience.chemeketa.edu/cis125greader/GamesAsSystems/Rules.html); [Wikipedia, Rules of Play](https://Www.wikipedia.org/wiki/Rules_of_Play).
- **Sid Meier, GDC 2012, "Interesting Decisions" [secundária lida; histórico]** ([Game Developer](https://www.gamedeveloper.com/design/gdc-2012-sid-meier-on-how-to-see-games-as-sets-of-interesting-decisions)):
  - Recomenda "errar para o lado de dar informação demais ao jogador".
  - Convenções familiares do gênero tranquilizam. Um resultado inesperado de um input familiar é "desconcertante".
  - Temas conhecidos (história, zumbis) deixam o jogador trazer conhecimento prévio sobre as regras.
- **Meier, mesma palestra [secundária lida]:** a pior resposta a uma decisão é simplesmente seguir em frente sem feedback. Até um som ou efeito visual pequeno ajuda o jogador a sentir que a escolha contou. Ele também pede que contratempos sejam tratados para que o jogador "entenda o que deu errado e como responder da próxima vez" ([Game Developer](https://www.gamedeveloper.com/design/gdc-2012-sid-meier-on-how-to-see-games-as-sets-of-interesting-decisions)).
- **Juul, "Fear of Failing?" (2009) [primária lida, versão web; histórico]** ([jesperjuul.net](https://www.jesperjuul.net/text/fearoffailing/)):
  - Jogadores que atribuíram a falha a "eu cometi um erro" deram nota 4,9 ao jogo. Os que disseram "o jogo era difícil demais" deram 3,9 (p<0,016).
  - Implicação direta para regras: o jogador precisa conseguir ler a causa da derrota.
- **Juul, mesmo texto [primária lida]:** quando perguntados como sabem que um jogo está fácil demais, as respostas foram:
  - 36%: falta de desafio.
  - 27%: não precisam mais repensar a estratégia.
  - 6%: nunca falham.
  - 5%: o desempenho não é medido.
  - Ou seja, metas sem medição de desempenho visível também esvaziam o jogo.
- **Roblox, "Onboarding techniques" [primária lida, oficial]** ([Creator Docs](https://create.roblox.com/docs/production/game-design/onboarding-techniques)). O guia trata de comunicar metas, não de dificuldade:
  - Elementos visuais temporários (setas, partículas, trilhas, placas).
  - Tutoriais contextuais disparados pela própria jogada.
  - Dicas temporizadas que só aparecem para quem está travado.
  - Adiar informação não essencial para sessões futuras "reduz o que precisam aprender e lembrar na primeira sessão".
- **Roblox, mesmo guia [primária lida]: como calibrar uma dica temporizada.**
  - No exemplo hipotético "Plant", a maioria dos testadores apertou o botão de semente em até 10 s. Por isso o destaque aparece aos 11 s e só ajuda quem sobrou.
  - Sugere um teste A/B entre atraso de 5 s e de 10 s, usando Experiments.
  - A dica não deve vir cedo demais (tira a chance de descobrir sozinho) nem tarde demais (frustra).

### Inferences
- **Checklist para escrever regras e metas** (síntese minha das fontes acima):
  1. Uma meta primária visível o tempo todo (HUD ou marco no mundo).
  2. Toda condição de derrota precisa ter causa legível no momento em que acontece (o que te matou, de onde veio).
  3. Toda ação relevante precisa de feedback imediato.
  4. Regras novas são ensinadas no ponto de uso, não antes.
  5. Metas implícitas (explorar, colecionar, se exibir) precisam de algum espaço no jogo que as reconheça.
- **Testes de compreensão:**
  - **Teste de verbalização:** depois de 2 a 3 minutos, perguntar ao testador "o que você está tentando fazer agora?" e "por que você morreu?". Respostas como "o jogo é injusto" ou "não sei" indicam falha de legibilidade, com base no achado de Juul sobre atribuição de falha.
  - **Teste da primeira ação:** medir quanto tempo cada testador leva até a ação-alvo e posicionar a dica logo depois do ponto em que a maioria já agiu, como no método do exemplo "Plant".
  - **Métrica de abandono por etapa** do funil de onboarding (ver a seção Roblox).
- **Modos de falha:**
  - Meta escondida em texto longo (pior no celular e para quem ainda não lê bem).
  - Regra que muda sem aviso.
  - Derrota sem causa visível.
  - Excesso de metas simultâneas na primeira sessão.

### Gaps
- Não li o texto original de Salen e Zimmerman. Os resumos podem simplificar.
- Não encontrei estudo empírico que meça diretamente a "clareza de objetivos" com protocolo padronizado. Existem escalas de experiência do jogador, como o PXI citado por Cuerdo, que incluem "clarity of goals", mas não as li.

---

## 2.4 Escolha e agência: decisões significativas, risco e recompensa, trade-offs; como detectar escolhas dominantes ou falsas

### Takeaway
Uma escolha é interessante quando custa algo, depende da situação, tem efeito duradouro, deixa o jogador expressar seu estilo e vem com informação e feedback suficientes. É falsa quando tem resposta óbvia, quando é aleatória ou quando uma opção domina as outras. Em PvP, a ameaça principal é a jogada dominante sem contra. Mais conteúdo e mais customização podem reduzir o número de opções viáveis.

### Cited Findings
- **Sid Meier, GDC 2012 [secundária lida; histórico].** "Games are a series of interesting decisions" ([Game Developer](https://www.gamedeveloper.com/design/gdc-2012-sid-meier-on-how-to-see-games-as-sets-of-interesting-decisions)).
  - Uma escolha é interessante quando:
    - tem trade-off (a espada grande custa 500 de ouro; o carro mais rápido faz curva pior);
    - depende da situação ("good decisions are situational");
    - permite expressar o estilo de jogo (cauteloso ou agressivo);
    - persiste no tempo;
    - envolve risco contra recompensa;
    - opõe curto prazo a longo prazo (maravilha contra biga);
    - permite customização (nomear a cidade).
  - Uma escolha é desinteressante quando:
    - a resposta é óbvia;
    - a aleatoriedade substitui a decisão;
    - há sobrecarga (decisões complexas uma atrás da outra);
    - há subcarga (decisões triviais em momentos lentos).
  - Segundo a reportagem, ele corta cerca de um terço das ideias por não serem divertidas.
- **Meier sobre a palestra [secundária, só resumo do Escapist]:** reconhece que a definição funciona mal para jogos de ritmo e certos puzzles ([Escapist](https://www.escapistmagazine.com/v2/gdc-2012-sid-meier-sees-interesting-decisions-even-in-rhythm-games/)).
- **David Sirlin, "Balancing Multiplayer Games", partes 1 a 3 [snippet de busca para as citações; histórico]** ([parte 1](https://www.sirlin.net/articles/balancing-multiplayer-games-part-1-definitions); [parte 2](https://sirlin.net/articles/balancing-multiplayer-games-part-2-viable-options); [parte 3](https://www.sirlin.net/articles/balancing-multiplayer-games-part-3-fairness)):
  - Balanceamento é ter "um número razoavelmente grande de opções viáveis". Justiça é "jogadores de mesma habilidade têm chance aproximadamente igual de vencer".
  - "A pior coisa num jogo multiplayer competitivo é um movimento dominante", que provavelmente não tem contra real.
  - Propõe verificar o "Yomi Layer 3" (contra do contra do contra) para detectar dominância.
  - Nem toda situação local precisa ser equilibrada. Situações tipo xeque-mate são aceitáveis.
  - Muita customização "parece dar mais opções, mas tende a dar muito menos opções viáveis".
  - Não li os artigos inteiros nesta sessão.
- **Smeddinck et al., CHI 2016 [primária lida]** ([PDF](https://www.cs.mcgill.ca/~jeromew/data/COMP766/CHI2016/p5595-smeddinck.pdf)):
  - O jeito de oferecer a escolha de dificuldade (menu, embutida no mundo ou automática) afetou a autonomia percebida (PENS). Outras medidas de experiência não mudaram como esperado.
  - "A maioria dos jogadores expressa preferência por escolhas manuais de dificuldade."
  - Relevante para agência: a própria decisão de dificuldade é uma escolha que mexe com autonomia.

### Inferences
- **Como detectar escolha dominante ou falsa:**
  - **Telemetria de escolha:** se uma opção aparece em mais de ~70 a 80% das escolhas de jogadores experientes, ou tem taxa de vitória muito acima das alternativas, suspeite de dominância. O limiar numérico é heurística minha, não vem de fonte.
  - **Teste de inversão:** pergunte se existe uma situação de jogo em que a opção B é claramente melhor que a A. Se não existe, a escolha é falsa (critério situacional de Meier).
  - **Teste de descrição:** peça ao jogador para explicar por que escolheu. "Tanto faz" indica escolha sem peso. "É óbvio" indica dominância.
  - **Teste de Yomi:** para cada opção forte, liste o contra e o contra do contra. Opção sem contra é dominante (Sirlin).
  - **Teste de feedback:** depois da escolha, o jogo mostra a consequência em segundos? Se não, a escolha parece falsa mesmo quando é real (Meier).
- **Risco e recompensa por contexto** (síntese):
  - **Obby, plataforma de precisão:** rota opcional mais difícil, com moeda ou atalho. O risco é perder tempo, não progresso.
  - **Roguelike:** escolhas de build com trade-off forte, porque a run inteira está em jogo.
  - **PvP:** opções com contra explícito; evitar customização que gere meta único.
  - **Cozy:** escolhas expressivas (decorar, nomear) sem punição. A agência vem da expressão, não do risco.
  - **Público jovem:** poucas opções por vez (o critério de sobrecarga de Meier pesa mais), consequência visível na hora e reversível.

### Gaps
- Não li os textos completos de Sirlin nem assisti ao vídeo de Meier no GDC Vault. As citações acima vêm de reportagem ou snippet.
- Não encontrei estudo empírico recente (2020 a 2026) com métrica padrão para "meaningful choice".

---

## 2.5 Desafio: curvas de dificuldade, DDA, modos de dificuldade e assistência, maestria; evidência sobre aceitação de DDA e assistência oculta ou visível

### Takeaway
O DDA documentado mais citado (o AI Director de Left 4 Dead) ajusta o **ritmo**, não a **amplitude** da dificuldade. Os estudos sobre DDA mostram efeitos pequenos ou mistos na diversão. Escolhas manuais ou embutidas tendem a dar mais autonomia percebida, e há indícios de que revelar o DDA depois do jogo reduz a sensação de conquista em jogadores orientados a conquista. Modos de assistência visíveis (Celeste) funcionam quando o texto não humilha quem os usa.

### Cited Findings
- **Left 4 Dead, Michael Booth (Valve), GDC 2009, "The AI Systems of Left 4 Dead" [primária lida, slides; histórico]** ([PDF](https://cdn.fastly.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf)).
  - **Inspiração:** o ritmo de Counter-Strike, "spiky", com tensão quieta pontuada por combate imprevisível. "Combate constante e imutável cansa"; "longos períodos de inatividade entediam".
  - **Intensidade do sobrevivente:**
    - Sobe com dano recebido (proporcional ao dano).
    - Sobe ao ser incapacitado ou puxado ou empurrado de uma borda.
    - Sobe quando um infectado morre perto (inversamente proporcional à distância).
    - Decai a zero com o tempo, mas não decai enquanto há infectados atacando.
    - O Director acompanha a maior intensidade entre os 4 sobreviventes.
  - **Fases:**
    - **Build Up:** população total de ameaças até a intensidade cruzar o limiar de pico.
    - **Sustain Peak:** mantém população total por **3 a 5 s** depois do pico.
    - **Peak Fade:** população mínima até a intensidade sair da faixa de pico, esperando uma pausa natural na ação.
    - **Relax:** população mínima por **30 a 45 s**, ou até o grupo avançar o bastante rumo à próxima sala segura. Depois volta a Build Up.
  - **Na fase Relax:** sem wanderers até o time ficar "calmo", sem hordas e sem novos especiais.
  - **Chefes não são afetados** pelo ritmo adaptativo: sem eles o ritmo geral sofreria demais, e eles já servem para quebrar o ritmo.
  - **Frase-chave:** "Algorithm adjusts pacing, not difficulty. Amplitude (difficulty) is not changed, frequency (pacing) is."
  - Booth também diz que a estimativa de intensidade é "crude, yet the resulting pacing works".
- **Smeddinck, Mandryk, Birk, Gerling, Barsilowski e Malaka, CHI 2016, "How to Present Game Difficulty Choices?" [primária lida]** ([PDF](https://www.cs.mcgill.ca/~jeromew/data/COMP766/CHI2016/p5595-smeddinck.pdf)).
  - **Desenho:** estudo 1 com N=40 no jogo casual THYFTHYF, comparando ajuste por menu, embutido e automático. Estudo 2 com N=18 numa versão adaptada de fl0w.
  - **Resultados:**
    - Só a autonomia (PENS) diferiu entre condições.
    - As demais medidas tiveram médias "surpreendentemente parecidas".
    - No estudo 1, 9 participantes falaram positivamente do DDA e 6 negativamente; 20 disseram preferir jogos desafiadores.
    - O ranking de preferência entre condições não foi significativo (Friedman).
  - **Conclusão dos autores:** em design casual prático, "todas as versões podem levar a uma experiência muito parecida". Muitos jogadores dizem preferir escolha manual, mas não reclamaram do DDA.
  - O modo embutido do fl0w aumentou esforço e frustração (NASA-TLX), porque exige procurar objetos especiais para mudar a dificuldade.
- **Aalto University, tese de mestrado, "Dynamic difficulty adjustment in single-player games: player perception on hidden vs. upfront DDA" [snippet; a página bloqueou o acesso]** ([Aaltodoc](https://aaltodoc.aalto.fi/items/940fd4e0-96c6-491a-8613-e0983008f1cf)).
  - Segundo o snippet, quem foi avisado do DDA antes de jogar achou a experiência cerca de 15% mais desafiadora.
  - 22,6% dos jogadores do tipo "achiever", informados do DDA depois do jogo, sentiram a conquista diminuir.
  - Não confirmado: amostra, autor e ano não verificados.
- **Depping et al. (2016), citado em revisão de literatura de uma tese [snippet; fonte terciária]:** revelar o balanceamento dinâmico seria a opção mais segura, porque o dano à sensação de justiça é maior quando o jogador descobre um ajuste oculto. Não li Depping. Não promover a fato.
- **Hunicke, "The Case for Dynamic Difficulty Adjustment in Games", ACE 2005 [snippet; histórico]** ([ACM](https://dl.acm.org/doi/pdf/10.1145/1178477.1178573)): investigou se o ajuste afeta diversão, frustração e percepção de dificuldade. Os snippets sugerem resultado misto. Não li.
- **Denisova e Cairns, CHI PLAY 2015 [snippet]** ([PDF](https://www-users.york.ac.uk/~pc530/pubs/Denisova_CHIPLAY15.pdf)): usaram manipulação de tempo como adaptação oculta justamente porque, se o jogador percebesse, poderia se ressentir dela.
- **Robb e Zhang, Acta Ludologica 2022 [snippet]** ([PDF](https://actaludologica.com/wp-content/uploads/2022/06/AL_2022-5-1_Study-1_Robb-Zhang.pdf)): em experimento com três grupos, o DDA baseado em desempenho teria gerado mais diversão que ajuste incremental ou nenhum ajuste. Não li.
- **Resident Evil 4 (Capcom, 2005), "Game Rank" oculto [snippet de reportagens; histórico]** ([Engadget, 2015](https://www.engadget.com/2015-06-03-resident-evil-4-difficulty.html)):
  - Reportagens descrevem um sistema oculto que escala a dificuldade conforme o desempenho.
  - Uma fonte diz que a Capcom nunca divulgou o sistema oficialmente, e que o sigilo impede que o jogador "trapaceie" o sistema se machucando de propósito. Atribui um sistema parecido a Max Payne (Remedy).
  - Guias de speedrun que fizeram engenharia reversa dos valores se contradizem sobre quando o rank reseta ([speedrun.com guia 1](https://www.speedrun.com/re4console/guide/3sahj); [guia 2](https://www.speedrun.com/re4pc07/guides/qorc9)).
  - Não encontrei declaração de Mikami sobre a intenção do sistema.
- **Celeste (Maddy Thorson e Noel Berry, 2018), Assist Mode [secundária lida: Vice, 16/09/2019]** ([Vice](https://www.vice.com/en/article/celeste-assist-mode-change-and-accessibility)).
  - **Opções:** reduzir a velocidade do jogo, invencibilidade, stamina infinita, pular capítulos.
  - **Mudança de texto:** o original dizia "We believe that its difficulty is essential to the experience". O novo diz "Celeste is intended to be a challenging and rewarding experience".
  - **Motivo da mudança:** Clint "Halfcoordinated" Lexa disse que o texto anterior "felt othering" e deixava jogadores "insultados por precisarem das assistências". O desenvolvedor concordou que o texto "minava sem querer" o propósito do modo. Lexa e a narrative designer Kathy Jones ajudaram a reescrever.
  - **Nome:** segundo snippets, o modo se chamava "Cheat Mode" e foi renomeado por soar "julgador" ([Vice, artigo anterior](https://www.vice.com/en/article/d3w887/celeste-difficulty-assist-mode)).
- **Juul, "Fear of Failing?" (2009) [primária lida; histórico]** ([jesperjuul.net](https://www.jesperjuul.net/text/fearoffailing/)).
  - **Desenho:** protótipo Pac-Man + Snake com 4 níveis e 3 vidas; teste online com N=85.
  - **Resultado:**
    - Quem terminou o jogo **depois de perder algumas vidas** deu a maior nota (4,8).
    - Quem terminou sem perder vida deu 4,0. Quem não terminou deu 3,9.
    - p=0,06, perto da significância.
  - **Teste offline (N=9):** notas mais baixas quando o desempenho foi muito ruim ou muito bom.
  - **Conclusões de Juul:** "winning isn't everything"; a falha "adiciona conteúdo" ao forçar o jogador a repensar a estratégia. Jogadores single-player não procuram desafio extra por conta própria, enquanto multiplayers frequentemente se impõem handicaps. "Um jogo não deve ser nem fácil nem difícil demais."
- **Cuerdo (UCSC, 2022) [primária lida]** ([eScholarship](https://escholarship.org/content/qt58z477g6/qt58z477g6.pdf)): numa amostra de 62 platformers, a maioria dos jogos com checkpoints **aumentava a dificuldade espaçando mais os checkpoints** ao longo do jogo. É uma alavanca de curva de dificuldade independente do obstáculo em si.

### Inferences
- **Regras práticas para DDA:**
  - Prefira ajustar **frequência e ritmo** (quantos inimigos, quando aparecem, pausas) em vez de **amplitude** (dano, vida, precisão do inimigo). É o que Booth fez e é menos detectável como "trapaça".
  - Ajuste oculto que o jogador possa explorar (morrer de propósito para facilitar) é risco real; o caso RE4 é citado justamente por isso.
  - Se o ajuste for revelado depois, há indício (snippet) de perda de conquista em quem é orientado a conquista. Decida antes se o DDA será assumido e mantenha a decisão.
- **Assistências visíveis:**
  - Ofereça como opção sem julgamento moral no texto.
  - Não chame de "trapaça".
  - Separe assistência de acesso (velocidade, stamina) de pular conteúdo.
- **Curva de dificuldade:** dente de serra (introduzir, testar, combinar, descansar) combinado com espaçamento crescente de checkpoints. Juul sugere que o ponto ideal inclui algumas falhas antes do sucesso: zero falhas não é o alvo.
- **Testes:**
  - **Taxa de mortes por segmento:** picos isolados indicam um salto de dificuldade.
  - **Abandono por segmento:** onde o jogador sai.
  - **Pergunta pós-sessão:** "por que você falhou?" (o critério de Juul).
  - **Autonomia:** escala curta tipo PENS.
  - **Exploração do DDA:** observar se o jogador tenta manipular o sistema.

### Gaps
- Não consegui ler a tese de Aalto (bloqueio anti-bot) nem Depping et al. 2016, Hunicke 2005, Constant e Levieux (CHI 2019, "DDA Impact on Players' Confidence") ou Robb e Zhang 2022. A evidência sobre DDA oculto ou visível está fraca (snippets).
- Faltam números oficiais de Celeste (porcentagens exatas de velocidade) e a fala original de Thorson. Não verifiquei o texto atual dentro do jogo.
- Não há fonte primária (Capcom ou Mikami) sobre o Game Rank de RE4.
- Não procurei material de 2024 a 2026 sobre DDA em jogos lançados (por exemplo, palestras recentes do GDC). É uma lacuna de atualidade.

---

## 2.6 Falha e punição: morte, checkpoints, permadeath, perda de progresso, frustração contra motivação

### Takeaway
A falha só motiva quando o jogador se sente responsável por ela. O lugar onde se renasce muda a experiência de formas contraintuitivas: no estudo de Cuerdo, checkpoint automático deu **menos** autonomia e curiosidade que permadeath ou save manual. Mais mortes pioram a percepção de desafio adequado. A punição "branda" (setback) parece ser parte do apelo dos jogos casuais.

### Cited Findings
- **Juul, *The Art of Failure* (MIT Press, 2013) [primária lida, só a página "about"; histórico]** ([jesperjuul.net](https://jesperjuul.net/artoffailure/about.html)):
  - O "paradoxo da falha": jogadores escolhem uma atividade em que vão "quase certamente falhar e se sentir incompetentes".
  - "Games do not purge us of unpleasant emotions; they produce them in the first place."
  - A falha no jogo é do próprio jogador, não de um personagem, e escapar dela (melhorando) é o prazer central.
- **Juul, citação via fonte secundária:** "It is only through feeling responsible for failure (which we dislike) that we can feel responsible for escaping failure (which we like)" (p. 54) ([snippet de busca](https://impactum-journals.uc.pt/matlit/article/download/2182-8830_4-2_16/2229?inline=1)).
- **Crítica [snippet]:** Maynard e Herron contestam a universalidade do paradoxo (mesma fonte acima).
- **Juul 2009 [primária lida; histórico]** ([jesperjuul.net](https://www.jesperjuul.net/text/fearoffailing/)):
  - "Eu errei" = nota 4,9; "o jogo era difícil demais" = nota 3,9 (p<0,016).
  - Jogadores atribuem o sucesso a si mesmos com mais frequência do que a falha (58 contra 34 respostas). Juul chama isso de assimetria de atribuição.
  - Ele sugere que o apelo dos jogos casuais vem da **punição por recuo ("setback")** branda, mais do que da punição por energia.
- **Cuerdo, M. A. M., *Fail and Retry: How Challenge Design in Platformer Games Relates to Player Experience and Traits*, UC Santa Cruz, 2022 [primária lida]** ([eScholarship](https://escholarship.org/content/qt58z477g6/qt58z477g6.pdf)). Inclui o paper "Die-r Consequences", IEEE CoG 2021 ([PDF](https://ieee-cog.org/2021/assets/papers/paper_70.pdf); não abri o PDF da CoG por erro de certificado e li a versão da tese).
  - **Taxonomia (62 platformers):** cinco tipos de local de reset.
    - Permadeath / início do jogo.
    - Início da fase.
    - Checkpoint automático: o mais comum, 30 de 62 jogos.
    - Save point ativado pelo jogador.
    - Sem respawn, nos jogos sem morte.
  - Lugar de respawn ruim ("longe demais ou direto na ação") gera experiência negativa.
  - **Experimento:** platformer 2D, entre sujeitos, N=72 (18 por condição: permadeath, início da fase, checkpoint, save point).
  - **Autonomia** (p=0,021, η²=0,112): permadeath e save point ficaram ligeiramente acima de checkpoint (p=0,037 e p=0,046).
  - **Curiosidade** (p=0,011, η²=0,134): permadeath ficou significativamente acima de checkpoint (p=0,005).
  - **Maestria, imersão e desafio:** sem diferença entre condições.
  - **Número de mortes:**
    - Correlação negativa com maestria (rs=−0,367), desafio (rs=−0,261), autonomia (rs=−0,268) e curiosidade (rs=−0,253).
    - Correlação forte com maestria no grupo "início da fase" (rs=−0,693) e com desafio no grupo checkpoint (rs=−0,610).
    - Imersão correlacionou **positivamente** com mortes no grupo permadeath (rs=0,554).
  - **Interpretação dos autores:**
    - O checkpoint automático tira do jogador a decisão sobre onde renascer e pode parecer "arbitrário" ou "ruim".
    - Em permadeath, "os jogadores sabiam exatamente o que esperar quando morriam".
    - Curiosidade depende do ritmo de revelação: quem renasce em checkpoint vê o nível mais rápido e fica menos curioso.
    - O grupo checkpoint teve mais mortes (posto médio 50,78 contra 21,19 em permadeath), porque o custo baixo incentiva jogar com menos cuidado.
  - **Limitação:** amostra pequena, só jogo 2D curto, jogado online por universitários.
- **"Hades Again and Again" (arXiv 2401.14878) [snippet]** ([arXiv](https://arxiv.org/pdf/2401.14878)): estuda tolerância à frustração e fisiologia num roguelike em que a morte reseta a run. Os autores notam que pequenos erros custam muito progresso. Não li os resultados.
- **Fórum RPG Maker [snippet; anedótico]:** perder de 30 a 45 min de progresso num game over é descrito como desmotivador ([rpgmaker.net](https://rpgmaker.net/forums/topics/10047/)). Opinião de comunidade, não pesquisa.

### Inferences
- **Projeto da falha** (síntese):
  1. A causa da morte deve ser legível (Juul: responsabilidade).
  2. O custo da falha deve ser previsível. Em Cuerdo, a previsibilidade do permadeath compensou parte do custo.
  3. O ponto de respawn deve ficar perto do desafio que matou, sem cair direto em perigo. Em Roblox, isso corresponde ao ForceField de spawn.
  4. Considerar dar ao jogador algum controle sobre o salvamento (save point manual ou checkpoint visível que ele escolhe ativar) para recuperar autonomia.
  5. O espaçamento de checkpoints é uma alavanca de dificuldade, não só de conveniência.
- **Tempo de respawn:** não encontrei estudo que dê o número ideal. Os números concretos que existem são o padrão do Roblox (5 s, ver abaixo) e os 30 a 45 s de "Relax" de L4D, que é ritmo, não respawn. Em obby e plataforma de precisão, a convenção do gênero é reinício quase instantâneo; em PvP, o tempo de respawn é ferramenta de balanceamento. Essa é uma inferência de convenção, não um dado medido.
- **Testes:**
  - **Telemetria:** mortes por segmento, tempo entre morte e nova tentativa, abandono logo depois de morrer (sair em até ~10 s após a morte é um sinal de frustração; limiar heurístico).
  - **Pergunta pós-sessão** sobre a causa da morte.
  - **A/B** entre localizações de checkpoint ou tempos de respawn.

### Gaps
- Não achei estudo publicado com tempos ideais de respawn em segundos.
- Não li o texto completo de *The Art of Failure*: a tipologia de falha (habilidade, acaso, trabalho) não foi verificada.
- Não li o estudo de Hades nem trabalhos recentes (2023 a 2026) sobre permadeath e roguelites.

---

## Contextos e sensações-alvo: matriz por contexto (núcleo, independe de engine)

### Takeaway
Cada contexto busca uma sensação diferente e usa alavancas diferentes de regra, escolha, desafio e falha. A mesma técnica, como checkpoint frequente, pode servir num contexto e quebrar outro.

### Cited Findings
- Ritmo de "picos e vales" para tensão em cooperativo de horror e ação; combate constante cansa ([Booth 2009, primária lida](https://cdn.fastly.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf)).
- Precisão com checkpoint frequente e assistências opcionais, como em Celeste ([Vice 2019, secundária lida](https://www.vice.com/en/article/celeste-assist-mode-change-and-accessibility)). Checkpoint espaçado como escalada de dificuldade em platformers ([Cuerdo 2022, primária lida](https://escholarship.org/content/qt58z477g6/qt58z477g6.pdf)).
- Permadeath aumenta curiosidade e previsibilidade, e a imersão cresce com as mortes ([Cuerdo 2022](https://escholarship.org/content/qt58z477g6/qt58z477g6.pdf)).
- Punição branda por recuo como apelo do casual ([Juul 2009](https://www.jesperjuul.net/text/fearoffailing/)).
- Em PvP, justiça é chance igual entre jogadores de mesma habilidade, e dominância é a pior falha ([Sirlin, snippet](https://www.sirlin.net/articles/balancing-multiplayer-games-part-3-fairness)).
- Público jovem: visual em vez de texto ajuda quem "ainda está aprendendo a ler" ([Roblox Onboarding techniques, primária lida](https://create.roblox.com/docs/production/game-design/onboarding-techniques)).

### Inferences
Matriz de síntese. As colunas de técnica e teste combinam as fontes acima com inferência minha.

| Contexto | Sensação-alvo | Técnicas | O que quebra | Como testar |
|---|---|---|---|---|
| Plataforma de precisão / obby | Maestria, "só mais uma" | Reinício quase instantâneo, checkpoint logo antes do desafio, segmentos curtos, espaçamento crescente de checkpoints, assistência opcional sem julgamento | Respawn lento, morte sem causa visível (hitbox injusta), checkpoint depois de trecho fácil longo | Mortes e abandono por segmento; tempo morte→nova tentativa; "por que você morreu?" |
| Soulslike | Triunfo depois de domínio, tensão | Custo de falha alto mas previsível, inimigo legível (telegraph), atalhos que encurtam a volta | Perda percebida como arbitrária, volta longa e sem desafio até o chefe | Atribuição de falha (eu contra o jogo); taxa de abandono por chefe |
| Roguelike / roguelite | Curiosidade, risco e recompensa, variedade | Permadeath com metaprogressão; escolhas de build com trade-off; runs curtas | Build dominante; perda de horas por erro pequeno sem progresso persistente | Distribuição de escolhas; duração das runs; nova run iniciada após morte |
| Cozy / casual | Calma, alívio | Falha branda ou inexistente; escolhas expressivas; metas opcionais | Punição súbita; pressão de tempo não anunciada | Relato de estresse; sessões repetidas |
| PvP competitivo | Justiça, domínio | Opções viáveis com contra; respawn como alavanca de balanceamento; proteção de spawn | Movimento dominante; spawn kill; snowball sem volta | Taxa de vitória por opção e escolha; reclamações de "injusto" |
| Horror | Tensão e alívio | Ritmo build-up/peak/relax; ajuste de frequência, não de amplitude | Ameaça constante (habitua e cansa); morte que reseta muito e quebra o clima | Curva de intensidade (eventos/min); relato de medo vs. tédio |
| Público jovem (Roblox) | Competência, diversão rápida | Visual > texto; tutorial contextual; dicas temporizadas; falha branda; poucas opções por vez | Texto longo; muitas metas; progresso perdido; punição que parece injusta | Teste da primeira ação; D1; retenção na primeira sessão |

### Gaps
- Não encontrei estudos específicos de horror e dificuldade, nem de soulslike com dados de experiência do jogador. As linhas correspondentes são inferência a partir de princípios gerais.

---

## Camada Roblox (específico da plataforma): APIs de spawn e respawn, onboarding, retenção e público

### Takeaway
O Roblox entrega o básico de falha e respawn pronto: `Players.RespawnTime` (padrão 5 s), `Players.CharacterAutoLoads`, `SpawnLocation` (com ForceField padrão de 10 s), `Player.RespawnLocation` e `Player:LoadCharacterAsync()`. **`LoadCharacter()` está deprecado.** A orientação oficial de onboarding foca em D1, retenção da primeira sessão, tutoriais contextuais e visuais em vez de texto. Isso combina com um público grande de menores de 13 anos.

### Cited Findings
Todos os itens de API foram lidos na documentação oficial de referência (Creator Docs, versão .md, consultada em 2026-12-04) **[primária lida]**.
- **`Players.RespawnTime` (float, leitura e escrita):** "controla o tempo, em segundos, que leva para um jogador renascer quando `Players.CharacterAutoLoads` é true. **O padrão é 5.0 segundos**." Pode ser definido por Script ou direto no objeto Players no Explorer ([Players](https://create.roblox.com/docs/reference/engine/classes/Players)).
- **`Players.CharacterAutoLoads` (bool, padrão true):** indica se os personagens renascem automaticamente. Se for false, o personagem **não aparece** até chamar `Player:LoadCharacterAsync()`, inclusive quando o jogador entra. "Útil em experiências com vidas finitas, como competitivas em que jogadores não renascem até a rodada acabar" ([Players](https://create.roblox.com/docs/reference/engine/classes/Players)).
- **`Player:LoadCharacterAsync()`:**
  - Cria um novo personagem, remove o antigo e **limpa Backpack e PlayerGui**.
  - Não se recomenda chamar de novo antes de `CharacterAppearanceLoaded` disparar.
  - Ordem de eventos: Character definido → CharacterAdded → Changed → aparência → CharacterAppearanceLoaded → parent no DataModel → rig montado e escalado → **move para o spawn**.
  - Faz yield.
  - **`Player:LoadCharacter()` está marcado como "Deprecated: superseded by LoadCharacterAsync()"** ([Player](https://create.roblox.com/docs/reference/engine/classes/Player)).
- **`Player.RespawnLocation`:** se definido, o jogador renasce naquele SpawnLocation, que precisa ser descendente de Workspace e ter TeamColor igual ao do jogador ou `Neutral = true`. Alternativas: mudar o Team do jogador ou mover o personagem com `PVInstance:PivotTo()`. O exemplo oficial "Change Spawn on Touch" faz o jogador renascer no último SpawnLocation tocado, que é o padrão de checkpoint de obby ([Player](https://create.roblox.com/docs/reference/engine/classes/Player)).
- **`SpawnLocation`** ([SpawnLocation](https://create.roblox.com/docs/reference/engine/classes/SpawnLocation)):
  - Pode servir de checkpoint em obstacle course via `AllowTeamChangeOnTouch`: ao tocar, o jogador muda para o time do spawn.
  - **Regras de spawn:**
    - `Neutral = false`: só o time com a mesma TeamColor usa o spawn.
    - `Neutral = true`: qualquer jogador.
    - Com vários spawns elegíveis, **um é escolhido aleatoriamente**.
    - Jogadores podem nascer uns sobre os outros se renascerem em sequência.
  - **`Duration`:** segundos de ForceField no spawn, **padrão 10 s**; com 0 nenhum ForceField é criado. Serve contra "spawn killing", que a documentação chama de "experiência frustrante". O ForceField só protege contra Explosions e armas que usam `Humanoid:TakeDamage()` ou checam ForceField.
  - **`Enabled`:** quando false, não se renasce ali e a troca de time ao tocar fica desligada, mas `BasePart.Touched` continua disparando.
  - Em Studio, um SpawnLocation com `Neutral = false` cria automaticamente um Team correspondente à TeamColor. Isso não acontece se o spawn for criado por script.
- **Onboarding oficial, "Onboarding techniques" [primária lida; a página não mostra data, só "©2026"]** ([link](https://create.roblox.com/docs/production/game-design/onboarding-techniques)):
  - Elementos visuais temporários.
  - Tutoriais contextuais e just-in-time (exemplo: *Squishmallows*).
  - Dicas temporizadas com teste A/B entre 5 s e 10 s via Experiments, com Configs para atualizar o valor sem reiniciar servidores.
  - Adiar informação não essencial.
  - Visuais ajudam no celular (texto pequeno demais) e quem "ainda está aprendendo a ler".
  - Os "primeiros minutos" são a janela crítica.
  - Não traz orientação explícita sobre dificuldade nem falha.
- **Página "Onboarding" e Analytics [snippet; não li a página inteira]** ([Onboarding](https://create.roblox.com/docs/production/game-design/onboarding); [Retention](https://create.roblox.com/docs/production/analytics/retention); [Engagement](https://create.roblox.com/docs/production/analytics/engagement)):
  - O FTUE é julgado pela retenção D1 e por cumprir as metas de onboarding.
  - Progressão não deve bloquear a diversão: deixar conteúdo suficiente disponível na primeira sessão.
  - Terminar o onboarding com um "momento de alegria intencionalmente projetado".
  - Existe um gráfico "New User First Session Retention" (quantos novos usuários continuam jogando X minutos depois de entrar).
  - Sugestão de adaptar onboarding por idade da conta (primeiros 30 dias).
- **Público, cartas aos acionistas de 2026 [snippet; não abri o PDF]:**
  - Q2 2026: ~123 milhões de DAU.
  - Entre usuários **com verificação de idade**: 35% menores de 13, 38% de 13 a 17, 27% com 18 ou mais.
  - Q1 2026: 36% / 38% / 26%.
  - A proporção vale só para quem passou pela verificação de idade, não para todos os DAU.
  - Fontes: [Q2 2026 Shareholder Letter](https://s27.q4cdn.com/984876518/files/doc_financials/2026/q2/Roblox-Q2-2026-Earnings-Shareholder-Letter.pdf); [Q1 2026](https://s27.q4cdn.com/984876518/files/doc_financials/2026/q1/Q1-2026-Earnings-Shareholder-Letter.pdf); [Shacknews](https://www.shacknews.com/article/150208/roblox-daus-grew-10-percent-yoy).

### Inferences
- **Obby, plataforma de precisão no Roblox:**
  - O padrão de 5 s de `RespawnTime` é longo para o ciclo "morre e tenta de novo" do gênero. Reduzir (muitas obbies usam valores perto de 0 a 1 s, por convenção observada e não verificada) ou trocar por teleporte para o checkpoint sem matar o personagem (`PivotTo`).
  - Usar `RespawnLocation` ou checkpoint por toque, mostrando visualmente onde o checkpoint foi salvo. Isso responde ao achado de Cuerdo de que checkpoint automático e invisível reduz autonomia.
  - Para ritmo de precisão, considerar `Duration = 0`: o ForceField de 10 s não serve sem PvP e pode confundir.
- **PvP:**
  - Manter ou ajustar `Duration` contra spawn kill, lembrando que o ForceField só bloqueia dano que o verifica (armas customizadas precisam checar).
  - Rodadas com vidas finitas: `CharacterAutoLoads = false` + `LoadCharacterAsync()` no fim da rodada.
  - Spawn aleatório entre os elegíveis é o comportamento padrão. Para evitar nascer perto do inimigo, é preciso lógica própria.
- **Cuidado com perda de estado:** `LoadCharacterAsync()` limpa Backpack e PlayerGui. Ferramentas e UI que o jogador perde ao renascer aumentam a punição sem querer.
- **Público jovem e sessões curtas:**
  - Falha branda e respawn rápido.
  - Ensinar por visual, não por texto.
  - Metas da primeira sessão alcançáveis em poucos minutos, com um "momento de alegria" no fim.
  - Dificuldade visível e opcional (rota difícil) em vez de DDA oculto que, se descoberto, pode parecer injusto.
  - Medir com D1 e First Session Retention, e testar variações com Experiments.
- **Celular:** botões e indicadores de checkpoint grandes, com feedback visual e sonoro na ativação. A documentação só fala de texto pequeno; o resto é inferência.

### Gaps
- Não encontrei número oficial da proporção de sessões em celular no Roblox em 2026, nem duração média de sessão. Não afirmar números.
- Não encontrei documentação oficial do Roblox sobre dificuldade, DDA ou punição por morte especificamente.
- Não verifiquei os valores típicos de `RespawnTime` em obbies populares. A afirmação "perto de 0 a 1 s" é convenção não verificada.
- A página "Onboarding" (FTUE) e as páginas de Analytics só foram vistas por snippet. Vale uma leitura completa antes de virar regra da skill.
