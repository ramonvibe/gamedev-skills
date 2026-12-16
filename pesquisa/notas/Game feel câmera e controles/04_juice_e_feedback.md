# 5.5 Juice, impacto e feedback momento a momento

**Escopo.** Conhecimento de ofício independente de engine. Netcode, criação de VFX, sound design/mixagem e acessibilidade completa estão em outros tópicos; aqui só entra o recorte de feedback. Pesquisa feita em 30/11 e 01/12/2026.

**Como ler as fontes**
- **[P-dev]** primária: desenvolvedor falando do próprio trabalho, slides, código publicado.
- **[P-doc]** primária: documentação, norma ou diretriz oficial.
- **[P-estudo]** primária: estudo. Salvo aviso, li o texto completo; "só resumo" significa que não li método nem estatística.
- **[S]** secundária: imprensa, revisão que cita outro estudo, tradução, wiki.
- **[O]** opinião ou observação de praticante, sem teste controlado. Uma fonte primária também pode conter só opinião.
- **[trecho de busca]**: vi apenas o trecho devolvido pelo buscador; não abri a página. Confirmar antes de usar como regra.
- **[via resumo]**: a página foi lida por uma ferramenta que a resume, não no texto bruto.
- **Inferência**: conclusão, equação ou pseudocódigo meu. Os números que aparecem em inferências são exemplos aritméticos, não recomendações de tuning.

**Regra para números.** Todo valor de jogo é um exemplo com contexto. "N frames" só significa algo com a taxa de simulação; "N pixels", só com a resolução interna. Conversões para ms marcadas com "≈" são aritmética minha.

---

## 1. O que são game feel, juice, polish e feedback, e o que foi testado?

### Takeaway
Não há definição única. A evidência é mista: juice tende a aumentar apelo visual e preferência, mas competência, imersão e desempenho variam. O melhor resultado para design não é "mais é melhor". É: **o feedback precisa deixar claro o que causou o quê e graduar o sucesso**. Amplificar tudo por igual pode esconder justamente essa informação.

### Cited Findings

**Definições e divergências**
- Swink define game feel como controle em tempo real de objetos virtuais em um espaço simulado, com interações enfatizadas por polish. Pichlmair e Johansen consideram essa definição precisa, mas estreita, porque exclui classes inteiras de jogos. Eles preferem falar do aspecto afetivo da interatividade em tempo real. — [Pichlmair & Johansen 2020](https://arxiv.org/pdf/2011.09201) [P-estudo: survey com mais de 200 fontes; S quanto a Swink]
- O survey separa três domínios: **physicality**, que se ajusta por *tuning*; **amplification**, por *juicing*; e **support**, por *streamlining*. O juicing dá poder ao jogador e comunica a importância dos eventos. O escopo exclui som em profundidade e narrativa. — [mesmo survey](https://arxiv.org/pdf/2011.09201) [P-estudo]
- O survey cita outras lentes: Wilson separa a sensação positiva de controle ("Game Feel") de qualquer sensação comunicada pelo jogo ("game feel"); Rogers fala em "friction"; Anthropy e Clark, em "resistance". — [mesmo survey](https://arxiv.org/pdf/2011.09201) [S]
- "Polish" também varia. Praticantes usam a palavra até para bug fixing e timing de falas. A separação entre polish, juice e mecânica nem sempre se sustenta, e parte do juice serve a quem assiste, não a quem joga. — [mesmo survey](https://arxiv.org/pdf/2011.09201) [S]
- Gray e colegas, a quem o termo é atribuído, descrevem juice como feedback constante e abundante, que faz o jogo parecer vivo e orienta o jogador a cada interação. — [citado em Kao et al. 2024](https://publikationen.bibliothek.kit.edu/1000171104/152952099) [S]
- Hicks et al. (2018) montaram um framework de perguntas a partir das respostas de **17 desenvolvedores** e o refinaram em dois jogos comerciais, Candy Crush Saga e Downwell. Ele inclui consistência, resposta confirmatória, feedback multimodal, relevância, acessibilidade e risco de sobrecarga. É uma ferramenta de análise, não prova de causa. — [Hicks et al., DiGRA 2018](https://dl.digra.org/index.php/dl/article/view/936) [P-estudo]
- Kao et al. (2024) dizem que esse framework praticamente iguala game feel e juiciness. No próprio estudo, limitam o termo a **feedback imediato e excessivo em relação ao input** e alertam que o resultado não cobre todos os sentidos de juice. — [Kao et al. 2024](https://publikationen.bibliothek.kit.edu/1000171104/152952099) [P-estudo]
- "Embellishment" costuma significar feedback que **reforça informação já disponível**. Essa é a definição usada para o visual ([Hicks et al. 2019](https://doi.org/10.1145/3311350.3347171)) e para o háptico ([Singhal & Schneider 2021](https://doi.org/10.1145/3411764.3445463)). [P-estudo; só resumos]
- **Lushness** é enfeite visual *não interativo*, portanto não é juice. — [Meiners et al., FDG 2025](https://publikationen.bibliothek.kit.edu/1000180225/158028424) [P-estudo]
- Entrevistas com **12 audio designers** descrevem juicy audio por ênfase/aumento, coesão/coerência e sinestesia. É um estudo qualitativo sobre conceito, não sobre efeito nos jogadores. — [Hicks, Rogers et al. 2024](https://eprints.staffs.ac.uk/8527/1/3677084.pdf) [P-estudo]

**Estudos de efeito**

| Estudo | Desenho | Resultado | Limites |
|---|---|---|---|
| [Juul & Begy 2016](https://www.jesperjuul.net/text/juiciness.pdf) [P-estudo] | Match-3, 2 versões; n=46; metade em cada versão; 6 min | Nota de qualidade 3,26 → 3,74 (p=.20). Pontuação 49.682 → 40.340 (p=.12). Facilidade de uso 4,57 → 4,43. Sentir-se esperto: p=.44 | Preliminar. **Nada foi significativo**; não prova que juice piora desempenho |
| [Hicks et al. 2019](https://doi.org/10.1145/3311350.3347171) [P-estudo, só resumo] | n=40 com Cuber e Dungeon Descent; n=32 com Quake 3 Arena | Apelo visual sobe em todos. Competência muda só em certas condições | [Kao 2024](https://publikationen.bibliothek.kit.edu/1000171104/152952099) [S] acrescenta: intrassujeitos; sem efeito em usabilidade ou desempenho; curiosidade, competência e presença mudaram em um só jogo |
| [Kao 2020](https://doi.org/10.1016/j.entcom.2020.100359) [P-estudo, só resumo] | Action RPG; N=3018; None, Medium, High e Extreme | None e Extreme ficaram abaixo de Medium e High em tempo de jogo, experiência, motivação e desempenho | Um jogo e uma operacionalização. Os níveis **não são uma escala universal** |
| [Kao et al. 2024](https://publikationen.bibliothek.kit.edu/1000171104/152952099) [P-estudo] | Action RPG online, pré-registrado; N=1699; 2×2 + controle; pelo menos 10 min antes do questionário | Ver abaixo | Um jogo; a condição amplificada ocluía feedback |
| [Singhal & Schneider 2021](https://uwaterloo.ca/haptic-experience-lab/projects/juicy-haptic-design-vibrotactile-embellishments-can-improve) [P-estudo, página do laboratório via resumo + resumo do artigo] | Breakout em celular; n=38; háptica (nenhuma/baixa/alta) × visual (baixo/alto) | Ter háptica melhorou experiência e prazer. Alta e baixa não diferiram, salvo em expressividade | Um jogo. A página não traz estatísticas de teste. [Kao 2024](https://publikationen.bibliothek.kit.edu/1000171104/152952099) [S] relata que não houve efeito em mastery |
| [Meiners et al. 2025](https://publikationen.bibliothek.kit.edu/1000180225/158028424) [P-estudo] | Platformer 2D; n=31; cada pessoa jogou 4 níveis de lushness | Apelo e atratividade sobem. Sem diferença detectada em imersão, competência e carga cognitiva. Moderado e extremo não diferiram | Amostra pequena. Houve comentários sobre distração. Não detectar diferença não prova equivalência. **Não testa juice** |
| Johansen & Cook, Squeezer | n=113, intrassujeitos | Versões feitas por especialistas foram preferidas à versão sem juice; só 2 de 6 versões automáticas foram preferidas | Lido apenas em [Kao 2024](https://publikationen.bibliothek.kit.edu/1000171104/152952099) [S] |
| Jogo em VR: base, juicy, gamificado e combinado | n=36, intrassujeitos | A versão juicy superou a base em competência, autonomia, presença, prazer e preferência, entre outras medidas | Lido apenas em [Kao 2024](https://publikationen.bibliothek.kit.edu/1000171104/152952099) [S]. Pequeno e em VR |

**Kao et al. 2024 em detalhe** — [texto completo](https://publikationen.bibliothek.kit.edu/1000171104/152952099) [P-estudo]
- **Modelo A** (n=678): comparou o controle com feedback amplificado que não dependia de sucesso nem variava. A amplificação *reduziu* effectance (−0,19; p<.05) e competência (−0,43; p<.001). Os coeficientes não são padronizados, em escala de 7 pontos. Não houve efeito direto em prazer nem em tempo voluntário.
- **Modelo B** (n=1699): depender de sucesso *aumentou* competência (+0,45), effectance (+0,26) e curiosidade (+0,29), todos com p<.001. Não houve efeito direto em prazer ou tempo voluntário. Os autores interpretam o ganho em prazer como mediado.
- **Variação aleatória** não mudou a curiosidade. Teve uma associação pequena com prazer (+0,11; p<.05). Curiosidade foi o principal correlato de prazer e o único de tempo voluntário.
- **Explicação proposta, não testada diretamente:** o brilho do golpe no ar cobria os golpes seguintes e os efeitos de acerto e morte. Isso pode ter prejudicado o *outcome binding*, isto é, atribuir o resultado à própria ação. Outra hipótese é que amplificar igualmente balançar, acertar e matar tenha desvalorizado os eventos difíceis.
- Os autores propõem graduar o feedback pela dificuldade (matar > acertar > balançar), mas como **mecanismo para estudo futuro**.
- Segundo a revisão do artigo, 4 de 6 trabalhos anteriores tinham amostras de 26–46 por estudo, com medidas e definições diferentes e baixo poder estatístico. Preferência, apelo e prazer mostram tendência positiva; o resto é misto.

**Juice ou feature associada a "impact feel"**
- Lin et al. ordenaram jogos com NLP sobre comentários da Steam e compararam os 8 primeiros com os 8 últimos. Hit stop, coerência sonora e controle de câmera apareceram como possíveis influências fortes. — [Lin et al. 2022](https://arxiv.org/pdf/2208.06155) [P-estudo]
- É um estudo **observacional**: usou só comentários em chinês e poucos jogos. Quase todos os jogos de luta tinham quase todas as features, e 5 dos 11 jogos de luta eram da Arc System Works. O resumo fala em 19 features, mas a tabela final se refere a 15. — [mesmo artigo](https://arxiv.org/pdf/2208.06155) [P-estudo]

### Inferences
- **Vocabulário operacional sugerido:**
  - *Feedback*: informa estado, causa, resultado ou possibilidade de ação.
  - *Juice*: amplificação sensorial do feedback.
  - *Polish*: acabamento que torna a execução coerente. Nem todo polish amplifica.
  - *Game feel*: resultado percebido de controle, resposta, simulação, câmera e feedback.
  - *Impacto*: subconjunto do feedback que comunica contato, energia, resistência e consequência.
- Hit stop, knockback e recoil de mira **não são juice puro** quando mudam tempo, posição ou regras. São mecânica e precisam de balanceamento.
- **Quando mais juice não ajuda:** quando repete algo já claro, quando o problema é latência ou controle, ou quando o tom pede distância.
- **Quando piora:** quando cobre a causa ou a próxima ameaça, iguala fracasso e sucesso, trava o input, cansa por repetição, estoura o frame ou contradiz peso e material.
- **Possível erro de redação em Kao 2024.** O texto diz que o tempo voluntário vai de 6,17 a 10,18 min e usa 7,9 min como média. Na Tabela 2, esses números são **desvios-padrão**. As médias são 13,31 (controle), 14,76 (maior condição) e 13,86 (geral). Não use 6,17–10,18 como faixa de médias nem o ganho de "10,8%", calculado sobre 7,9. Vale procurar uma errata.
- **Kao 2020 e Kao 2024 não se contradizem necessariamente.** O primeiro varia níveis gerais. O modelo A do segundo testa amplificação uniforme, que cobria outros efeitos. Além disso, o artigo de 2024 chama a menor condição de 2020 de "low", mas o resumo original diz "None".

### Gaps
- Não li o texto completo de Hicks 2019, Kao 2020 e Singhal & Schneider 2021. Faltam tamanhos de efeito e detalhes de implementação.
- Não li diretamente Swink, Gray et al., Squeezer nem o estudo em VR.
- Não encontrei estudo longitudinal sobre fadiga de juice em semanas ou meses.
- Não encontrei estudos que isolem juice em horror, narrativa contemplativa ou simulação realista.
- **"Juice it or lose it" (Jonasson & Purho):** não abri o vídeo nem encontrei slides ou transcrição. Hicks 2018 cita os autores dizendo que um jogo mais juicy é mais divertido ([DiGRA](https://dl.digra.org/index.php/dl/article/view/936)) [S; opinião]. Os estudos acima não sustentam isso como regra geral.

---

## 2. Como criar hierarquia e alinhar as camadas no tempo?

### Takeaway
Defina primeiro **o que o jogador precisa entender**; só depois distribua intensidade. Importância, frequência, urgência, autoria e certeza são eixos diferentes. Todas as camadas devem partir do mesmo evento de contato, mas cada uma pode ter ataque e duração próprios.

### Cited Findings
- A Riot diz que a atenção que uma habilidade chama deve ser proporcional à sua importância. Isso inclui dano, controle, possibilidade de esquiva e impacto no jogo. O VFX deve corresponder à hitbox, o projétil deve mostrar a direção e o ruído deve ser baixo. — [Riot, Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) [P-dev, via resumo; contexto: MOBA competitivo]
- A Riot usa áudio de preparação para avisar sobre magias fortes. Silhueta, traço principal e direção do personagem devem continuar legíveis, inclusive em skins. — [mesma fonte](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) [P-dev, via resumo]
- A Housemarque reservou a háptica mais forte de *Returnal* para ameaças e armas maiores. Com isso, criou uma faixa intermediária para o uso comum e deixou espaço para picos. — [PlayStation Blog](https://blog.playstation.com/2021/05/13/how-housemarque-created-returnals-immersive-dualsense-controller-effects/) [P-dev]
- O Android recomenda háptica muito sutil em eventos frequentes e mais força em eventos importantes. — [Android haptics](https://developer.android.com/develop/ui/views/haptics/haptics-principles) [P-doc; foco geral em apps]
- A Apple avisa que háptica agradável de vez em quando pode cansar com frequência. Pede causa e efeito claros, significado consistente e testes com usuários. — [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/playing-haptics) [P-doc]
- Song (2005) observa que uma animação fraca não se salva com efeitos, que o alvo precisa reagir e que trails ligam poses rápidas. Ele também descreve um *slight camera shake* que reforçou animações frágeis em *Kingdom Under Fire: The Crusaders*. — [Song 2005](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games) [P-dev quanto a KUF, O sobre outros jogos; antigo]
- Um audio designer descreve o golpe pesado como **whoosh → breve queda no som → impacto**. Para ele, a preparação e o contraste aumentam o impacto. — [Juicy Audio 2024](https://eprints.staffs.ac.uk/8527/1/3677084.pdf) [P-estudo qualitativo; O]
- Os mesmos entrevistados alertam para fadiga auditiva, para o exagero ("over juice") e para o fato de que nem todo som pode ser o mais marcante. — [mesmo artigo](https://eprints.staffs.ac.uk/8527/1/3677084.pdf) [O]
- **Caminhos diferentes para peso:** Christian Wohlwend (Naughty Dog) diz que *The Last of Us Part II* combina câmera próxima, shake, vibração e sangue geométrico. Em sua análise externa, *God of War* (2018) reduz o shake. Isso pode custar impacto, mas ajuda a ler os alvos; áudio, arcos amplos, reações exageradas e hit stop compensam. — [PlayStation Blog](https://blog.playstation.com/?p=370399) [P-dev sobre TLOU2; O sobre GoW]
- Essa diferença também aparece dentro da série. Em 2005, Song observou shake em quase todos os ataques do primeiro *God of War*. — [Song 2005](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games) [O; versão diferente da série]

### Inferences

**1. Faça uma tabela de eventos antes dos efeitos**

| Campo | Pergunta | Uso |
|---|---|---|
| Importância | Muda uma decisão ou o estado do jogo? | Define o teto de intensidade |
| Urgência | O jogador precisa agir agora? | Define prioridade e contraste |
| Frequência | Quantas vezes por minuto, inclusive no pior caso? | Define duração, variação e limite |
| Autoria | Eu causei, sofri ou só vi? | Separa feedback próprio, recebido e ambiente |
| Certeza | Previsto ou confirmado? | Evita comemorar um resultado ainda não confirmado |
| Valência | Sucesso, dano, bloqueio, falha ou aviso? | Define a *qualidade* do sinal, não só a força |
| Essencial? | Perder o sinal prejudica a decisão? | Exige pelo menos dois canais e proteção contra corte |

Importância e urgência não são a mesma coisa. Um level up é importante, mas pode esperar. Um passo atrás do jogador pode ser baixo e ainda assim urgente.

**2. Diferencie por qualidade antes de aumentar a força**
- Use forma, direção, ritmo, duração, espectro, posição e material. Se só houver escala e volume, tudo vira "mais alto".
- Monte uma escada com poucos níveis: confirmação, contato, contato forte e marco. Cada nível deve ser reconhecido sem depender do valor exato.
- **Reserve dinâmica.** Se o ataque comum usa o teto, o chefe não tem para onde crescer.
- Nem toda camada precisa crescer junto. Um evento maior pode ter menos partículas, uma silhueta mais limpa e um pouco mais de silêncio.

**3. Controle de frequência (exemplo original)**
```
ganho_decorativo = base[nivel] * relevancia * ajuste_usuario
                   / (1 + k * repeticoes_recentes)
ganho_essencial  = max(piso_legivel, ganho_essencial_base * ajuste_usuario)
```
- `ajuste_usuario` pode valer 0. Se o canal estiver desligado, respeite isso: `piso_legivel` só vale em canais ativos. Se o evento for essencial, use outro canal.
- Reduza primeiro o que é decorativo (brilho, cauda, detritos e shake), não a confirmação.
- O estado do alvo não pode se perder por causa do limite. Ao juntar eventos, mostre um total correto ("12 hits"), não só o último.

**4. Fases e alinhamento**

`t0` é o contato que o jogador entende, não necessariamente o frame em que o código criou o efeito.

| Fase | Animação e mundo | VFX | Câmera e UI | Som e háptica | Erro comum |
|---|---|---|---|---|---|
| **Anticipation** (antes de t0) | Pose, direção, peso | Trail ou carga discreta | Enquadramento, se necessário | Whoosh, carga ou queda | Atrasar o controle para "ganhar peso" |
| **Contact** (t0) | Pose mais legível, correção do ponto de contato | Flash ou spark curto no contato | Kick ou confirmação | Transient e pulso | Camadas partem de eventos diferentes |
| **Reaction** | Alvo cede, resiste ou bloqueia; knockback | Direção e material | Shake decai; UI muda | Body e textura | Mesma reação para acerto e bloqueio |
| **Aftermath** | Recuperação, pose, marca no cenário | Cauda de baixa prioridade | Volta à base | Tail ou silêncio | Cauda esconde a próxima decisão |

- Use um evento único com `id`, instante, posição, normal, direção, material, força, autor, alvo e resultado. Cada camada assina o evento. Não faça um efeito disparar o outro em cadeia, porque atrasos se somam.
- Os **ataques** devem se fundir em torno de t0. Os **picos** não precisam coincidir: o som tem transient imediato, a câmera pode atingir o pico depois e a poeira continua.
- **Contato previsível** (marcador de animação ou ritmo): agende cada canal antes, descontando sua latência: `t_envio = t0 - L_canal`.
- **Contato imprevisível** (hitscan ou física): não há como enviar um sinal no passado. Dispare tudo no mesmo tick e reduza as latências. Atrasar o canal rápido para alinhá-lo ao lento piora a resposta. Só faça isso depois de medir e testar.
- Separe **resposta ao input** de **confirmação do acerto**. O clique pode responder já; a confirmação só ocorre com o acerto. Se ambos soarem iguais, o jogador não distingue "ataquei" de "acertei".

**5. Adaptação por tipo de jogo**

| Contexto | O que priorizar | Onde o exagero quebra |
|---|---|---|
| Ação e brawler | Contato, alvo, peso; pausas por corpo | Multidão, multi-hit, golpes básicos |
| Competitivo e shooter | Direção, confirmação, ameaça, mira estável | Shake, flash, sons iguais, vantagem por cosmético |
| Platformer de precisão | Resposta, bordas, estado do movimento | Câmera instável, deformação confundida com colisão |
| Puzzle | Causa, regra, cadeia e erro | Cascata esconde qual peça reagiu ou atrasa a próxima jogada |
| Horror | Contraste, incerteza controlada, espaço e silêncio | Aviso constante remove tensão; pouca informação parece bug |
| Narrativa e jogo calmo | Gesto, ritmo e significado | Recompensa festiva contradiz a cena |
| Realista e simulação | Material, massa, limites e reações coerentes | Squash, flashes e pausas longas chamam atenção para o truque |
| Ritmo | Relógio de áudio, julgamento claro e calibração | Hit stop global tira o jogo da música |
| VR | Estabilidade da câmera, som, háptica e reação no mundo | Shake da visão e qualquer movimento imposto à cabeça |

- **Exemplos documentados de restrição:**
  - Em *Limbo*, o diretor queria dar destaque ao foley do menino e enfatizar silêncio e sutileza. Os passos perdem volume em movimento contínuo e voltam quando ele para, com variação total de cerca de **15 dB**. — [Entrevista com Andersen, 2011](https://designingsound.org/2011/08/01/limbo-exclusive-interview-with-martin-stig-andersen/) [P-dev, via resumo]
  - Em *Florence*, montar balões de fala fica **mais fácil** quando o casal ganha intimidade; nas brigas, os balões ficam pontiagudos. O próprio gesto carrega o significado. — [Wong no Milanote](https://www.milanote.com/the-work/lead-designer-of-monument-valley-deconstructs-his-latest-game-florence) [P-dev, via resumo]

### Gaps
- Não encontrei um "orçamento de juice" validado nem um número ideal de níveis de intensidade.
- Não abri o guia de VFX da Riot de 2017 (redirecionamento ou arquivo indisponível). As regras de valor e saturação ficaram de fora.
- Faltam evidências diretas para horror, simulação realista e ritmo. Na tabela, esses itens são inferências, exceto *Limbo* como exemplo de restrição sonora.

---

## 3. Como projetar hit stop?

### Takeaway
Hit stop torna visível o contato e simula resistência, mas também **muda o relógio do combate**. Defina quem para, quais relógios continuam, como contatos simultâneos se combinam e o que acontece com o input. Em multiplayer, pause entidades ou a apresentação, não o mundo inteiro.

### Cited Findings

**Tipos**
- **Hit stop** costuma pausar objetos específicos. **Freeze frame** para a tela ou o jogo inteiro. *Holedown* quase para o tempo em vez de congelá-lo. *Samurai Gunn* prende o personagem por alguns frames ao pousar, conforme a altura. — [Pichlmair & Johansen](https://arxiv.org/pdf/2011.09201) [S sobre esses jogos]
- Derek Daniels, que trabalhou em *God of War*, separa **hit pause** de **slowdown**. Os dois podem ser combinados. Ele usa a pausa em impactos e em momentos especiais. — [Daniels 2007](http://lowfierce.blogspot.com/2007/03/why-some-games-feel-better-than-others.html) [P-dev/O; blog antigo]
- A pausa dá tempo para ler golpes rápidos e sugere resistência. Para Song, ela funciona melhor na pose de impacto mais legível. Em KUF, lâminas leves pausavam o atacante, mas armas pesadas **atravessavam** o alvo sem travar. — [Song 2005](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games) [P-dev sobre KUF]
- Em *God of War* (2018), Wohlwend descreve o alvo indo direto para a pose de dor e os dois corpos sendo mantidos no primeiro frame. — [PlayStation Blog](https://blog.playstation.com/?p=370399) [O: análise de outro estúdio]
- A própria equipe confirma que o machado fica preso no inimigo por um instante. — [GamesRadar](https://www.gamesradar.com/uk/how-god-of-wars-combat-team-made-kratos-new-axe-feel-so-good) [P-dev em entrevista]

**Sakurai e *Super Smash Bros.*** — todos os pontos abaixo vêm da [tradução de fãs da coluna na Famitsu, 2015](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/) [P-dev traduzido; via resumo; os tradutores avisam que pode não refletir fielmente o autor]
- Atacante e vítima param pelo mesmo tempo. Mais dano tende a aumentar a pausa, com modificadores por golpe e um teto. Golpes elétricos recebem mais; projéteis, em geral, menos.
- O teto importa em partidas com vários jogadores, porque um terceiro pode atacar quem está parado. Em *Dynasty Warriors*, pausas frequentes contra grupos deixariam o jogo lento.
- A vibração decai durante a pausa. Ela é horizontal no chão, para o pé não entrar no cenário, e vertical no ar. O atacante vibra menos, e a intensidade leva em conta a distância da câmera.
- **A hurtbox não vibra com o visual.** A pose de dor é atingida em uma transição de **4 frames** dentro da pausa. O atacante ainda se move de forma quase imperceptível, e isso pode ser desligado em golpes específicos.

**Valores documentados (não são padrões)**

| Jogo e contexto | Valor | Origem e cuidado |
|---|---|---|
| *Nuclear Throne*, ao acertar; jogo a 30 fps, 320×240 | **10–20 ms** | Nijman em entrevista, citada por [Infovore](https://infovore.org/tag/feel/) [P-dev citado por S; não abri o original]. É menos que 1 frame de 33,3 ms; a fonte não explica a implementação |
| *Celeste* (2018), início do dash | `Freeze(.05)` se a taxa de tempo > 0,25 | [Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) [P-dev]. Se a unidade for segundos e a taxa 60 fps, são ≈3 frames; `Freeze` não está nesse arquivo |
| *Celeste*, lançamento por explosão / saída do dream dash / quebrar spinner na queda | `.1` / `.05` / `.01` | [Mesmo arquivo](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) [P-dev]. **Nem toda pausa vem de um hit.** `.01` s seria menos de 1 frame a 60 fps; o arquivo não mostra o arredondamento |
| SF2 antigos, 60 fps | ≈14 frames, qualquer força (≈233 ms) | [Sonic Hurricane](https://sonichurricane.com/?p=1043) [O/S: medição da comunidade, via resumo] |
| "Maioria" dos jogos de luta analisados pelo autor | Leve ≈9, médio ≈11, forte ≈13 frames (≈150/183/217 ms a 60 fps) | [Mesma fonte](https://sonichurricane.com/?p=1043) [O/S]. Generalização, amostra não definida |
| Projétil em *Street Fighter IV* | 8 frames (≈133 ms a 60 fps) | [Mesma fonte](https://sonichurricane.com/?p=1043) [S: comentário que cita um guia] |
| *Guilty Gear Xrd -SIGN-* | Leve 7, pesado ≈10 frames | [Lin et al.](https://arxiv.org/pdf/2208.06155) [S]. Taxa e método não informados; ≈117/167 ms **só se** a 60 fps |
| *Dragon Ball FighterZ*, ultimate do Goku | ≈1 s no adversário | [Lin et al.](https://arxiv.org/pdf/2208.06155) [S]. É um momento cinematográfico, não um golpe comum |
| *Smash Ultimate*, fórmula básica, sem spirits | `floor(dano×0,65+6)` antes dos modificadores; 15% → 15 frames | [SmashWiki](https://www.ssbwiki.com/Hitlag) [S: comunidade, via resumo]; ≈250 ms a 60 fps |
| Tetos em *Smash* | Melee: 20; Brawl em diante: 30 frames, com exceções | [SmashWiki](https://www.ssbwiki.com/Hitlag) [S]; ≈333/500 ms a 60 fps |

- *Ultimate* também reduz certas pausas com 3 ou mais jogadores quando o valor prévio passa de 10 frames. A wiki lista fatores de 0,925 (3 jogadores) a 0,75 (8). — [SmashWiki](https://www.ssbwiki.com/Hitlag) [S]. *A fórmula completa veio ilegível no resumo; não a reconstruí.*
- *Rivals of Aether* tem campos separados para pausa base, crescimento com o dano do alvo e pausa extra **só no alvo**, que pode ser negativa. — [Documentação do Workshop](https://rivalsofaether.com/hitbox-grid-indexes/) [P-doc]
- **Único teste de duração encontrado:** Tomizawa & Ishikawa usaram 0–0,7 s em 8 níveis, com 15–16 pessoas por cena. A legenda de uma figura indica 24 fps. Em duas cenas, as médias das respostas agradáveis foram 0,37 e 0,39 s; a fronteira estimada com as desagradáveis ficou em 0,537 e 0,55 s. — [SCITEPRESS 2024](https://www.scitepress.org/publishedPapers/2024/124614/pdf/index.html) [P-estudo, via resumo]
  - O público era jovem e o ambiente usava Unity, FEEL e eye tracking. Não houve teste inferencial na fase 2. O tamanho da amostra dessa fase não foi informado. Uma das três cenas não permitiu estimar a fronteira.
  - **Não use ≈0,4 s como valor ideal.** São poucas pessoas, em condições muito diferentes de um combate rápido.

**Mecânica e input**
- Nos jogos de luta analisados pela fonte, um especial no buffer sai quando a pausa termina. A pausa ajuda nos cancels e dá mais tempo de carga. Projéteis param a vítima, não quem atirou, e outros projéteis continuam. Há exceções. — [Sonic Hurricane](https://sonichurricane.com/?p=1043) [O/S, via resumo]
- Em *Smash*, a vítima pode usar SDI durante o hitlag. A pausa, portanto, é uma janela de jogo. — [SmashWiki](https://www.ssbwiki.com/Hitlag) [S]
- Daniels defende que a pausa curta no combo de Kratos não prejudica o ritmo. Nos comentários, um leitor diz que pausas deixam o jogo lento e que os jogadores podem apenas ter se acostumado. — [Daniels 2007](http://lowfierce.blogspot.com/2007/03/why-some-games-feel-better-than-others.html) [O dos dois lados]
- Um jornalista achou os golpes da beta de *Monster Hunter Wilds* (novembro de 2024) mais fracos com menos hit stop. Ele supõe que a redução servia para destacar as mecânicas novas. — [PC Gamer](https://www.pcgamer.com/games/rpg/capcom-if-youre-listening-monster-hunter-wilds-needs-its-hitstop-back) [O/S; **beta**; não verifiquei o jogo final]

**Multiplayer**
- Em rollback, efeitos e sons podem ser recriados ou divergir na ressimulação. O resumo de uma palestra da NetherRealm descreve *Recreatables*, que reutilizam objetos equivalentes, e partículas preditivas. Essa tolerância vale apenas para VFX e áudio, **nunca para regras do jogo**. — [Edgegap sobre MKX e Injustice 2](https://edgegap.com/blog/game-backend-deep-dive-mortal-kombat-x-injustice-2-rollback) [S; não abri a palestra original]

### Inferences

**Por que funciona e quando falha**
- O golpe cruza o contato depressa demais para ser lido. A pausa prolonga essa pose e interrompe o movimento esperado, o que pode sugerir resistência.
- Ela falha quando a pose é ruim, o contato está deslocado, a pausa vem tarde ou o alvo não reage. Também falha quando o golpe deveria atravessar ou quando o ritmo depende de movimento contínuo. Mais tempo não corrige esses problemas.

**Escolha o tipo de pausa**

| Tipo | Boa opção para | Custos |
|---|---|---|
| **Freeze global** | Single-player, evento raro, pausa curta | Para ameaças e ritmo; pode parecer frame drop; precisa de exceções |
| **Slowdown global** | Finalização, leitura de uma ação grande | Muda física, áudio e controle; efeito mais longo |
| **Por entidade** | Melee, coop, luta | Relógios relativos e colisões ficam mais complexos |
| **Assimétrico** | Arma que fica presa, vítima resistente ou alvo leve | Muda vantagem e janela de punição |
| **Só visual** | Competitivo, online, eventos frequentes | Visual pode se separar da hitbox; exige catch-up |
| **Sem pausa** | Projétil, horda, corte limpo, jogo fluido | Outras camadas precisam confirmar o contato |

**Decida quem para**

| Elemento | Padrão para analisar, não uma regra | Pergunta |
|---|---|---|
| Atacante | Para no melee; muitas vezes continua com projéteis | A arma encontra resistência? |
| Vítima | Para ou assume a pose de dor | Há armadura, bloqueio ou invencibilidade? |
| Projétil que causou o hit | Some, atravessa ou fica preso | Ele continua existindo depois do contato? |
| Outros projéteis e inimigos | Continuam na pausa local | Isso pune ou protege alguém parado? |
| VFX do contato | Nasce já; pode usar outro relógio | Se congelar no primeiro frame, o efeito aparece? |
| Câmera | Segue o relógio da câmera | A imagem parece travada? Shake ajuda ou atrapalha? |
| Áudio e háptica | Continuam em tempo real | Reduzir o pitch seria intencional? |
| UI, pausa e menus | Relógio próprio | Dá para pausar durante o efeito? |
| Timers de regra | Decisão explícita | Cooldown, status, i-frames e combo param? |

**Implementação original**
```
ao_confirmar_contato(c):
    se c.id ja processado: retorna
    marcar c.id

    d = limitar(base + ganho * forca_normalizada, minimo, maximo)
    d = d * modificador_golpe * fator_de_repeticao(c.autor)

    # Pausas simultaneas se sobrepoem: use o maior valor, nao a soma
    autor.pausa  = max(autor.pausa,  d * escala_autor)
    vitima.pausa = max(vitima.pausa, d * escala_vitima)
    emitir_feedback(c)                 # relogio proprio

a_cada_tick(dt):
    amostrar_input()                   # nunca depende da pausa
    atualizar_buffer(politica_do_buffer, dt)
    para cada entidade:
        consumido = min(entidade.pausa, dt)
        entidade.pausa -= consumido
        dt_local = dt - consumido      # preserva a sobra do tick
        simular(entidade, dt_local)
```
- Guarde durações em segundos ou em ticks fixos, mas escolha **uma** regra de arredondamento. Não use "N frames renderizados": a 120 fps, isso dura metade do tempo de 60 fps.
- Se a simulação só aceita ticks inteiros, arredonde a pausa ao criá-la, sempre da mesma forma. Não passe um `dt` parcial apenas para algumas partes.
- `fator_de_repeticao` deve usar o estado da simulação se a pausa afetar regras em jogos determinísticos. Configurações locais e distância da câmera só podem mudar a versão visual.
- Calcule a duração *antes* de iniciar a vibração. Assim, ela termina junto com a pausa: `progresso = 1 - restante/total`.

**Escala por força**
- Dano bruto pode ser uma entrada ruim: em RPGs, cresce com o nível. Considere dano relativo, classe do golpe, carga, ponto fraco, massa e resultado (bloqueou, acertou ou quebrou).
- Limite os extremos e teste a curva no conjunto real de golpes. Uma curva linear pode deixar os golpes comuns iguais e usar quase toda a faixa nos raros.
- O *crit* pode se destacar por pose e som, sem pausar mais.

**Multi-hit e multidões**
- Exemplo a 60 fps: um golpe acerta 5 alvos e cada um gera 6 frames. Somar dá 30 frames (**500 ms**); usar o maior valor dá 6 frames (**100 ms**).
- Um ataque com 8 hits de 4 frames gera 32 frames (**≈533 ms**) de pausa, mesmo que cada hit pareça leve.
- Opções: uma pausa por *ataque*; pausa cheia só no primeiro ou último hit; ticks internos leves; ou um limite de tempo parado por janela (`tempo_parado / janela`).
- Acompanhe DPS, duração da animação e tempo sem controle. A pausa pode reduzir o DPS e aumentar o tempo exposto.
- Juntar os hits não pode apagar confirmações essenciais: preserve contagem, dano e direção.

**Input e balanceamento**
- Continue lendo input durante a pausa, inclusive apertar, soltar e direção. O buffer pode expirar por:
  - **Tempo real:** fácil de entender, mas a pausa pode consumir a janela.
  - **Tempo local:** guarda a intenção, mas pode executar um comando antigo.
  - **Híbrido:** estende a janela até um limite claro.
- Teste os comandos antes, durante e no último tick da pausa. Defina também se cancelamentos, pause e ações de emergência podem interrompê-la.
- Em um exemplo simplificado, se o atacante para por `dA` e a vítima por `dV`, a vantagem do atacante muda em `dV − dA`. Recalcule também hitstun, blockstun, i-frames, carga, projéteis e defesa fora do combo.

**Multiplayer: decisão de design**
1. **Pausa visual local:** mantenha as regras e a posição oficial avançando. Segure só a pose e recupere depois. Se a pausa dura `d` e a recuperação dura `c`, a velocidade extra é `1 + d/c`; com 50 ms e 100 ms, a animação roda a **1,5×**. Limite o desvio da hitbox. Não use esse recurso se a pose orienta uma defesa precisa.
2. **Pausa por entidade como regra:** todos precisam usar a mesma duração e o mesmo início. Serve quando ela faz parte do combate. Revise ataques de terceiros e cadeias de pausas.
3. **Pose mantida sem parar o movimento:** combine pose, som, spark e kick. É útil em jogos rápidos ou com muitos jogadores.
- **Nunca pare o mundo oficial por um hit comum.** Quem só observa não deve perder controle nem receber a pausa de outra pessoa.
- Separe *tentativa*, *acerto previsto* e *acerto confirmado*. A previsão pode disparar um retorno leve e reversível. Guarde morte, recompensa e sinais que mudam decisões para a confirmação.
- Use `id` do evento para não repetir som, vibração e shake após correções. Se a confirmação chegar tarde, não repita a pausa inteira: atualize o resultado com discrição.

**Teste de aceitação:** 30/60/120 fps; 1, 5 e 20 alvos; multi-hit; morte durante a pausa; trocas simultâneas; projétil; bloqueio; parry; input no primeiro e último tick; menu; câmera lenta; pausas sobrepostas; terceiro atacante; pacote repetido ou atrasado.

### Gaps
- Não encontrei um valor ideal comprovado nem um estudo forte comparando freeze, slowdown e pausa por entidade.
- Os valores de *Street Fighter* e *Smash* vêm da comunidade; *Guilty Gear* vem de um artigo sem método de medição. Não achei valores oficiais nem entrevistas da Capcom ou Arc System Works com esses números.
- Não abri os vídeos de Sakurai sobre hit stop. A descrição usa a coluna traduzida.
- Não achei fonte de desenvolvedor sobre pausa local em coop ou action online. As opções online são inferências, exceto a parte sobre efeitos em rollback.
- Não verifiquei se a Capcom mudou o hit stop entre a beta e o lançamento de *Monster Hunter Wilds*.

---

## 4. Como implementar screen shake e recoil de câmera?

### Takeaway
Guarde um valor limitado de trauma e transforme-o em intensidade com uma curva convexa. Use ruído contínuo e aplique o deslocamento **apenas na pose final**, sem alterar a base. Um impulso direcional mostra de onde veio a força; ruído sugere agitação. Mira e conforto vêm antes do espetáculo.

### Cited Findings
- Eiserloh propõe trauma entre 0 e 1, aumentos como 0,2 ou 0,5, queda linear e shake igual a **trauma² ou trauma³**. No exemplo, 0,30/0,60/0,90 geram **3%/22%/73%**. Isso corresponde ao **cubo**; o quadrado daria 9%/36%/81% (cálculo meu). — [slides da GDC 2016](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Eiserloh_Squirrel_JuicingYourCameras.pdf) [P-dev/O]
- Ele soma o deslocamento à câmera daquele frame e **preserva a câmera base**. Também prefere ruído suave, como Perlin, a números aleatórios por frame. Isso permite ajustar a frequência, respeitar pausa e câmera lenta e repetir o movimento em replays. — [mesmos slides](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Eiserloh_Squirrel_JuicingYourCameras.pdf) [P-dev/O]
- Ele recomenda translação com rotação em 2D, só rotação em 3D e muito cuidado em VR. Compara shake a sal: pouco deixa sem graça, demais incomoda. — [mesmos slides](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Eiserloh_Squirrel_JuicingYourCameras.pdf) [O: preferência do autor, sem teste com usuários]
- Uma easing com direção relacionada ao evento pode informar mais que um movimento aleatório. — [Pichlmair & Johansen](https://arxiv.org/pdf/2011.09201) [P-estudo/síntese]
- Song descreve golpes horizontais que movem a câmera para o lado e golpes para baixo que a movem para baixo, por poucos frames. O recurso dá peso sem exigir um golpe mais lento. — [Song 2005](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games) [O, observação de jogos]
- No disparo da pistola de *Nuclear Throne*, a câmera recua **6 px para o lado oposto da mira** e o jogo soma **4** ao shake. Esse total é o máximo de pixels em cada direção e cai rápido. O contexto é **30 fps e 320×240**. — [entrevista citada por Infovore](https://infovore.org/tag/feel/) [P-dev citado por S]
- No mesmo exemplo, o projétil anda 16 px por frame com 0–4° de desvio. O inimigo é empurrado a 3 px por frame. A animação de dano começa com **1 frame branco** e 2 frames de reação. A arma recebe `weapon kick = 2`. — [mesma citação](https://infovore.org/tag/feel/) [P-dev citado por S]
- *Celeste* usa shake direcional no dash, com parâmetro `.2`, na direção do movimento. Outras interações usam shake comum. — [Player.cs](https://github.com/NoelFB/Celeste/blob/master/Source/Player/Player.cs) [P-dev; o arquivo não define a unidade do parâmetro]
- Um lerp fixo por frame muda com o FPS, e multiplicar o fator por `dt` ainda não resolve. Uma versão exata usa meia-vida: `fator = 1 - 2^(-dt/meia_vida)`. — [Daniel Holden](https://theorangeduck.com/page/spring-roll-call) [P-dev, artigo técnico]. Molas amortecidas com solução exata também dão o mesmo movimento em qualquer frame rate. — [Ryan Juckett](https://www.ryanjuckett.com/damped-springs/) [P-dev, artigo técnico]
- A XAG 117 pede evitar camera shake, bobbing e motion blur ou permitir desligá-los. *Halo Infinite* ajusta separadamente shake, blur, efeitos de tela e speed lines de **0 a 100%**. — [XAG 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) [P-doc]

### Inferences

**Por que a curva convexa ajuda**
- Com `shake = trauma^p`, dois eventos pequenos quase não balançam a câmera, mas uma sequência cresce de forma perceptível. Se `p` for alto demais, golpes comuns somem e o limite chega de repente.
- A queda percebida depende de `p`. Com queda linear, a amplitude chega à metade nesta fração do tempo total: **50%** (`p=1`), **29,3%** (`p=2`) ou **20,6%** (`p=3`). A fórmula é `1 - 0,5^(1/p)`. Se você mudar a potência, ajuste também a queda.
- Com queda linear, `duracao = trauma_inicial / taxa`. Eventos fortes duram mais. Se a duração deve ser igual, use um envelope por evento.

**Trauma com limite (original)**
```
ao_adicionar_shake(forca, origem, categoria):
    a = limitar01(forca * atenuar(distancia(camera, origem)))
    # Satura em 1. Adicoes do mesmo instante dao o mesmo resultado em qualquer ordem
    trauma[categoria] = min(teto[categoria],
                            1 - (1 - trauma[categoria]) * (1 - a))

por_frame(dt_camera):
    offset = ZERO
    para categoria em categorias:
        trauma[categoria] = max(0, trauma[categoria] - queda[categoria]*dt_camera)
        s = trauma[categoria] ^ potencia[categoria]
        offset += amplitude[categoria] * s
                  * ruido_suave(semente[categoria], tempo_camera*frequencia)
    offset = limitar_total(offset) * ajuste_usuario
    pose_final = combinar(pose_base, offset)
    # Nunca grave pose_final em pose_base
```
- O teto por categoria impede que tiros comuns gastem todo o shake. Um `limitar_total` **suave** evita um tranco ao chegar ao máximo.
- Quando há várias fontes fracas, escolha entre saturar a soma, usar só a maior ou manter 1–2 fontes. Evite soma sem limite.
- Use uma semente diferente por eixo para os eixos não se moverem juntos. Normalize a saída: nem todo ruído Perlin usa a faixa −1 a 1.
- **Cuidado com o ruído:** em implementações comuns, Perlin vale zero nas coordenadas inteiras. Se a amostra sempre cair nelas, o shake some. Use uma coordenada inicial fracionária e uma frequência que não fique presa à grade.
- Aplique o limite depois de somar os canais e de converter para as unidades da câmera. Faça o mesmo em split-screen, mas separadamente para cada jogador.

**Ruído ou valor aleatório**
- O valor aleatório por frame cria saltos e **muda de aspecto com o FPS**. A 120 fps, há o dobro de posições por segundo em relação a 60 fps.
- O ruído avaliado pelo tempo segue a mesma curva em qualquer FPS, mas taxas baixas mostram menos pontos. Mantenha a frequência bem abaixo de metade do FPS mínimo. Acima desse limite, ocorre aliasing.
- Saltos podem combinar com glitch, pane ou estilo retrô. Use um sample-and-hold com taxa fixa em Hz, não um valor novo por frame.

**Distância**
```
u = limitar01((raio_max - distancia) / (raio_max - raio_min))
atenuacao = u*u*(3 - 2*u)       # exige raio_max > raio_min
```
- Dentro de `raio_min`, vale 1; fora de `raio_max`, vale 0. Não é física, mas evita cortes. Decida se paredes e autoria mudam o resultado.
- Em terceira pessoa, a distância até o **avatar** pode fazer mais sentido que a distância até a câmera. Som e shake devem concordar sobre o que está perto.

**Translação ou rotação**
- Em 3D, a translação move muito os objetos próximos e pouco os distantes. Pode atravessar paredes e parecer que o corpo se deslocou. Isso ajuda a explicar a preferência de Eiserloh por rotação, mas ela **não é universal**: uma câmera distante ou um veículo pode pedir pequena translação.
- Pitch e yaw deslocam a mira. O roll preserva melhor o centro, mas inclina o horizonte e move as bordas. Menos erro na mira **não significa** mais conforto.
- Em 2D com pixel art, arredondar a posição pode causar tremor irregular. Escolha entre passos inteiros no estilo da arte e movimento subpixel na imagem final. Deixe a HUD fora do shake, a menos que haja uma razão clara.

**Impulso direcional e recoil: mola crítica**
```
# x: deslocamento; v: velocidade; w: frequencia angular (rad/s)
ao_receber_kick(direcao, pico_desejado):
    v += direcao * (e * w * pico_desejado)

atualizar_mola(dt):
    c = v + w*x
    decaimento = exp(-w*dt)
    x_novo = (x + c*dt) * decaimento
    v_novo = (v - w*c*dt) * decaimento
    x, v = x_novo, v_novo
```
- Partindo de `x=0` e `v=0`, um impulso `J` chega ao pico `J/(e*w)` em `1/w` segundos. Por isso, `J = e*w*pico` permite definir **o tamanho e o tempo do pico**. Com outro movimento em andamento, o pico muda; aplique um limite.
- Verifiquei a atualização numericamente em 30, 60, 144 e 1000 passos por segundo. Nos mesmos instantes, o resultado é igual. A 30 e 60 fps, porém, o maior ponto *exibido* foi 5,907 para um pico contínuo de 6,0, porque o pico caiu entre dois frames.
- Defina o sentido: força recebida, recuo do autor ou reforço da direção do golpe. Os três são válidos, mas misturá-los em eventos iguais confunde.
- Misture kick (direção e energia) com pouco ruído (textura). O ruído não pode apagar a direção.

**Mira**
- Separe **mira real**, **recoil que muda a mira** e **shake visual**. O recoil de jogo precisa ser controlável e balanceado. Shake visual não deve mudar onde o tiro acerta.
- Se o tiro usa a câmera sem shake, mas a retícula fica no centro da imagem com shake, as duas se separam. Para yaw em um campo de visão horizontal:
  `erro_px = (largura/2) * tan(shake) / tan(FOV_h/2)`
- Com 1920 px de largura e 0,5° de shake, o erro é de **≈8,4 px** com FOV 90°, mas de **≈31,3 px** com FOV 30°. Portanto, reduza o shake com zoom.
- **Soluções:** projetar a mira real na tela e mover a retícula; balançar só a arma ou o cenário próximo; reduzir ou zerar o shake ao mirar. Qualquer opção exige testar a relação entre alvo, retícula e tiro. Calcular o tiro com a câmera em shake deve ser uma regra intencional, não um acidente.
- Em jogos competitivos, trate shake como possível vantagem. Permita reduzi-lo sem alterar o recoil que faz parte do equilíbrio.

**Evitar drift:** guarde a pose base e some o offset uma vez por frame. Se a engine obrigar você a gravar a pose, remova o offset *antes* de qualquer sistema ler a câmera e use `finally` ou equivalente. Ao trocar de câmera, morrer, pausar ou carregar uma cena, defina se o efeito continua, some ou termina. Garanta que `x`, `v` e trauma possam ser zerados.

**Relógio:** escolha de propósito tempo real, tempo do jogo ou uma mistura. Se o shake usa o tempo global durante um freeze, ele também para. Para continuar, use o relógio da câmera. Em replays ou fotos, pode ser preciso travá-lo.

**Teste de aceitação:** 30/60/120/144 fps; frame longo; 1/10/50 explosões; câmera lenta, pausa e hit stop; mira com vários FOVs; parede próxima; troca de câmera; split-screen; opção em 0%; 10 min de disparos contínuos; retorno exato à pose base.

### Gaps
- Não encontrei um estudo que isole screen shake e meça desempenho, enjoo e preferência fora de VR. A busca achou apenas trabalhos relacionados a câmera e cybersickness.
- A regra 2D/3D vem de uma palestra, sem teste. Não há limite universal seguro de graus, pixels ou Hz.
- **"The Art of Screenshake":** não abri o vídeo nem achei uma transcrição. Confirmei apenas o contexto da palestra em [Game Developer](https://www.gamedeveloper.com/design/vlambeer-co-founder-shares-advice-on-building-better-action-games) [S]. Os números vêm de **outra entrevista** com Nijman. Não atribuo a ele listas de "30 truques".

---

## 5. Squash and stretch, recoil, knockback, easing, molas, flashes e trails

### Takeaway
Esses recursos tornam visíveis força, direção e material. Aplique-os a uma **camada visual separada da colisão**. Mantenha a primeira resposta rápida e deixe a expressão para depois. O exagero deve seguir o material e o estilo do jogo.

### Cited Findings
- Squash and stretch mostram rigidez e massa. Lasseter diz que o **volume deve ser constante**. Se um eixo aumenta, os outros diminuem; alinhe a deformação ao movimento. — [Lasseter, SIGGRAPH 1987](https://www.ics.uci.edu/~fowlkes/class/ics162/exercises/lasseter.pdf) [P-dev; texto completo; clássico de animação, não estudo de jogos]
- O stretch pode fazer posições de frames vizinhos se sobreporem e reduzir o strobing quando não há motion blur. — [mesmo artigo](https://www.ics.uci.edu/~fowlkes/class/ics162/exercises/lasseter.pdf) [P-dev]
- Timing comunica peso e tamanho: objetos pesados demoram mais para ganhar e perder velocidade. A quantidade de frames entre duas poses muda o significado do movimento. — [mesmo artigo](https://www.ics.uci.edu/~fowlkes/class/ics162/exercises/lasseter.pdf) [P-dev]
- Jogos precisam equilibrar isso com a resposta. Song descreve espadas pesadas mais rápidas do que seria realista, com movimentos de câmera para manter o peso. Golpes posteriores no combo também podem ser mais rápidos. — [Song 2005](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games) [O]
- Tokuda (*Monster Hunter*) diz que o estresse de armas lentas precisa virar satisfação ao acertar. Para isso, o jogador precisa de opções de movimento que permitam se posicionar. **O impacto também vem da decisão antes do golpe.** — [PlayStation Blog](https://blog.playstation.com/?p=370399) [P-dev]
- Song observa que, sem reação do alvo, o ataque parece vazio. Ele aceita exceções, como um chefe que ignora golpes para contra-atacar. — [Song 2005](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games) [O]
- Trails mostram o caminho de ataques rápidos e podem durar mais que o próprio golpe. — [Song 2005](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games) [O]. Já a Riot avisa que o visual não deve exagerar a área real nem a chance de esquiva. — [Riot](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) [P-dev, via resumo]
- Color flash comunica mudança de estado no objeto ou na tela. — [Pichlmair & Johansen](https://arxiv.org/pdf/2011.09201) [P-estudo/síntese]

### Inferences

**Volume e colisão**
- Se `s` é a escala no eixo unitário `d`, a escala nos outros eixos é:
  - 2D: `k = 1/s`, o que preserva a **área**.
  - 3D: `k = 1/sqrt(s)`, o que preserva o **volume**.
- Em qualquer direção, com `D` dimensões:
  ```
  k = s^(-1/(D-1));  S = k*I + (s-k)*(d * transposta(d))
  ```
  O determinante é 1. Verifiquei em 2D e 3D. Para `s=0,7`, `k≈1,429` em 2D e `≈1,195` em 3D.
- Use `s = exp(u)` e anime `u`. Assim, a escala nunca fica negativa, e `+u` e `−u` são opostos. Mesmo assim, limite `u`.
- Volume constante é uma regra de **material incompressível**, não uma lei do estilo. Fumaça, UI, magia e alguns cartoons podem quebrá-la. Metal rígido pede rotação, vibração ou dano local.
- Hierarquia: `corpo_de_jogo (colisor) → pivo_visual → malha`. Deforme o pivô visual. Confirme que a animação e a física não leem essa escala.
- No pouso, apoie o pivô nos pés; em um golpe, use o ponto de contato. O pivô no centro pode fazer o corpo atravessar o chão. Compense a posição se não puder mudar o pivô.
- Escala no objeto pai pode mudar sockets, partículas, sombras, ragdolls e normais. Teste cada ligação. Se mudar a colisão for uma **mecânica**, mostre isso e teste os limites.

**Easing ou mola**
- **Curva com duração fixa:** boa quando início e fim são conhecidos e o tempo precisa ser exato. *Ease-out* responde rápido e desacelera. *Ease-in* começa devagar e pode parecer lag logo após o input.
- **Mola:** boa quando o alvo muda ou chegam novos impulsos, porque preserva velocidade. Não garante um fim exato; defina uma tolerância para encerrar.
- Em uma mola que parte parada e vai a um alvo fixo, `overshoot = exp(-zeta*pi/sqrt(1-zeta^2))`, para `0<zeta<1`. Exemplos: **37,2%** (`zeta=.3`), **16,3%** (`.5`) e **4,6%** (`.7`). Velocidade inicial ou alvo móvel mudam o valor.
- O overshoot faz sentido em algo elástico ou leve. Em UI precisa, mira, ameaça ou objeto rígido, pode parecer erro. Não deixe números, hitboxes e alvos de clique passarem do valor real.
- Se uma curva for interrompida, comece do valor **e da velocidade atuais** ou use uma mola. Voltar ao início causa um salto.

**Recoil e knockback**

| Tipo | O que muda | Regra |
|---|---|---|
| Recoil visual | Arma, mãos, pose ou câmera | Não altera tiro ou colisão |
| Recoil de mira | Direção real do próximo tiro | Precisa ser previsível e balanceado |
| Reação no lugar | Pose ou osso; raiz fica parada | Bom quando a posição é crítica |
| Knockback | Posição e velocidade reais | É mecânica: paredes, bordas, massa, combo e rede |
| Knockback visual | Malha sai e volta ao corpo real | Limite a distância; não mostre um local falso para ataque ou defesa |

- Direção, contato e reação precisam contar a mesma história. Se o golpe vem da esquerda e o alvo vai para a esquerda, deve haver uma causa visível, como gancho ou explosão.
- O alvo não precisa voar para ter peso. Um alvo pesado pode reagir pouco, com som grave, poeira ou marca no chão. Um chefe pode mostrar que **recebeu** o golpe sem ser interrompido.
- Não empurre o jogador só por efeito: ele pode perder precisão ou cair. Trate esse empurrão como regra.

**Scale pop, flash, cor e trail**
- **Scale pop:** destaca mudança, mas não causa ou direção. Use menos em eventos repetidos. Mantenha fixa a área clicável. Em texto, confira se a palavra cabe e continua legível.
- **Flash:** é curto e fácil de ver, mas pode esconder pose, cor e time. Compare versões no contorno, no corpo e no ponto de contato. Não use flash de tela inteira em hits comuns. Flash invertido também conta na análise de flashes.
- **Cor:** combine com forma, ícone, som, posição ou texto. Reserve cada cor para um significado, como time, raridade ou dano. Teste com fundos claros e escuros.
- **Trail:** deve seguir a trajetória *real* da parte certa da arma. Ligue as posições, inclusive com subframes se necessário, e não una posições de antes e depois de um teleporte. Não prolongue o trail a ponto de sugerir uma hitbox ainda ativa. Se a área real é maior que a arma, mostre-a sem chamá-la de trajetória.

**Polish e resposta**
- O jogador precisa notar **na hora** que o input foi aceito. Não adie o movimento principal só para mostrar mais anticipation.
- Coloque expressão depois do contato ou em partes do corpo que não controlam a ação. Permita cancelar a recuperação se isso couber no design.
- Se uma ação precisa ser lenta por equilíbrio, mostre progresso e compromisso. Se deve ser instantânea, não adicione windup visual.
- **Cartoon:** deformação ampla, smear e overshoot podem combinar. **Realista:** prefira transferência de peso, deformação local, atrito, som e reação do ambiente. **Horror ou narrativa:** às vezes a reação mínima e o tempo após o evento comunicam melhor.

### Gaps
- Não encontrei um experimento que isole volume preservado, overshoot, easing, scale pop ou trail e meça impacto em jogos.
- As divisões entre estilo realista e cartoon são inferências, não regras testadas.
- Curvas e molas são tratadas aqui só como feedback; não comparei bibliotecas.

---

## 6. Como usar partículas como feedback?

### Takeaway
A primeira leitura deve mostrar **onde, para onde e o que aconteceu**. Muita partícula pode cobrir essa resposta. Limite área coberta e sobreposição, não apenas a quantidade.

### Cited Findings
- A análise de Kao et al. (2024) sugere que o brilho dos golpes escondia acertos e mortes e pode explicar parte da perda de competência. É a melhor evidência encontrada de que **cobrir o resultado pode prejudicar**, mas essa causa não foi testada isoladamente. — [Kao et al. 2024](https://publikationen.bibliothek.kit.edu/1000171104/152952099) [P-estudo]
- Lin et al. separam o efeito no ponto de contato dos efeitos que permanecem no alvo. Em *BlazBlue Centralfiction*, golpes de impacto usam um spot; armas cortantes somam um efeito direcional. — [Lin et al. 2022](https://arxiv.org/pdf/2208.06155) [P-estudo quanto à classificação; S quanto ao jogo]
- *Nuclear Throne* usa objetos do cenário para deixar marcas da batalha. O projétil é circular no primeiro frame, o que funciona como um muzzle flash simples, e depois ganha forma de bala. — [entrevista citada por Infovore](https://infovore.org/tag/feel/) [P-dev citado por S]
- A Riot pede hitboxes fiéis ao efeito, direção clara até em projéteis parados e intensidade proporcional à importância. — [Riot](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) [P-dev, via resumo]
- Um artista da Riot relata que designers avaliam a importância de magias em uma escala de 1 a 10. — [Real Time VFX](https://realtimevfx.com/t/anatomy-of-a-league-of-legends-missile-part-2-what-are-we-communicating-with-our-vfx/13062) [P-dev/O; trecho de busca]
- Muitas partículas com alpha causam muito overdraw, e **poucas partículas grandes também podem causar**. A Imagination sugere reduzir a quantidade e usar malhas que acompanhem a parte opaca. — [PowerVR](https://docs.imgtec.com/performance-guides/graphics-recommendations/html/topics/optimal-particle-rendering-on-powervr.html) [P-doc, via resumo; orientação para PowerVR]
- Quando o pool enche, Nystrom sugere ignorar uma **partícula** nova, pois a tela já deve estar cheia. Para **som**, pode ser melhor interromper o mais baixo. O princípio é escolher a perda menos perceptível. — [Game Programming Patterns](https://gameprogrammingpatterns.com/object-pool.html) [P-dev, artigo técnico; O, via resumo]
- Objetos reutilizados podem manter dados antigos. Reinicie todo o estado e solte referências ao devolver o objeto ao pool. — [mesma fonte](https://gameprogrammingpatterns.com/object-pool.html) [P-dev, via resumo]

### Inferences

**Monte em três camadas**
1. **Essencial:** forma clara no contato. Mostra lugar, resultado e, se necessário, direção.
2. **Material:** faísca, poeira, gota ou lasca. Mostra o que foi atingido.
3. **Aftermath:** fumaça, marca e detrito. Mostra consequência e some primeiro quando faltar espaço.

Veja a camada 1 sozinha, em um único frame e em escala de cinza. Se não ficar claro se foi acerto ou bloqueio, adicionar a camada 3 não resolve.

| Aspecto | Use para | Cuidado |
|---|---|---|
| Silhueta | Diferenciar hit, bloqueio, erro e crítico | Não use só mudança de cor |
| Direção | Mostrar a força, a normal ou a saída | Escolha uma regra para cada evento |
| Timing | Forma clara no contato, dispersão depois | Se começar com alpha zero, o contato parece atrasado |
| Duração | Curta para confirmar; longa para consequência | Compare com o intervalo entre eventos |
| Densidade | Energia ou material, não importância por si só | Vários hits se sobrepõem |
| Contraste | Destacar do *fundo atual* | Bloom e HDR podem apagar a forma |
| Profundidade | Mostrar o contato sem cobrir o alvo | Depth, soft particles e sorting podem esconder o efeito |

- A direção pode seguir a velocidade de impacto, a normal da superfície ou uma reflexão. Com `v` de entrada e normal unitária `n`, a reflexão é `r = v - 2*(v·n)*n`. Serve para ricochetes; não serve necessariamente para sangue, poeira ou penetração.
- Para velocidades fora do padrão, trate velocidade quase zero, normal ausente e contato por dentro. Sem esses dados, use um efeito sem direção; não invente uma direção.
- Se a vida média é `L` e há `r` emissões por segundo, o número estável esperado é `N ≈ r*L`. Com 20 hits por segundo, 12 partículas por hit e 0,5 s de vida, são **cerca de 120** ativas. Isso *não* mede o overdraw.
- Aproximação do custo em pixels: `área total desenhada, com sobreposições / área da tela`. Compare GPU e qualidade no mesmo ponto do jogo. Um quad grande quase transparente pode custar mais que muitas faíscas pequenas.

**Prioridade e queda de qualidade**
```
ao_pedir_vfx(e):
    se e.essencial: usar reserva_essencial
    senao se area_coberta + e.area_estimada > limite:
        tentar menor; senao agrupar; senao descartar
    inicializar_tudo(particula, e)
```
- Corte nesta ordem: aftermath → detalhe de material → número e tamanho → efeitos distantes. Mantenha o sinal de contato. Distância é uma medida ruim quando um perigo distante ainda pode atingir o jogador.
- Crie reservas separadas para eventos essenciais e decorativos. Sem reserva, uma explosão decorativa pode impedir o aviso de perigo.
- Agrupe eventos iguais e próximos. Em multidões, use um efeito de área mais marcas simples por alvo. Junte o visual, mas **não apague o resultado de cada alvo** se isso afetar decisões.
- Pooling evita custos de criação e picos de memória. **Não reduz** overdraw, simulação ou shader. Faça warm-up de shaders e materiais se a plataforma precisar.
- Teste o pior caso: o maior número plausível de jogadores, efeitos e hits; câmera próxima; resolução máxima; qualidade mínima; fundo claro e escuro; daltonismo; redução de flashes; 30 e 60 fps.

**Estilos:** em puzzle, use o efeito para ligar a peça movida ao resultado. Em horror, poucas partículas e escuridão podem manter o mistério, mas não podem esconder o estado essencial. No realista, massa, vento e material pesam mais que brilho. Em cenas calmas, uma marca ou poeira pode bastar.

### Gaps
- Não encontrei limites universais de densidade, duração ou área para manter um hit legível.
- A orientação de GPU lida é da PowerVR. Não validei recomendações da Arm, Qualcomm ou consoles.
- Não encontrei um teste de jogadores que isolasse direção, duração ou densidade de partículas.

---

## 7. Como o som confirma, escala e muda a percepção?

### Takeaway
O transient fixa o contato, o body sugere massa e material, e a tail mostra energia e espaço. A variação reduz cansaço, mas não pode apagar o significado. Os limites de sincronia dependem muito do estímulo e da tarefa: **tolerar uma diferença não significa que ela pareça responsiva**.

### Cited Findings

**Design e prioridade**
- Entrevistados em *Juicy Audio* pedem variação, porque até um bom som cansa depois de horas. Também pedem coerência e cuidado com excesso de sons chamativos. — [Juicy Audio 2024](https://eprints.staffs.ac.uk/8527/1/3677084.pdf) [P-estudo qualitativo com 12 profissionais; O]
- Na análise externa de Wohlwend, o machado de *God of War* (2018) combina um impacto grave e forte com um corte agudo no fim. Arcos grandes e reações reforçam o som. — [PlayStation Blog](https://blog.playstation.com/?p=370399) [O]
- Em *Peggle Blast*, aumentar o pitch do **mesmo som** trouxe variação e empolgação sem criar arquivos novos. O limite total de áudio era 5 MB; o jogo saiu com 1,3 MB de efeitos e 3,5 MB de música. — [equipe de áudio, GANG](https://www.audiogang.org/realtime-synthesis-for-sound-creation-in-peggle-blast/) [P-dev, via resumo]
- Em *Candy Crush*, um autor externo notou que cada linha extra de uma jogada usa o mesmo som **um semitom acima**. — [PJ Belcher](https://www.gamedeveloper.com/audio/why-candy-crush-saga-is-so-engaging---an-audio-breakdown) [O; análise externa, via resumo]
- A equipe de *Overwatch* achou que HDR audio não bastava, porque favorece o som mais alto. O jogo estima ameaças por quem olha para o jogador ou atira nele e pela distância. Depois, destaca as maiores e reduz as outras. — [PC Gamer sobre a palestra da GDC 2016](https://www.pcgamer.com/how-overwatch-uses-sound-to-pinpoint-threats-you-cant-see/) [P-dev em matéria S; contexto: shooter de heróis]
- No Wwise, sons podem ficar virtuais por volume baixo ou limite de voz e prioridade. A Audiokinetic sugere, em geral, encerrar sons curtos e virtualizar loops. — [Audiokinetic](https://www.audiokinetic.com/en/how-to-get-a-hold-on-your-voices-optimizing-for-cpu-part-1) [P-doc de ferramenta; trecho de busca]

**Som, colisão, peso e material**
- Sons podem mudar a forma como um movimento visual ambíguo é visto: dois objetos podem parecer se cruzar (*streaming*) ou **bater e voltar** (*bouncing*). — [resumido em estudo de 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7157228/) [S]. O trabalho clássico relacionado, [Sekuler et al. 1997](https://doi.org/10.1038/385308a0), **não foi aberto**.
- Em dois experimentos, objetos com som agudo pareceram mais leves que objetos com som grave; o volume não mudou o peso percebido. — [Takashima 2018](https://doi.org/10.1177/0301006618808937) [P-estudo, só resumo; amostra não verificada; não é estudo de jogos]. Uma [revisão da ICAD 2024](https://icad2024.icad.org/wp-content/uploads/2024/06/ICAD_2024_paper_11.pdf) parece incluir volume entre os fatores [S; trecho de busca]. Essa diferença **não foi resolvida**; o resumo do artigo original diz que o volume não teve efeito.
- Em testes com retorno de força, sons mais agudos e/ou com decay mais curto tenderam a parecer mais rígidos. Só ouvindo, metal pareceu mais rígido que tambor; **com toque**, superfícies com metal modificado pareceram mais macias. Em superfícies macias, sons de contato de objetos rígidos não mudaram a percepção. — [Liu et al. 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5130246/) [P-estudo; o experimento 1 teve **8** pessoas; tarefa de laboratório]

**Sincronia audiovisual: estudo e condição**

Nesta seção, **negativo = som antes; positivo = som depois**, salvo aviso.

| Fonte e condição | Resultado | Não conclua |
|---|---|---|
| [ITU-R BT.1359-1, 1998](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf) [P-doc]: TV NTSC/PAL, testes no Japão, Suíça e Austrália | Detecção: som **45 ms antes** ou **125 ms depois**. Aceitação: **90 ms antes** ou **185 ms depois**, em média | A norma usa o **sinal oposto** (+ = som antes). Trata de ver TV, não de controlar um jogo |
| [Love et al. 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3549984/) [P-estudo]: 28 pessoas; 5 estímulos; julgar sincronia (SJ) | Ponto médio: vídeo primeiro em **20–87 ms**. Flash com bateria: 38 ms; movimento de baterista em pontos de luz: 70 ms | Ponto médio não é atraso ideal. A janela ajustada foi 128–207 ms, mas é uma **medida estatística**, não um limite fixo |
| Mesmo estudo, dizer o que veio antes (TOJ) | Pontos médios com **som primeiro**, de −43 a −95 ms nas condições analisadas | Foram excluídos **100%** em flash com bateria e **67,9%** no baterista em pontos de luz. TOJ e SJ medem coisas diferentes |
| van Eijk et al. 2008: flash com clique e bola quicando | Limite com som antes: cerca de **−109 ms** (flash) e **−78,5 ms** (bola) | [Artigo](https://doi.org/10.3758/PP.70.6.955) **não aberto**; números de trecho de busca. Amostra e ajuste não verificados |
| [Estudo de onset/offset de 2020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7157228/) [P-estudo; li o resumo e trechos] | Grande variação entre pessoas. A ordem ficou mais difícil quando o som vinha logo depois da imagem | Não há um limite que sirva para todos |

- Em **botões na tela** de celular, testados de 0 a 300 ms, a simultaneidade percebida teve pico em **5 ms** (tato), **19 ms** (som) e **32 ms** (imagem) depois do toque. A qualidade caiu entre 70 e 100 ms para tato e som e entre 100 e 150 ms para imagem. — [Kaaresoja et al. 2014](https://doi.org/10.1145/2611387) [P-estudo, só resumo]
- As faixas recomendadas para cada canal foram **5–50 ms** (tato), **20–70 ms** (som) e **30–85 ms** (imagem). Combinações de canais mudam esses valores, como mostra a tese. — [Kaaresoja 2016](https://theses.gla.ac.uk/7075) [P-estudo, só resumo]. Os dados são de botões de celular; **não são uma faixa universal para impactos ou controles**.

### Inferences

**Anatomia do som**
- **Transient:** marca o contato. Retire silêncio do começo do arquivo, alinhe o ataque e veja se compressão ou voz ocupada o escondem.
- **Body:** mostra massa, material e intensidade. Só aumentar os graves não garante peso: alto-falantes pequenos podem não reproduzi-los. Teste harmônicos, duração e contraste.
- **Tail:** mostra espaço, resíduo e consequência. Encurte-a em eventos frequentes. Não corte a tail do sinal essencial antes que ele possa ser entendido.
- Agudo, curto e brilhante pode sugerir rígido ou leve. Grave e longo pode sugerir grande ou pesado. São **hipóteses de design**: material, imagem, toque e contexto podem inverter o resultado.

**Sincronia**
- Meça do contato que aparece na tela até o som que sai do **alto-falante ou fone**, não até a chamada da API. Bluetooth, TV, mixer e áudio do sistema somam atraso.
- Não adicione 38 ou 70 ms "porque o estudo mostrou". Esses números são pontos médios de tarefas específicas. Para contatos interativos, dispare sem atraso intencional, reduza a latência e teste com jogadores.
- Um erro pequeno e constante pode ser menos perceptível que jitter, mas **nenhum estudo acima prova isso para hits de jogos**. Meça a média *e* a variação.
- Em jogos de ritmo, use o relógio de áudio e calibre imagem, som e input separadamente. Não mude o julgamento quando o usuário ajusta apenas a apresentação.

**Variação sem perder significado**
```
escolher_amostra(tipo):
    candidatas = amostras[tipo]
    se tamanho(candidatas) > 1: remover ultima[tipo]
    escolhida = sortear(candidatas)
    ultima[tipo] = escolhida
```
- Varie mais o body e a textura e menos a parte que identifica o evento. Para avisos essenciais, uma assinatura estável pode ser melhor que aleatoriedade.
- Evite grandes variações aleatórias de pitch e volume: elas podem mudar peso, importância ou sequência. Antes de mudar ao acaso, use material, força, posição e contexto.
- Ao juntar sons iguais no mesmo tick, não some todos no volume máximo. Toque um conjunto controlado que ainda comunique a quantidade.

**Pitch crescente**
- Para `n` semitons, a razão é `r = 2^(n/12)`. Uma escala musical evita notas dissonantes; semitons seguidos aumentam tensão. Defina teto, volta ou mudança de timbre antes que o som fique agudo demais.
- Se o pitch depende da velocidade de reprodução, subir o tom **encurta** a amostra. Pitch shift sem mudar a duração pode criar artefatos ou atraso. Escolha de propósito.
- Progressão deve seguir uma regra clara. Ao perder a cadeia, zere-a e comunique o fim. Em horror ou narrativa, uma cadeia que sobe pode parecer recompensa no momento errado.

**Vozes, ducking e silêncio**
- A prioridade deve considerar perigo, autoria, urgência e se o som é essencial. Só depois, volume e distância. O som mais alto não é sempre o mais importante.
- Defina limites por tipo e gerais. Reserve vozes para sinais essenciais. Se estiver cheio, rejeite ou troque pelo som menos perceptível. Um ataque cortado pode fazer um hit parecer perdido; troque primeiro tails antigas.
- **Ducking** abre espaço, mas não deve pulsar em cada tiro. Agrupe eventos e ajuste ataque, queda e recuperação. Não diminua fala ou ameaça essencial para realçar uma moeda.
- O **silêncio** destaca contraste, vazio ou tensão. Uma pequena queda antes do impacto só cabe se não atrasar a resposta. Não silencie uma ação essencial sem outra confirmação.
- **Resposta ou peso:** troque apenas o som e mantenha vídeo, animação e tempos. Depois pergunte separadamente quão rápido, forte, pesado e claro foi. Uma pergunta única como "ficou melhor?" mistura esses efeitos.

### Gaps
- Não encontrei um teste controlado em jogos sobre transient/body/tail, pitch crescente, ducking ou silêncio e percepção de impacto.
- Não li o texto completo de van Eijk 2008, Takashima 2018, Sekuler 1997 ou Kaaresoja 2014/2016.
- Só encontrei trechos sobre limites de voz no Wwise. Não confirmei na documentação regras de sorteio sem repetição ou ducking.
- Não há um único limite audiovisual para todos os eventos de jogo. Faltam estudos com alvos de hit, controles e dispositivos variados.

---

## 8. Como usar vibração e háptica?

### Takeaway
Projete uma **intenção** (clique, pancada, textura ou aviso) e adapte-a ao hardware. Um pulso curto pode virar zumbido em um motor lento. A háptica deve chegar junto com o evento, ter poucos significados claros, poder ser desligada e **nunca ser o único sinal essencial**.

### Cited Findings

**Hardware e controle**
- No XInput, o motor esquerdo é de **baixa frequência** e o direito é de **alta frequência**. São diferentes e causam sensações diferentes. Cada velocidade vai de 0 a 65535; 65535 é 100%. — [Microsoft XINPUT_VIBRATION](https://learn.microsoft.com/en-us/gaming/gdk/docs/reference/input/xinputongameinput/structs/xinput_vibration) [P-doc]
- O GameInput foi pensado para até quatro motores, inclusive nos gatilhos, e também funciona em controles com menos. — [GameInputRumbleParams](https://devdocs.xbox.com/reference/input/gameinput/structs/gameinputrumbleparams) [P-doc; trecho de busca]. Vibração no gatilho é diferente de **resistência** adaptativa.
- **Fontes da TI discordam sobre tempo de início:**
  - [TI 2012](https://www.ti.com/lit/pdf/slyt483) [P-doc de fabricante]: **50–100 ms** para ERM, **40–60 ms** para LRA e normalmente **menos de 15 ms** para piezo. Para ERM, mede o tempo até 90% da aceleração nominal.
  - [TI 2016](https://ti.com/lit/pdf/ssztap9) [P-doc de fabricante]: cerca de **10 ms** para LRA e **20–50 ms** para ERM atingir a intensidade desejada, mesmo com overdrive.
  - Métodos, motores e condições não são iguais. **Meça o aparelho real.** O texto de 2012 promove piezo, portanto há interesse comercial.
- Um LRA pode levar até **300 ms** para parar. Frenagem ativa, com inversão de fase de 180°, pode reduzir isso para cerca de **10 ms**. — [TI 2016](https://ti.com/lit/pdf/ssztap9) [P-doc]
- LRAs funcionam melhor perto de sua frequência de ressonância. Em um exemplo da TI, ela fica em torno de **175 Hz** e varia; rastreá-la aumenta a aceleração. — [TI SLOA194](https://ti.com/lit/pdf/sloa194) [P-doc; exemplo, não valor universal]
- A háptica do DualSense é parecida com um alto-falante, segundo o sound designer de *Returnal*. Isso permite usar técnicas de áudio. A chuva usa pulsos sintetizados em tempo real. — [PlayStation Blog](https://blog.playstation.com/2021/05/13/how-housemarque-created-returnals-immersive-dualsense-controller-effects/) [P-dev]
- *Returnal* direciona o dash para um lado do controle e varia a aterrissagem com a força. Cada item coletado gera um toque. Um pulso próprio avisa que o alt-fire está pronto, **junto com imagem e som**. — [mesma fonte](https://blog.playstation.com/2021/05/13/how-housemarque-created-returnals-immersive-dualsense-controller-effects/) [P-dev]
- Os gatilhos adaptativos de *Returnal* usam meio curso para focar a mira; depois de um clique perceptível, o curso completo ativa o alt-fire. A resistência **separa dois comandos**, além de reforçar a sensação. — [mesma fonte](https://blog.playstation.com/2021/05/13/how-housemarque-created-returnals-immersive-dualsense-controller-effects/) [P-dev]

**Mobile e plataforma**
- O Core Haptics combina eventos **transient** (pulsos curtos) e **continuous** (vibração contínua), com **intensity** e **sharpness**. A Apple pede que a háptica combine com a intensidade e nitidez da animação e que seja opcional. — [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/playing-haptics) [P-doc]
- Um evento contínuo no Core Haptics dura no máximo **30 s**. — [Apple hapticContinuous](https://developer.apple.com/documentation/corehaptics/chhapticevent/eventtype/hapticcontinuous) [P-doc]. É um limite da API, não uma duração recomendada.
- Verifique `supportsHaptics`. O motor pode parar por chamadas, áudio ou app em segundo plano, por isso trate os eventos de parada e reinício. — [Apple, preparação](https://developer.apple.com/documentation/corehaptics/preparing-your-app-to-play-haptics) [P-doc]
- A Apple avisa que a vibração pode afetar câmera, giroscópio e microfone. — [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/playing-haptics) [P-doc]
- O Android separa efeitos **clear**, **rich** e **buzzy**. Rich funciona em menos aparelhos e exige fallback. Entre buzzy e nenhuma resposta ao toque, o Android recomenda **nenhuma**; alertas que precisam chamar atenção podem ser exceção. — [Android](https://developer.android.com/develop/ui/views/haptics/haptics-principles) [P-doc; página atualizada em 26/10/2026]
- Para um **clique de tecla**, o Android sugere **10–20 ms**. Depois de um sinal de 20 ms, o atuador ainda pode vibrar por **20–50 ms**. Por isso, o Android desaconselha vibrações one-shot antigas. — [mesma página](https://developer.android.com/develop/ui/views/haptics/haptics-principles) [P-doc]. **Esse valor não é para todo impacto.**
- O Android pede que imagem, som e háptica sejam criados juntos. Se estiverem dessincronizados, o usuário pode até achar que o motor está com defeito. — [mesma página](https://developer.android.com/develop/ui/views/haptics/haptics-principles) [P-doc]

**Percepção, sincronia e padrões**
- Um estudo de contato cita **24 ms** como menor diferença perceptível entre háptica e som. — [Liu et al. 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5130246/) [S; citação do limite, estudo original não aberto]. Não é um limite para todos os controles e sinais.
- O estudo de Breakout no celular indica que háptica e visual devem ficar **exatamente sincronizados** e que a vibração deve refletir a energia e variar em intensity e sharpness. Ter háptica melhorou medidas, mas "mais" não superou "menos" na maioria. — [University of Waterloo](https://uwaterloo.ca/haptic-experience-lab/projects/juicy-haptic-design-vibrotactile-embellishments-can-improve) [P-estudo, via resumo; um jogo; n=38]
- Em um experimento, nove *Tactons* (3 ritmos × 3 níveis de roughness) tiveram cerca de **71%** de reconhecimento: **93%** para ritmo e **80%** para roughness. — [Brown, Brewster & Purchase](https://core.ac.uk/download/1393758.pdf) [P-estudo; trecho de busca, PDF não aberto]. Os 71% foram confirmados em [Ternes & MacLean 2008](https://www.cs.ubc.ca/labs/spin/sites/default/files/local_pdfs/ternes2008eh_0.pdf) [S]. Adicionar posição como terceiro parâmetro reduziu o reconhecimento. É um resultado de laboratório, **não uma taxa esperada em combate**.
- Segundo a TI, usar ERM em efeitos frequentes, como jogos, gasta a bateria rapidamente. — [TI 2012](https://www.ti.com/lit/pdf/slyt483) [P-doc de fabricante; contexto: dispositivos móveis]

### Inferences

**Comece pela intenção**

| Intenção | Em motores rápidos | Com dois rumble motors | Se não houver háptica |
|---|---|---|---|
| Clique | Transient nítido | Pulso curto no high, se testado; pode ser melhor nenhum | Som seco e mudança visual |
| Pancada | Transient + body que decai | Low com um pouco de high | Pose, som e spark |
| Recuo | Pico direcional curto | Pulso nos dois motores | Animação da arma e som |
| Textura | Pulsos ou forma de onda | Pulsos bem espaçados | Som, partículas e animação |
| Aviso | Ritmo exclusivo e curto | Ritmo, não só força | Ícone ou forma e som |
| Tensão | Crescimento com pausas e teto | Crescimento simples | Pose, áudio e progresso |

- **Low e high não são um equalizador.** Nem todo controle expõe frequência real. Ajuste cada família de motor pela sensação e aceleração medidas. Copiar os mesmos números não gera a mesma sensação.
- Um pulso mais curto que o tempo de resposta do motor pode ficar fraco, atrasado ou variar. Não basta prolongá-lo: isso pode transformar um clique em zumbido. Tente overdrive e frenagem *se a API permitir*, outro efeito ou nenhum.

**Envelope e mistura**
```
renderizar_haptica(dt):
    remover_eventos_encerrados()
    saida = ZERO_POR_CANAL
    para evento em eventos_ativos_por_prioridade:
        intensidade = envelope(evento.ataque, evento.corpo, evento.queda)
        sinal = adaptar_intencao(evento.intencao, aparelho, intensidade)
        saida = misturar_com_limite(saida, sinal)
    enviar(saida * ajuste_usuario, se_mudou_ou_precisa_renovar)

ao_pausar_perder_foco_ou_desconectar:
    limpar_eventos()
    enviar_zero_se_o_dispositivo_ainda_existir()
```
- Amplitude, duração, frequência, ritmo e local mudam a sensação, mas nem todo aparelho permite controlar todos. Guarde a **intenção** do efeito, não só `motor=0,7`.
- Defina prioridades: aviso essencial > evento do jogador > ambiente. Some com limite ou use o maior valor; somas sem limite saturam e apagam diferenças. Um pulso curto pode abrir espaço na textura contínua.
- Evite enviar o mesmo valor a cada frame sem necessidade. Mas algumas APIs exigem renovar a vibração. Leia o contrato e garanta o comando **zero** ao sair.
- Trate pausa, morte, troca de controle, fim da cena e reconexão. Uma vibração presa é um bug grave de conforto.

**Padrões**
- Comece com poucos padrões e ensine cada um com imagem e som. Dê a eles **ritmos diferentes**, não apenas forças. Reconhecer bem no menu não garante reconhecer no combate.
- Teste confusões entre padrões com uma matriz: sinal enviado × resposta. Inclua corrida, mira, controle no colo, luvas, modos de pouca vibração e diferentes controles.
- Não baseie informação competitiva em diferença sutil de motor. Quem joga com mouse, toque ou outro controle perderia esse sinal.

**Áudio e háptica**
- Use o mesmo evento, início e força, mas crie um envelope para cada um. Converter áudio direto em vibração pode transformar música e fala em ruído e apagar o contato. Filtre, extraia os ataques e revise à mão.
- O som pode ter tail longa enquanto a háptica termina rápido. **Combinar não significa copiar a mesma duração.**
- A prioridade também deve combinar: se o som essencial aparece no mix, não o substitua por uma vibração decorativa do ambiente.

**Gatilhos adaptativos**
- Separe **resistência** (força contra o dedo), **vibração no gatilho** e **rumble no corpo**. Uma pode existir sem as outras.
- Se a resistência separa duas ações, cada uma precisa de mapeamento alternativo, posição visível e calibração. Evite exigir força constante, tiros repetidos contra resistência alta ou cliques impossíveis para parte dos jogadores.
- Ao trocar de arma, recarregar, pausar, morrer ou desconectar, remova a resistência. Uma mudança repentina no meio do curso também pode disparar sem querer; teste a transição.

**Latência:** meça do contato ou input até o **movimento físico**, usando acelerômetro. Anote motor, controle, cabo ou rádio, modo de energia, firmware e atraso da tela. Separe início, pico e parada.

**Excesso e bateria:** meça **tempo ativo por minuto** e a soma de `intensidade × tempo` para comparar builds, não como energia real. Para consumo, use aparelhos reais e sessões iguais. Reduza textura contínua e vibração com app em segundo plano. Peça feedback após sessões longas, não só após um hit.

**Fallback:** consulte os recursos do aparelho → use um efeito rich → clear → rumble ajustado → nenhum. **Não use zumbido só para ter vibração.** Mantenha imagem e som em todos os níveis. Na UI, mostre "não disponível neste dispositivo" se o controle de vibração não tiver efeito.

### Gaps
- **Sony:** não encontrei documentação pública sobre motores, limites e gatilhos do DualSense; parte das informações pode exigir acesso de parceiro. Usei apenas um relato oficial de desenvolvedores de *Returnal*.
- Não abri a palestra da GDC 2025 de *Astro Bot*; não uso sua técnica como fonte.
- Não achei um teste comparável da latência ponta a ponta de DualSense, controles Xbox, outros controles e celulares.
- Não encontrei dados recentes de consumo por jogo, fadiga em sessões longas ou número ideal de padrões em combate.
- A recomendação de sincronizar háptica e visual vem de um resumo do estudo. Não li como foi avaliada.

---

## 9. Conforto e acessibilidade

### Takeaway
Intensidade precisa ser ajustável **por tipo de efeito** e nenhum sinal essencial pode usar um único canal. Nas WCAG, um conteúdo passa se respeitar o limite de frequência **ou** de área. Isso reduz risco em condições definidas, mas **não garante que o jogo seja seguro para todos**.

### Cited Findings

**WCAG 2.2: flashes**
- **SC 2.3.1, nível A:** o conteúdo não pode piscar mais de 3 vezes em **qualquer** período de 1 segundo, *a não ser que* fique abaixo dos limites de flash geral e vermelho. — [WCAG 2.3.1, Understanding](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) [P-doc]
- **Passa se uma destas condições for verdadeira:**
  1. há **no máximo 3 flashes gerais e/ou no máximo 3 flashes vermelhos** em qualquer período de 1 segundo; **ou**
  2. a área combinada de flashes simultâneos ocupa **no máximo 0,006 esterradiano** em qualquer campo visual de **10°** na tela, a uma distância típica. Isso é **25%** desse campo. — [definição normativa](https://www.w3.org/TR/WCAG22/#dfn-general-flash-and-red-flash-thresholds) [P-doc]
- **Flash geral:** duas mudanças opostas na luminância relativa, cada uma de **10% ou mais do máximo (1,0)**, quando a imagem mais escura está **abaixo de 0,80**. Pode subir e descer ou descer e subir. — [mesma definição](https://www.w3.org/TR/WCAG22/#dfn-general-flash-and-red-flash-thresholds) [P-doc]
- **Flash vermelho:** qualquer par de mudanças opostas com **vermelho saturado**. A definição de trabalho mais nova, incluída em nota, considera:
  - em uma das mudanças, um estado com **R/(R+G+B) ≥ 0,8**; e
  - diferença entre os estados **maior que 0,2** no diagrama CIE 1976 UCS: `sqrt((u'1-u'2)^2+(v'1-v'2)^2)`. — [definição](https://www.w3.org/TR/WCAG22/#dfn-general-flash-and-red-flash-thresholds) e [conversão de RGB](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) [P-doc]
- **Exceção:** padrões finos e equilibrados, como ruído branco ou xadrez com quadrados menores que **0,1°**, não violam esses limites. — [mesma definição](https://www.w3.org/TR/WCAG22/#dfn-general-flash-and-red-flash-thresholds) [P-doc]
- **SC 2.3.2, nível AAA:** no máximo 3 flashes em qualquer segundo, **sem a exceção** de tamanho ou brilho. — [WCAG 2.3.2](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes.html) [P-doc]
- Para SDR e HDR, o documento explicativo cita a ITU-R BT.1702: há flash geral com mudança de **20 cd/m² ou mais** e estado escuro **abaixo de 160 cd/m²**. No HDR, se o estado escuro tiver **160 cd/m² ou mais**, há flash com contraste Michelson **≥ 1/17**. Teste a versão com maior alcance dinâmico. — [WCAG 2.3.1, Understanding](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) [P-doc informativo]

**As páginas do W3C usam áreas diferentes**
- A definição usa 341×256 px, em uma tela de 1024×768, como aproximação do **campo inteiro** de 10° e pede **25%** dele. — [WCAG 2.2](https://www.w3.org/TR/WCAG22/#dfn-general-flash-and-red-flash-thresholds) [P-doc]
- A técnica G176 chega a **21.824 px²** contínuos (25% de 341×256). — [G176](https://www.w3.org/WAI/WCAG22/Techniques/general/G176) [P-doc informativo]
- O texto explicativo da SC 2.3.1 indica uma área de **87.296 CSS px**, ou seja, os 341×256 px **inteiros**. — [WCAG 2.3.1, Understanding](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) [P-doc informativo]

**O que esses critérios não garantem**
- A distância real pode ser diferente. Quem fica perto, usa zoom ou ampliador pode ver um flash maior do que o limite previsto. O conteúdo também não controla flicker da tela ou do computador. — [WCAG 2.3.1, Understanding](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) [P-doc]
- A XAG 118 acrescenta **padrões espaciais** e diz que flashes mais fracos, se durarem muito, também podem falhar. Flashes repetidos também podem causar problemas a pessoas com enxaqueca, autistas e pessoas com transtorno de processamento sensorial. — [XAG 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118) [P-doc]
- A XAG prefere **remover o risco a avisar sobre ele**, porque algumas pessoas não sabem que têm epilepsia fotossensível. Ela indica testar todos os jogos e cita uma taxa de cerca de **1 em 4.000** pessoas. — [XAG 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118) [P-doc; não verifiquei a fonte epidemiológica]
- **A XAG não usa exatamente os mesmos limites.** Ela fala em aproximadamente mais de 3 flashes por segundo e 20% da tela. Para vermelho, usa `R/(R+G+B) ≥ 0,8` e mudança de `(R-G-B)×320 > 20`. — [XAG 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118) [P-doc]. Não troque esses valores pelos da WCAG.

**Movimento e háptica**
- **SC 2.3.3, nível AAA:** deve ser possível desligar animações de movimento causadas por uma interação, a menos que sejam essenciais. Elas podem causar náusea, tontura e dor de cabeça em pessoas com distúrbios vestibulares. — [WCAG 2.3.3](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) [P-doc, criado para web]
- A XAG 117 recomenda evitar ou desligar shake, bobbing, motion blur e mouse blur. Também pede evitar movimentos repetidos da tela, como weapon sway, quando não são essenciais, e ajustar FOV e câmera. — [XAG 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) [P-doc]
- A XAG 110 pede **desligar a háptica e ajustar sua força**, sem usá-la como único sinal. Ela pode causar desconforto ou dor; alguns dispositivos e próteses também impedem sua percepção. — [XAG 110](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/110) [P-doc]
- As Game Accessibility Guidelines pedem controle da háptica, opção de esconder movimento no fundo e evitar flicker e padrões repetitivos. Nenhuma informação essencial deve depender só de cor ou som. — [lista completa](https://gameaccessibilityguidelines.com/full-list/) [P-doc da comunidade]

### Inferences

**Como usar os limites**
- WCAG foi criada para **conteúdo web**. Em jogos, use-a como referência verificável, junto com XAG e regras da plataforma ou região. Não escreva "epilepsy-safe" só porque o jogo passou.
- Um flash precisa de **duas** mudanças opostas. Um golpe branco que sobe e desce costuma contar como um flash, mas alterar o flash, o fundo e o bloom pode criar outros. Analise o vídeo final, não a lista de eventos.
- Ficar abaixo de 3 eventos por segundo em cada sistema não basta: tiro, dano, raio e UI podem se somar. Da mesma forma, vários inimigos pequenos piscando juntos podem criar uma grande área.
- Como as páginas do W3C discordam, use **21.824 px²** como referência mais conservadora na condição de 1024×768. Não multiplique esse valor pela resolução da TV. Para outra tela, calcule o ângulo visual com o tamanho e a distância reais.
- Não use "passou por área" para justificar flashes rápidos em tela cheia. Prefira menos mudanças, menos contraste e menos área, **sem vermelho saturado piscando**.
- Teste sequências reais, explosões repetidas, chefes, loops, menus, vídeos, HDR, qualidade baixa e interações entre jogadores. Use uma ferramenta especializada. Se houver risco, peça uma análise profissional. **Nunca procure o limite com pessoas sensíveis.**

**Opções mínimas**
- Screen shake: 0–100%.
- Flashes: reduzir intensidade, área e frequência. O modo padrão também precisa ser seguro.
- Movimento reduzido: sem shake, bob, sway, FOV kick, zoom e grandes animações de UI. Preserve informação e tempo de resposta.
- Háptica: desligar e ajustar a força. Se houver suporte, separar rumble e resistência dos gatilhos.
- Efeitos de tela, motion blur e números: controles separados.
- Áudio: volumes separados e alternativa visual para avisos sonoros essenciais.

**Detalhes importantes**
- As opções devem aparecer **antes** de cenas intensas, aplicar na hora e continuar salvas. Se houver uma opção do sistema para reduzir movimento ou háptica, respeite-a, mas permita ajustes no jogo.
- 0% precisa significar **zero**, inclusive em cutscenes, armas, veículos e shake direcional. Reduzir um efeito não pode retirar o único aviso de perigo.
- Reduzir movimento não deve ligar mais flashes ou vibração. Troque por uma mudança estática, som ou forma.
- Não mude hit stop, recoil real, hitbox ou dificuldade sem avisar ao jogador. Se uma opção mudar a mecânica, explique e balanceie seu uso.
- Em toda ação essencial, use pelo menos **dois canais independentes e disponíveis** no aparelho. Cor e brilho são dois sinais visuais, não dois canais. Um controle sem vibração não fornece canal háptico.

### Gaps
- As normas acima não definem shake, hit stop ou vibração seguros para todos. Não encontrei um número universal.
- Não comparei detalhes de leis locais, regras de certificação ou versões novas de ferramentas de teste.
- Outro tópico cobre acessibilidade completa.

---

## 10. Como achar problemas, medir e comparar?

### Takeaway
Primeiro teste o **evento**; depois tempo, percepção, aparência e preferência. Compare uma camada por vez, mas teste também combinações: uma camada pode ajudar sozinha e atrapalhar com outras. Câmeras e contadores medem tempo e falhas, mas **não medem sozinhos impacto, peso, conforto ou prazer**.

### Cited Findings
- Kao 2024 mostra dois cuidados para testes: não mudar dificuldade junto com feedback e verificar se um efeito cobre o outro. Os autores não detectaram diferença de desafio entre as condições, mas a oclusão continuou como possível explicação. — [Kao et al. 2024](https://publikationen.bibliothek.kit.edu/1000171104/152952099) [P-estudo]
- O mesmo estudo distribuiu participantes ao acaso entre condições, variou a ordem das perguntas, testou desempenho da máquina e mediu experiência e tempo voluntário separadamente. — [mesmo estudo](https://publikationen.bibliothek.kit.edu/1000171104/152952099) [P-estudo]. Isso é um exemplo de desenho, **não prova** que tempo de jogo significa prazer. No estudo, prazer e tempo voluntário não tiveram associação significativa.
- Para medir latência em telas sensíveis ao toque, Kaaresoja combinou câmera de alta velocidade (imagem), microfone (som) e acelerômetro (tato). — [Kaaresoja 2016](https://theses.gla.ac.uk/7075) [P-estudo, só resumo]
- Love 2013 mostra que julgar sincronia e dizer o que veio primeiro podem gerar resultados diferentes. A pergunta do teste muda o limite. — [Love et al. 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3549984/) [P-estudo]
- A palestra resumida da NetherRealm diz que partículas foram a maior causa de picos de desempenho no rollback. Isso reforça a necessidade de medir efeitos no pior caso. — [Edgegap](https://edgegap.com/blog/game-backend-deep-dive-mortal-kombat-x-injustice-2-rollback) [S; jogos de luta específicos]

### Inferences

**Diagnóstico: teste a causa antes de mudar o efeito**

| Sintoma | Causas possíveis | Teste que separa as causas | Meça | Exige jogadores? |
|---|---|---|---|---|
| **Hit fraco** | Pose ruim, pouca reação, som sem ataque, evento errado, hierarquia saturada | Compare: só pose; + reação; + som; + pausa. Depois teste o mesmo hit fora e dentro do combate | Pico de áudio, deslocamento, duração e confirmação do evento | Sim, para peso e clareza |
| **Resposta mushy** | Input ou render atrasado, anticipation, fila de animação, easing, pausa longa | Desligue toda a decoração. Grave botão → primeira mudança visível; depois remova anticipation e easing separadamente | Latência média, mediana, p95/p99 e variação; frames até mudança | Sim, para sensação de resposta |
| **Ruído visual** | Cobertura, contraste baixo, camadas com a mesma força, excesso | Isole a camada essencial; troque fundo e número de alvos; desligue uma camada por vez | Área ocupada, overdraw, tempo visível e erros de identificação | Sim, para clareza |
| **Fadiga** | Repetição, pouca variação, volume, brilho, vibração longa | Compare 1 min e uma sessão longa; teste intensidade e frequência separadamente | Eventos/min, uso de cada canal, duração e tempo ativo | **Sim, em sessão longa** |
| **Náusea ou tontura** | Shake, rotação, FOV kick, bob, câmera automática ou frame pacing | **Interrompa** a pessoa se houver sintoma. Sem tentar provocar sintomas, compare modos conservadores e desative movimentos separadamente | Amplitude, velocidade e aceleração angular, FPS, frame pacing | **Sim, com consentimento, opção de parar e cuidado** |
| **Dessincronia** | Evento errado, silêncio no arquivo, fila de áudio, motor lento, Bluetooth, buffer da TV, relógio pausado | Use um contato sintético com flash, clique e pulso. Troque saída de áudio, tela e controle, um por vez | Atraso e jitter de cada saída contra o mesmo t0 | Sim, para ver se o erro é perceptível |
| **Evento perdido** | Filtro repetido, colisão não detectada, limite de pool/voz, ordem de morte, confirmação online | Compare IDs em cada etapa: criado → confirmado → pedido → exibido/tocado. Force muitos hits e morte no mesmo tick | Taxa e motivo de perda por etapa, duplicatas, atraso | Não para achar a perda; sim para ver se foi percebida |
| **Frame spike** | Criação de objetos, shader novo, overdraw, física, áudio, memória | Rode o mesmo replay: sem efeitos; só partículas; sem overdraw; com pool; após warm-up. Compare CPU e GPU | Tempo de frame p50/p95/p99, pico, CPU/GPU, memória e overdraw | Não para achar a causa; sim para medir a percepção |
| **Mira parece errada** | Retícula e tiro diferentes, recoil real, FOV, câmera atrasada | Compare visão com e sem shake, sem recoil, em vários FOVs | Erro retícula–tiro em pixels/graus e acerto | Sim, para precisão e confiança |
| **Hit stop parece lag** | Pausa de mundo, frame drop, áudio também parado, tempo longo demais | Troque pausa por entidade e global. Compare um gráfico de frame time com a linha de pausa | Ticks parados, frame time e relógios | Sim, para o significado |
| **Câmera não volta** | Pose com shake salva como base, impulso preso, troca de câmera | Mantenha o alvo parado, some impulsos, zere e compare as poses | Erro final entre pose e base | Não, salvo se o erro for visível |
| **Vibração presa** | Zero não enviado, evento sem fim, pausa ou desconexão | Pause, morra, troque e desconecte em cada fase do efeito | Saída do controle após cada evento | Não para o bug; sim para conforto |

**Registre o caminho de cada evento**
```
evento_id, seed, t_input, tick_contato, t_contato,
estado: previsto|confirmado|rejeitado,
t_pedido[canal], t_iniciado[canal], motivo_de_descarte[canal],
pausa_autor, pausa_vitima, frame_ms_cpu, frame_ms_gpu
```
- Em cada canal, os dados são: pedido, iniciado, descartado ou juntado. `playSound` ter retornado não prova que o som saiu. Um log do jogo também não mede a tela, o alto-falante ou o motor.
- Use IDs aleatórios sem dados pessoais e guarde apenas o necessário. O registro não pode mudar o frame time; compare com ele desligado.

**Medição física**
- Grave o botão ou um LED ligado diretamente ao input, a imagem, o som e, se houver, o movimento do controle com acelerômetro. Faça vários contatos.
- Reporte mediana, p95 e dispersão, não apenas o melhor resultado. Inclua aparelho, modo da TV, taxa de atualização, conexão, áudio, controle e versão.
- Uma câmera a 240 fps divide o tempo em frames de **≈4,17 ms**. A tela de 60 Hz atualiza a cada **≈16,7 ms** e pode mudar a imagem em partes. Esses valores **não são a margem de erro total**, que também inclui câmera, tela e método.
- Alinhe todos os dispositivos a um sinal comum. Gravações iniciadas separadamente não são sincronizadas por padrão. Cuidado também com o atraso entre microfone e câmera em celulares.

**O que é objetivo e o que precisa de jogadores**

| Sem opinião do jogador | Desempenho observado em jogadores | Experiência relatada |
|---|---|---|
| Latência e jitter | Tempo de reação | Peso e satisfação |
| Eventos perdidos e repetidos | Acerto e reconhecimento | Clareza percebida |
| Pico, duração e tempo entre sinais | Tempo para identificar uma ameaça | Justiça, controle e competência |
| FPS, frame time, CPU/GPU e memória | Erros e escolhas após o evento | Preferência e cansaço |
| Offset, velocidade e drift da câmera | Desempenho com vários alvos | Conforto, dor e náusea |
| Área de flash, mudança de luminância e cobertura | Uso de opções, com contexto | Combinação com o estilo |

Métricas dos grupos 1 e 2 não bastam para provar que o jogo está melhor. Uma opção preferida ainda pode prejudicar o desempenho ou o conforto.

**Comparação controlada**
1. **Escreva uma pergunta.** Exemplo: "As pessoas distinguem acerto de bloqueio mais rápido sem piorar a mira?" Defina antes a medida principal, a menor diferença útil e quem será excluído.
2. **Congele o resto:** mapa, seed, armas, dificuldade, posição, frame rate e hardware. Use o mesmo replay em testes de imagem, som e timing. Um replay **não mede** a resposta ao controle.
3. **Separe camadas visuais e mecânicas.** Cor, som e partículas podem ser só apresentação. Hit stop, knockback, recoil real e cancel mudam o jogo. Compare ambos, mas também teste DPS, vantagem, input e tempo.
4. **Crie uma base legível.** Não use uma versão sem confirmação se isso quebra o jogo. Compare com uma versão simples em que o evento ainda seja compreensível.
5. **Teste uma camada por vez:** base; base + pose; base + som; base + partículas; base + câmera; base + háptica; base + hit stop. Isso mostra o efeito de cada camada *sozinha*.
6. **Remova uma por vez da versão completa.** Isso mostra o que cada camada acrescenta no conjunto. Ela pode ser inútil sozinha e importante nele, ou o contrário.
7. **Teste interações suspeitas em um 2×2.** Exemplo: shake baixo/alto × partículas baixas/altas. Com `k` camadas ligadas/desligadas há `2^k` combinações; escolha as plausíveis em vez de testar todas.
8. **Iguale volume e brilho quando não forem a pergunta.** O som mais alto ou a imagem mais clara pode ganhar por isso. Se a intensidade *for* a pergunta, meça-a e informe seu valor.
9. **Controle aprendizado e cansaço.** Se a mesma pessoa testa tudo, varie e equilibre a ordem, faça pausas e confira se a primeira opção afetou a próxima. Se os efeitos continuarem entre versões, use grupos diferentes.
10. **Esconda nomes como "nova" e "premium".** Com háptica e hit stop, as pessoas ainda podem perceber a diferença. Registre isso.
11. **Teste vários momentos:** hit isolado, sequência, grupo, aviso de perigo, mira e sessão longa. Inclua novatos, experientes, pessoas com opções acessíveis e os dispositivos reais.
12. **Faça perguntas separadas:** "O que aconteceu?", "Quem causou?", "Foi imediato?", "Pareceu pesado?", "Atrapalhou a próxima ação?", "Cansou?" e "Qual prefere?". Pergunte o que aconteceu **antes** de mostrar a resposta.
13. **Mostre resultado e incerteza.** Informe amostra, média ou mediana, variação, intervalo e falhas. Poucas pessoas podem achar problemas graves, mas não provam preferência geral. "Sem diferença significativa" não quer dizer "iguais".
14. **Repita em outra cena ou jogo antes de generalizar.** Depois, teste a versão final no pior caso. O replay em debug não substitui a build real.

**Testes rápidos**
- **Mudo:** dá para entender hit, bloqueio e perigo sem som?
- **Sem háptica:** falta alguma informação?
- **Sem cor:** forma, posição e som mantêm o significado?
- **Um frame:** o contato ainda fica claro?
- **Câmera lenta e 30 fps:** algum evento muda de ordem, dura o dobro ou some?
- **Vinte alvos:** o mais importante continua visível?
- **Dez minutos:** algum canal virou ruído?
- **Tudo em 0%:** ainda dá para jogar e entender?
- **Pausa, troca de cena e desconexão:** câmera, resistência do gatilho, vibração e relógios voltam ao normal?

**Ordem de correção:** evento correto → latência → pose e hitbox → clareza da camada essencial → reação e som → câmera e háptica → aftermath → intensidade. Aumentar a intensidade antes disso pode esconder a causa.

### Gaps
- Não encontrei um teste padrão validado para "impacto" em todos os gêneros. O protocolo e a tabela de diagnóstico são inferências.
- Não há um tamanho de amostra universal. Ele depende da variação, do desenho e da menor diferença útil.
- Não encontrei dados para distinguir náusea causada por shake de náusea causada por outros movimentos. Testes com risco de mal-estar exigem um protocolo adequado.

---

## Checklist de cobertura

**Legenda:** **Coberto** = há fontes e aplicação prática. **Parcial** = o item foi tratado, mas falta parte importante da evidência. **Lacuna** = não encontrei boa evidência ou não abri a fonte pedida.

### Item 5.5
| Item | Status | Seção e limite |
|---|---|---|
| Hit stop | **Coberto** | §3. Há valores com contexto; alguns vêm da comunidade; não há valor ideal comprovado |
| Screen shake | **Coberto** | §4. Há modelo, equações e restauração; faltam testes com jogadores que isolem shake |
| Squash and stretch | **Coberto** | §5. Há fonte clássica e fórmulas; faltam testes em jogos |
| Partículas | **Coberto** | §6. Faltam limites universais de densidade e duração |
| Som | **Coberto** | §7. Os estudos de sincronia e peso não testam hits de jogos |
| Vibração e háptica | **Parcial** | §8. Falta documentação pública da Sony e comparação da latência de controles |

### Perguntas-chave
| Item | Status | Onde e o que falta |
|---|---|---|
| Definições e discordâncias | **Coberto** | §1; alguns autores lidos por meio de surveys |
| Evidência sobre experiência, desempenho, clareza, competência e preferência | **Parcial** | §1; clareza foi pouco medida e três estudos importantes foram lidos só pelo resumo |
| Quando mais juice não ajuda ou piora | **Coberto** | §1 e §6; oclusão é uma explicação, não uma causa isolada |
| Hierarquia, frequência e legibilidade | **Coberto** | §2; não há orçamento universal validado |
| Anticipation → contact → reaction → aftermath | **Coberto** | §2; o modelo reúne fontes e inferências |
| Alinhar animação, VFX, câmera, som, UI e háptica | **Coberto** | §2, §7, §8 e §10 |
| Freeze, slowdown e pausa por entidade; quem para | **Coberto** | §3; faltam comparações controladas |
| Valores com unidade, frame rate e contexto | **Parcial** | §3 e §4; algumas fontes não informam unidade, frame rate ou método, e isso está indicado |
| Força, multi-hit e multidões | **Coberto** | §3; limites e combinações são inferências, apoiadas em exemplos |
| Hit stop e input buffering | **Coberto** | §3; fontes da comunidade e inferências |
| Hit stop online, só design | **Parcial** | §3; não achei fonte de desenvolvedor sobre pausa local em coop ou action |
| Trauma², trauma³ e ruído | **Coberto** | §4 |
| Translação, rotação, impulso, recoil, queda e distância | **Coberto** | §4; a curva de distância é uma inferência |
| Limite de soma, sem drift, mira e independência de FPS | **Coberto** | §4; as fórmulas criadas aqui foram verificadas |
| Recoil, knockback, overshoot, easing e molas | **Coberto** | §4 e §5; faltam estudos isolados |
| Flash, scale pop, trail e cor | **Coberto** | §5; faltam estudos isolados |
| Volume, colisores e estilo | **Coberto** | §5 |
| Polish e resposta | **Coberto** | §2 e §5 |
| Partículas: leitura, silhueta, direção, tempo, duração e densidade | **Coberto** | §6; muitos critérios são inferências |
| Partículas: prioridade, pool e overdraw | **Coberto** | §6; orientação oficial de GPU só da PowerVR |
| Som: transient, body, tail, variação e pitch | **Coberto** | §7; faltam estudos em jogos |
| Som: prioridade, vozes, ducking e silêncio | **Parcial** | §7; ducking é inferência e parte do tema de vozes veio de trechos de busca |
| Som, peso e resposta | **Parcial** | §7; há estudos de material, peso e botões, mas não de hits; alguns só em resumo |
| Limites audiovisuais e condições | **Parcial** | §7; van Eijk 2008 não foi aberto |
| Motores low/high, LRA e gatilhos | **Parcial** | §8; fontes da TI divergem e falta documentação pública do DualSense |
| Háptica mobile e fallback | **Coberto** | §8 |
| Latência e envelopes hápticos | **Parcial** | §8; controles de consoles não foram comparados |
| Diferenciar padrões | **Parcial** | §8; laboratório, não combate, e o artigo original não foi aberto |
| Áudio + háptica, excesso e diferenças entre aparelhos | **Coberto** | §8; faltam dados longos sobre fadiga |
| Bateria | **Parcial** | §8; não achei medições recentes em jogos |
| WCAG: flash geral, vermelho e o que não garante | **Coberto** | §9; inclui a diferença entre 21.824 e 87.296 px² |
| Menos movimento, háptica e mais de um canal | **Coberto** | §9 |
| Sintomas, causas e testes | **Coberto** | §10; tabela baseada em inferências |
| Medições objetivas e testes com jogadores | **Coberto** | §10 |
| Comparação controlada por camada | **Coberto** | §10; inclui ligar uma camada, remover uma e testar combinações |
| Jogos calmos, horror, puzzle, narrativa e realistas | **Parcial** | §2 e §5–§7; há exemplos de *Limbo*, *Florence*, *Peggle Blast* e *TLOU2*, mas faltam estudos comparativos |

### Fontes sugeridas
| Fonte | Status |
|---|---|
| Jonasson & Purho, "Juice it or lose it" | **Lacuna:** palestra não aberta; só citação indireta |
| Nijman, "The Art of Screenshake" | **Lacuna:** palestra não aberta; usei outra entrevista, citada por Infovore |
| Eiserloh, GDC 2016 | **Coberto:** li os slides em PDF; os GIFs não funcionam no PDF e não vi o vídeo |
| Desenvolvedores de luta e ação sobre hit stop | **Parcial:** Sakurai (tradução de fãs), Daniels, Song e equipe de *God of War*; sem entrevistas da Capcom ou Arc System Works com valores |
| Hicks e colegas | **Parcial:** li DiGRA 2018 e partes de Juicy Audio 2024; CHI PLAY 2019, só o resumo |
| Kao e colegas | **Parcial:** 2024 a partir do texto completo, com foco nas seções relevantes; 2020, só o resumo |
| Pichlmair & Johansen | **Coberto:** usei o texto completo, com foco nas seções relevantes |
| Apple e Android | **Coberto:** páginas oficiais abertas |
| Sony | **Parcial:** relato oficial sobre *Returnal*, sem documentação técnica pública |
| Microsoft | **Parcial:** XInput e XAG abertos; GameInput só em trecho de busca |
| W3C WCAG, XAG e Game Accessibility Guidelines | **Coberto:** páginas abertas; a lista da GAG não detalha cada regra |
| IEEE CoG | **Lacuna:** nenhum estudo dessa conferência foi usado |
