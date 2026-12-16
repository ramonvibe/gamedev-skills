# 5.1 Personagem (locomoção, aceleração, pulo, peso, gravidade) e 5.4 Assistências (coyote time, input buffering, correção de borda, magnetismo)

> Pesquisa iniciada em 2026-11-30. Notas agnósticas de engine. APIs, unidades e limites de Roblox ficaram fora de propósito.

**Etiquetas de evidência**
- **[P]**: fonte primária que eu abri (texto do desenvolvedor, código publicado ou estudo). "[P, abstract]" indica que li só o resumo.
- **[S]**: fonte secundária que eu abri (wiki, cobertura de imprensa, análise de terceiros).
- **[O]**: opinião ou heurística de praticante que eu abri.
- **[NA]**: não aberta. Só vi o trecho ou resumo devolvido pela busca. Confiança baixa.
- **[I]**: inferência, derivação ou simulação minha. Não é fato documentado sobre nenhum jogo.

**Regra para usar os números.** Nenhum valor daqui é padrão universal. Cada um vale na escala, no tick, na câmera e no level design do seu jogo. Antes de comparar ou transferir um valor, normalize [I]:
- distância: em alturas do personagem ou em larguras do vão típico;
- tempo: em segundos, e só depois em ticks da simulação;
- janela espacial: em tempo, `janela_tempo = distância / velocidade`.

O estudo da DiGRA também normaliza pela altura do personagem, para comparar jogos e anular o zoom ([Fasterholdt, Pichlmair e Holmgård, DiGRA/FDG 2016](https://dl.digra.org/index.php/dl/article/download/771/771)) [P].

**Símbolos.** `v` velocidade, `a` aceleração, `d` desaceleração, `g` módulo da gravidade, `h` altura do ápice, `t_up` tempo até o ápice, `dt` passo da simulação. "Para cima" é positivo.

---

## 5.1-A Locomoção: como as curvas produzem snappy, heavy, floaty e slippery?

### Takeaway
A sensação vem da **relação** entre tempos e distâncias (acelerar, parar, inverter, mudar de direção no ar) e entre esses valores e o espaço do level. Velocidade máxima ou aceleração isoladas explicam pouco. O melhor contraexemplo é Super Meat Boy: demora cerca de 0,5 s para atingir a velocidade máxima, mas para em 1 frame.

### Cited Findings

**Três jogos medidos: mesma família, sensações opostas.** Unidade `u` = altura do personagem. Vídeo a 60 fps em Super Meat Boy e Limbo. Os dados de Mario (Super Mario Bros., SMB1) vêm de engenharia reversa de memória feita por J. Aldrich. Os modelos foram ajustados à mão e têm erro informado, então não são constantes oficiais ([DiGRA 2016, Tabelas 1 e 4](https://dl.digra.org/index.php/dl/article/download/771/771)) [P para a medição, não para a intenção dos devs].

| Medida | Super Meat Boy | Mario | Limbo |
|---|---:|---:|---:|
| Velocidade máx. no chão (u/s) | 18 | 6 | 0,226–2,1 |
| Aceleração (u/s²) | 35 | 13,125 | transição de duração fixa |
| Tempo de aceleração (s) | 0,516 | 0,457 | 0,06–0,2 |
| Tempo de desaceleração (s) | **0,016** | **0,457** | 0,06–0,2 |
| Aceleração de inversão (u/s²) | 70 | 30 | – |
| Distância de skid ao inverter (u) | **2,157** | 0,458 | 0,118 |
| Duração da inversão (s) | 0,782 | 0,657 | 0,23 |
| Aceleração / inversão no ar (u/s²) | 35 / 70 | 13,125 / 30 | não há aceleração horizontal no ar |

- Em Meat Boy, **soltar** freia quase na hora, mas **inverter** gera um skid enorme. Os autores leem isso como controle exato para evitar armadilhas, com punição para quem inverte em vez de frear. O skid de Mario dá peso e personalidade, deixa o chão arriscado e incentiva o pulo ([DiGRA 2016](https://dl.digra.org/index.php/dl/article/download/771/771)) [P; interpretação dos autores].
- **Discordância sobre Mario no ar.** Swink escreve que, no ar, o movimento lateral de Super Mario Bros. fica muito menos responsivo ([*Principles of Virtual Sensation*](https://www.gamedeveloper.com/design/principles-of-virtual-sensation)) [O]. A tabela da DiGRA traz a mesma aceleração (13,125) e a mesma inversão (30) no chão e no ar. Estado, método ou percepção podem explicar a diferença; **não a resolvi** e não dá para escolher um lado sem medir.
- Em Limbo, a velocidade depende da inclinação do stick. Em Meat Boy e Mario, basta passar da deadzone ([DiGRA 2016](https://dl.digra.org/index.php/dl/article/download/771/771)) [P].

**Celeste.** Código do jogador publicado pelos devs. Resolução lógica de 320×180 px; constantes em px/s e px/s² ([Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P]. A resolução e o tile de 8 px (2 px = um quarto de tile) vêm de [Thorson](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html) [P].
- Corrida máxima: 90 px/s. Aceleração: 1000 px/s². No ar, as taxas são multiplicadas por 0,65.
- **Regra de overspeed.** Acima da velocidade máxima e com input na mesma direção, a velocidade volta ao limite a 400 px/s², e não a 1000. O jogo não corta o excesso de uma vez. Sem input ou com input contrário, vale a taxa de 1000 [P].
- Em superfície fria (gelo), a taxa no chão é multiplicada por 0,3, e a velocidade máxima continua igual. Ou seja, "escorregadio" aqui significa baixa autoridade, não velocidade alta [P].
- Agachado no chão, a fricção é de 500 px/s² [P].
- Derivado em tempo contínuo [I]: 0→90 em 0,09 s no chão e cerca de 0,138 s no ar. Inverter de −90 para +90 leva 0,18 s no chão e cerca de 0,277 s no ar. A distância para parar no chão é de cerca de 4 px (meio tile).

**Canabalt** (versão Flash, visão de 480×160 px) ([Saltsman, *Tuning Canabalt*](https://www.gamedeveloper.com/design/tuning-canabalt)) [P]:
- A aceleração cai em degraus conforme a velocidade: 50 px/s² (0–100 px/s), 30 (100–250), 20 (250–400) e 10 (400–800). O texto escreve essas acelerações como "pps"; interpretei como px/s² [I]. Um tropeço tira 30% da velocidade. Chegar ao topo demora, mas a recuperação até a velocidade média é rápida.
- O máximo de 800 px/s foi conciliado com o campo de visão: 480/800 = 0,6 s de visão à frente. O autor ressalva que fez isso por tentativa, e não por cálculo prévio.
- O vão máximo entre prédios é de cerca de 2/3 da velocidade horizontal, para que bater em uma caixa quase sempre ainda permita o pulo. É um exemplo de métrica de level derivada do movimento.

**Quake III Arena** (unidades do Quake, gravidade padrão 800 u/s², velocidade padrão 320 u/s) ([bg_pmove.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_pmove.c), [g_main.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/g_main.c)) [P]:
- A fricção no chão é proporcional à velocidade: `queda = max(v, 100) × 6 × dt`. O piso de 100 u/s evita a cauda longa, em que o personagem nunca termina de parar.
- Os coeficientes de aceleração são 10 no chão e 1 no ar, multiplicados pela velocidade desejada. O limite vale só para a **projeção** da velocidade na direção desejada. Por isso dá para passar do limite mudando de direção (strafe jump).
- O próprio código traz a alternativa "correta", que evitaria esse bug, desativada e com o comentário de que ela "feels bad". É evidência direta de que correção física e boa sensação podem divergir.

**Titanfall.**
- Os jogos usam versões muito modificadas do Source e herdaram dele o air-strafing. O slide é quase o andar normal com menos capacidade de parar ou virar e um pequeno boost inicial. Movimentos encadeados chegam a 30 mph, bem mais que o dobro do sprint (escala do próprio jogo) ([entrevista com a Respawn](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right)) [P; entrevista editada].
- O boost do wall-run nasceu de uma pergunta de incentivo: por que correr na parede se dá para correr no chão? ([mesma entrevista](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right)) [P].

**Espaço e previsibilidade (Swink).**
- O espaçamento dos objetos faz parte da tunagem. Muito apertado em relação ao movimento, o jogo parece desajeitado e opressivo. Muito espaçado, a tunagem fica trivial ([Swink, *The Secret Ingredient*](https://www.gamedeveloper.com/design/game-feel-the-secret-ingredient)) [O].
- Um resultado reproduzível não é necessariamente previsível. Estados demais ou pouco visíveis fazem o mesmo input parecer aleatório ([Swink, *Principles of Virtual Sensation*](https://www.gamedeveloper.com/design/principles-of-virtual-sensation)) [O]. São textos antigos, mas o princípio não depende de plataforma.

**Posição e rotação são controles separados.** Um erro comum é deixar a rotação responsiva demais: o personagem gira de forma irreal sem ganhar controle de posição ([The Orange Duck, *Code vs Data Driven Displacement*](https://theorangeduck.com/page/code-vs-data-driven-displacement)) [O; especialista em animação].

### Inferences

**Modelos e equações** [I]. Derivações padrão. Os exemplos de inversão foram conferidos com a tabela da DiGRA.

| Modelo | Tempo até o alvo | Parada | Efeito típico |
|---|---|---|---|
| Linear (aproximar a taxa constante) | `t = v/a` | `t = v/d`, `s = v²/(2d)` | Tempo finito, fácil de prever e testar |
| Exponencial, `dv/dt = k(v_alvo − v)` | `t90 = ln(10)/k`, `t95 ≈ 3/k` | `s ≈ v/k` | Começa forte e termina em cauda. Exige um limiar de parada |
| Aceleração constante + drag linear, `dv/dt = a − kv` | `v_max = a/k` | depende de `k` | Mexer em `a` **ou** em `k` também muda a velocidade máxima |
| Em faixas de velocidade | soma dos `Δv/a` de cada faixa | idem | Separa arranque de ganho final |

- Inversão linear: `t_inv = v/a_inv + v/a`. Skid ideal: `v²/(2·a_inv)`. A fórmula dá 0,771 s para Meat Boy (medido: 0,782) e 0,657 s para Mario (igual ao medido). O skid ideal dá 2,31 u e 0,60 u, contra 2,157 u e 0,458 u medidos. A fórmula simples serve de diagnóstico, não substitui a medição.
- **Distância cresce com o quadrado da velocidade.** Com `a` e `d` fixos, dobrar `v_max` dobra os tempos e **quadruplica** a distância de parada. Aumentar só a velocidade costuma transformar "ágil" em "escorregadio". Para preservar **tempos**, escale `a` e `d` com `v`. Para preservar **distâncias de parada**, escale-os com `v²`. Não dá para preservar os dois ao mesmo tempo mudando só a escala de `v`.

**Razões a acompanhar** [I]
1. `t_parar / t_acelerar`: separa inércia ao soltar de demora para arrancar.
2. `distância_de_parada / largura_da_plataforma`: mede risco e escorregamento reais.
3. `t_inverter / t_parar`: indica se vale soltar antes de inverter (caso Meat Boy).
4. `a_ar / a_chão`, **junto com** o Δx que se corrige em um pulo. Partindo do repouso, sem atingir o limite de velocidade, `Δx = ½·a_ar·T²`. O mesmo multiplicador aéreo dá muito mais controle em um pulo longo.
5. `distância_visível / v_max`: tempo para ler o que vem à frente.
6. `ângulo_virado × t_giro` e raio de curva. A velocidade constante, `r = v/ω`.
7. `t_resposta / duração_da_ação`: latência grande não vira "peso", vira atraso.

**Vocabulário de sensações** [I]. São hipóteses de partida. As palavras dos jogadores são ambíguas.

| Sensação | Assinatura provável | Por que funciona | Quando falha |
|---|---|---|---|
| Snappy | Reação visível cedo, parada e inversão curtas | O resultado fica perto da intenção | Com stick analógico ou câmera presa ao corpo, pode ficar brusco. Pés deslizam e a física pode perder credibilidade |
| Heavy | Resposta **inicial** rápida, com mudança de momento, recuperação ou queda mais custosas | A massa aparece no compromisso e na consequência | Se o custo vier antes da primeira reação, parece input lag |
| Floaty | Ar longo, pouca mudança de velocidade perto do ápice, queda lenta ou pouco contato visual e sonoro | O jogador passa muito tempo sem apoio | Float intencional com bom controle aéreo pode ser excelente (ver Psychonauts 2) |
| Slippery | Parada longa para a plataforma, inversão lenta, histórico da velocidade pesa muito | A posição final fica difícil de prever | É válido em gelo, corrida e momentum, se for legível e coerente com o level |

- **Keep momentum ou clamp?** Ao sair de um dash ou plataforma acima de `v_max`, o clamp instantâneo apaga a recompensa e parece uma parede invisível. Sem decaimento, a velocidade pode se acumular sem limite. O retorno mais lento usado em Celeste é um meio-termo documentado.
- **Diagonais.** Limite o vetor de input a módulo 1 **sem** normalizar inputs menores. Normalizar sempre destrói o controle analógico; somar eixos sem limitar deixa a diagonal √2 vez mais rápida.

Pseudocódigo original, com decisões explícitas:
```
alvo = limitar_modulo(input, 1) * v_max
se |alvo| ≈ 0:                          taxa = desaceleracao
senão se v aponta contra alvo:          taxa = inversao
senão se |v| > |alvo|:                  taxa = retorno_do_excesso
senão:                                  taxa = aceleracao
se no_ar: taxa *= autoridade_aerea      // opcional por taxa, não só global
v = mover_ate(v, alvo, taxa * dt)       // nunca ultrapassa o alvo
```
Em 2D livre ou 3D, "contra o alvo" precisa de critério contínuo (produto escalar) ou de componentes paralelas e perpendiculares. Um limiar rígido pode criar um salto perceptível em certos ângulos.

### Gaps
- Não achei estudo controlado que associe faixas de tempo de aceleração ou parada às palavras "snappy", "heavy", "floaty" e "slippery". O mapa acima é hipótese.
- Não abri o livro *Game Feel*, de Swink, só dois artigos dele. Por isso, não atribuo a ele números de ADSR, 100 ms ou 240 ms.
- Um resumo de terceiros do modelo de processador humano cita ciclos de 95 ms no mínimo e 240 ms em média ([PocketGamer.biz](https://www.pocketgamer.biz/best-of-british-stephen-morris-considers-the-split-second-timings-needed-for-intuitive-controls)) [S]. As parcelas que ele lista (50+30+25) somam 105, e não 95. **Não use esse texto como fonte de limiar.**
- Não achei, em fonte primária aberta, curvas completas de turn rate de um jogo 3D lançado.

---

## 5.1-B Pulo e gravidade: do objetivo de design às equações

### Takeaway
Escolha altura, tempo até o ápice e distância, e **derive** gravidade e velocidade inicial. Depois, monte o pulo em fases. Cada ajuste de fase (hold, hang, corte ou queda rápida) muda altura, tempo ou distância, então recalcule e meça as métricas do level.

### Cited Findings

**Derivação básica** ([Pittman, *Building a Better Jump*, slides da GDC 2016](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Pittman_Kyle_BuildingABetterJump.pdf); [página no GDC Vault](https://www.gdcvault.com/play/1023559/Math-for-Game-Programmers-Building)) [P]. Pittman usa `g` negativo. Aqui `g` é módulo:
```
v0 = 2h / t_up              g = 2h / t_up²
com velocidade horizontal constante vx e distância x_up até o ápice:
t_up = x_up / vx
v0 = 2h·vx / x_up           g = 2h·vx² / x_up²
```
- As premissas são projétil simples, aceleração constante em cada trecho e nenhum arrasto [P].
- Queda rápida, altura variável e pulo duplo podem ser arcos parabólicos em sequência, trocando a gravidade e mantendo posição e velocidade contínuas. No pulo duplo a velocidade vertical muda no impulso, portanto só a posição é contínua nesse instante [P para os arcos; I para essa ressalva].

**Psychonauts 2: pulo 3D em fases.** Valores **aproximados** da versão lançada. Velocidades em cm/s, Raz com cerca de 125 cm e gravidade como **multiplicador** de um padrão cujo valor o artigo não informa ([Double Fine, *Designing Raz's Jump*](https://www.doublefine.com/news/devin-article-raz-jump)) [P]:

| Fase | Início / gravidade | Fim normal | Duração se o botão for solto |
|---|---|---|---|
| Launch | 1560 para cima, ×1,45 | velocidade vertical de 175 para cima | 0,05 s |
| Float A | ×0,26 | 0,32 s | 0,09 s |
| Float B | ×0,26 | 0,08 s | – |
| Fall | ×1,50 | 0,08 s, depois volta à gravidade padrão | – |

- O objetivo era subida rápida (resposta), float para cobrir distância e mirar o pouso, e queda firme. As versões só lenta e só rápida não atenderam. As duas primeiras fases podem terminar cedo, respeitada uma duração mínima [P].
- O jogo saiu com **cerca de 80 jump assets**, alguns deles de inimigos. Havia arco de debug com cor por fase, simulação antes do pulo, ferramenta no editor e ajuste por controlador MIDI. A simulação operava sobre um estado separado do personagem [P].
- As métricas foram definidas cedo, e mudar altura ou alcance depois exigia cuidado por causa dos layouts prontos [P].

**Outros exemplos**
- **Celeste:** impulso de 105 px/s, gravidade de 900 px/s² e sustentação da velocidade por até 0,2 s. A gravidade cai à metade quando `|vy| < 40` px/s e o pulo está pressionado (ou há auto-jump), **dos dois lados do ápice**. Queda máxima normal: 160 px/s. Segurando para baixo, o limite sobe a 300 px/s² até 240 px/s. Fora do hang e dos limites, a gravidade de subida e de queda é a mesma. Portanto, **dobrar a gravidade na queda não é requisito** de um bom platformer. O pulo também soma 40 px/s na direção do input ([Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P]. Segundo Thorson, o hang dá tempo para ajustar o pouso e é agradável ([Celeste & Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)) [P].
- **Canabalt:** vy fixa de 300 px/s enquanto o botão está pressionado e o timer não acabou. O timer chega a 0,35 s e cresce com a velocidade de corrida. Nos primeiros 0,08 s, vy é 200 px/s, para permitir pulinhos curtos ([Saltsman](https://www.gamedeveloper.com/design/tuning-canabalt)) [P].
- **Super Meat Boy, Mario e Limbo** ([DiGRA 2016](https://dl.digra.org/index.php/dl/article/download/771/771)) [P, medição]:

| | Meat Boy | Mario | Limbo |
|---|---:|---:|---:|
| Gravidade (u/s²) | 41 | 75 | 6 |
| Força para cima com botão (u/s²) | – | 60, só se vy > 8 u/s | – |
| Velocidade terminal (u/s) | não identificada | 17,25 | não identificada |
| Velocidade vertical inicial (u/s) | 21 | 13,75–15,75 (por faixa de corrida) | 1,78–2,47 |
| Altura máx. / mín. (u) | 5,554 / 2,211 | 5,287 / 1,475 | 0,529 / 0,392 |
| Duração máx. / mín. (s) | 1,05 / 0,467 | 0,967 / 0,4 | 0,85 / 0,65 |

  Meat Boy zera vy ao soltar, com hold mínimo de 0,1 s. Os autores ligam o corte brusco a perigos no teto, a velocidade terminal de Mario à previsibilidade do pouso ([síntese na survey de Pichlmair e Johansen](https://arxiv.org/pdf/2011.09201)) [P: revisão] e a gravidade quase terrestre de Limbo ao clima do jogo.
- **Conflito de escala:** a survey repete 91,28 m/s² para a gravidade de Super Mario Bros., e a DiGRA usa 75 **u/s²** ([survey](https://arxiv.org/pdf/2011.09201); [DiGRA](https://dl.digra.org/index.php/dl/article/download/771/771)). São fontes, unidades e conversões diferentes; não dá para comparar os números diretamente.
- **Duração ideal em disputa.** Derek Daniels cronometrou jogos à mão, com pulos parados, médias de 8–10 tentativas e imprecisão admitida. Ele sugere 0,70–0,80 s no ar para 2D e 3D ([*Game Feel Part 2*](https://derek-daniels.squarespace.com/blog/2013/2/23/game-feel-part-2)) [O, 2013]. Os pulos **máximos** medidos pela DiGRA duram 0,85–1,05 s. Os métodos não são equivalentes, mas 0,7–0,8 s é heurística, não lei.
- **Smash:** a wiki descreve jump squat de 3 frames em Ultimate para quase todos e de 7 para Kazuya ([SmashWiki](https://www.ssbwiki.com/Jump)) [NA para os números]. Na página que abri, soltar durante o agachamento gera um short hop ([SmashWiki](https://www.ssbwiki.com/Coyote_jump)) [S]. Aqui, a antecipação também serve para ler o input.

**Impulso em rampa e momentum (Action Henk).** O jogo aplica metade da força na hora e a outra metade ao longo de 0,2 s, enquanto o botão é mantido. A direção fica entre "para cima" e a direção definida pelo chão. Somar o mesmo impulso quando já existe vy alta aumenta demais a altura. A equipe reduziu a força com um falloff quadrático, mas **não** removeu todo o efeito, porque ele era uma técnica interessante ([RageSquid](https://www.gamedeveloper.com/design/game-design-deep-dive-i-action-henk-s-i-jump-physics)) [P].

**Wall jump.**
- Celeste usa 130 px/s na horizontal e 105 px/s na vertical. Se houver input, o jogo força o movimento para fora da parede por 0,16 s. O wall slide começa limitado a 20 px/s e se aproxima de 160 px/s ao longo de 1,2 s ([Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P].
- Em Super Meat Boy, ao ver jogadores errando wall jumps, os devs atrasaram em cerca de 1/20 s a saída da parede quando o jogador empurra para fora ([relato de Refenes citado pela DiGRA](https://dl.digra.org/index.php/dl/article/download/771/771)) [S para a entrevista, que não abri].
- Em Titanfall, jogadores desconfiavam do wall-run e pulavam cedo demais. A equipe inclinou a câmera **antes** do contato e ensinou a mecânica pelo level. Titanfall 2 também tratou quem começava perto do topo e saía por cima da parede ([entrevista](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right)) [P].

**Pulo duplo.** Em Shovel Knight: Plague of Shadows, Plague Knight tem pulo menor e pulo duplo para alcançar obstáculos e ajustar o pouso. Seu burst é forte e quase não aceita correção, o que o faz parecer descontrolado e exige planejamento. Arremessar bombas no ar reduz a velocidade e vira ferramenta de controle ([Yacht Club Games](https://www.gamedeveloper.com/design/shovel-knight-plague-of-shadows-mobility-design)) [P]. Baixa autoridade pode ser intencional **se** existirem ferramentas de recuperação.

**Dash (Celeste).**
- 240 px/s por 0,15 s. Nos dashes horizontais e para cima, a velocidade final vai a 160 px/s, e o componente vertical para cima ainda é multiplicado por 0,75. Cooldown de 0,2 s, recarga bloqueada por 0,1 s e freeze de 0,05 s ao iniciar ([Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P].
- A velocidade horizontal anterior é preservada se tiver o mesmo sentido e for maior. A direção é lida depois de uma espera da rotina, e não no instante em que o dash começa [P].
- Distância nominal: 240 × 0,15 = **36 px**, sem contar freeze, colisões, discretização e a velocidade restante [I].

**Rampas.**
- Quake III: uma superfície só é caminhável se `normal.z ≥ 0,7`, cerca de 45,6° em relação à horizontal [I para a conversão]. Se o personagem estiver subindo e a velocidade ao longo da normal passar de 10 u/s, ele deixa de ser considerado no chão. O recorte de velocidade usa um fator de 1,001 ([bg_local.h](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_local.h); [bg_pmove.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_pmove.c)) [P].
- Em tiles 2D, se a descida depende só da gravidade, o deslocamento vertical por passo precisa acompanhar a rampa. Se não acompanhar, o personagem sai da superfície e quica. Perto das junções, certos tiles sólidos vizinhos devem ser ignorados, para não prender o jogador ([Monteiro](http://higherorderfun.com/blog/2012/05/20/the-guide-to-implementing-2d-platformers/)) [O, 2012; boa referência técnica].

**Degraus.** Quake III sobe degraus de até 18 u. O algoritmo tenta deslizar e, se bater, testa espaço acima, repete o deslize mais alto e empurra para baixo. Em geral, **não sobe degraus com velocidade vertical positiva**, exceto se houver chão caminhável logo abaixo ([bg_slidemove.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_slidemove.c); [bg_local.h](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_local.h)) [P].

**Plataformas one-way.** Verificar só se o personagem está caindo não basta. Ele precisa ter estado **inteiramente acima** da plataforma antes do movimento. Caso contrário, pode grudar nela sem que os pés tenham alcançado o topo ([Monteiro](http://higherorderfun.com/blog/2012/05/20/the-guide-to-implementing-2d-platformers/)) [O].

**Plataformas móveis.**
- Em Celeste e TowerFall, liste quem está em cima **antes** de mover a plataforma e desative a colisão dela durante a resolução. Se houver sobreposição, empurre só a diferença; senão, carregue pelo deslocamento completo. **Empurrar tem prioridade sobre carregar.** Esmagar o personagem precisa de tratamento próprio ([Thorson, *Physics*](https://maddymakesgames.com/articles/celeste_and_towerfall_physics/index.html)) [P].
- Monteiro também move as plataformas antes dos personagens e aplica o deslocamento delas a quem está em cima ([guia](http://higherorderfun.com/blog/2012/05/20/the-guide-to-implementing-2d-platformers/)) [O].
- Em Celeste, o pulo herda a velocidade da plataforma. O jogador guarda esse impulso por alguns frames depois que ela para ([Thorson](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)) [P]. Os limites são de 250 px/s na horizontal e 130 px/s para cima. A velocidade para baixo **não é herdada** ([Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P].

### Inferences

**Extensões das equações** [I]. Derivações minhas. Conferi numericamente a gravidade assimétrica, o hang e o corte com passo de 10⁻⁵ s. As demais são deduções diretas.

1. **Queda com gravidade diferente**, `g_down = k·g_up`:
   - `t_down = t_up/√k`; `T = t_up(1 + 1/√k)`; com vx constante, `X = vx·T`; velocidade de pouso `√(2·g_down·h)`.
   - Se o design pede `t_down`: `g_down = 2h/t_down²`.
   - Com `k = 2`, a queda dura 71% da subida e o pulo fica 14,6% mais curto, tanto em tempo quanto em distância. **Aumentar a gravidade na queda não muda a altura, mas encurta os vãos possíveis e acelera o impacto.**
2. **Pouso a uma altura Δy da origem** (`Δy ≤ h`): `T = t_up + √(2(h − Δy)/g_down)`. Vale para plataformas mais altas (Δy > 0) ou mais baixas (Δy < 0), antes da velocidade terminal.
3. **Velocidade terminal `v_T`**, partindo do ápice: ela é atingida após `v_T/g_down` e queda de `D = v_T²/(2g_down)`. Para queda total `H > D`: `t = v_T/g_down + (H − D)/v_T`. Isso limita a velocidade de impacto e facilita a previsão, mas aumenta o tempo em quedas longas. Se `v_T` só aparece em vãos raros, o jogador pode estranhar a mudança.
4. **Hang simétrico**, com gravidade `m·g` quando `|vy| < v_a` (0 < m < 1, `v_a ≤ v0`):
   - ganho de altura: `v_a²/(2g) × (1/m − 1)`;
   - tempo extra total, somando subida e descida até a altura de origem: `2·v_a/g × (1/m − 1)`.
   - Portanto, **hang também aumenta a altura**. Para manter `h`, use `h = (v0² − v_a²)/(2g) + v_a²/(2mg)` e resolva de novo para `v0` ou `g`. Pelos números de Celeste, o hang acrescenta cerca de 0,89 px em tempo contínuo. Um limiar de velocidade reage diferente de um timer: se vy saltar por cima da faixa, pode não haver hang. Faça histerese ou divida o passo se isso importar.
5. **Altura variável**: quatro famílias, com resultados diferentes.
   - *Corte ao soltar*, `vy ← c·vy`, no instante `t_c`: `h = y_c + (c·v_c)²/(2g)`, com `y_c = v0·t_c − ½g·t_c²` e `v_c = v0 − g·t_c`. Aplique **uma vez**, só subindo. Repetir a cada tick torna o efeito dependente do frame rate.
   - *Gravidade maior ao soltar*, `m_r·g`: `h = y_c + v_c²/(2·m_r·g)`. O arco fica mais suave, mas a resposta ao soltar é menor.
   - *Sustentação da velocidade* por `T_h`: `h = v0·T_h + v0²/(2g)`. A fórmula básica `v0²/(2g)` **não** vale para esse pulo.
   - *Força reduzida/gravidade menor enquanto segura*: integre cada fase. É a família da medição de Mario.
   - Altura mínima desejada: no corte, limite a velocidade a `√(2g(h_min − y_c))` se `y_c < h_min`. Se `y_c ≥ h_min`, a meta só é possível com corte mais cedo. Um hold mínimo evita toques quase sem efeito, mas reduz a precisão do menor pulo.
   - Simulação minha simplificada de Celeste a 60 Hz, sem boost, plataforma ou colisão: cerca de 28,5 px e ápice por volta de 0,35 s com o botão mantido. O pulo mínimo depende de quantos ticks contam como hold: 5,25 px com nenhum tick, 7,0 px com um. Sem hold nem hang, o tempo contínuo dá 6,125 px. **Não é medição do jogo**; é apenas um exemplo de que hold, hang e ordem de atualização mudam o resultado.
6. **Pulo duplo: substituir ou somar?**
   - *Substituir* `vy ← v2`: ganho até o novo ápice de `v2²/(2g)`, não importa a queda. É consistente e salva o jogador, mas apaga o momentum de subida. Se `v2 < vy`, apertar cedo pode até **reduzir** a altura; `max(vy, v2)` evita isso.
   - *Somar* `vy ← vy + Δv`, com `vy + Δv > 0`: ganho de `(vy + Δv)²/(2g)`. O timing pesa muito. Apertar cedo, subindo, dá mais altura; tarde, na queda, pode dar pouca ou nenhuma. Action Henk documenta esse crescimento excessivo em rampas.
   - Decida também se a gravidade, o corte e o hold recomeçam, se há um botão solto obrigatório entre os dois pulos, e se sair andando de uma borda consome a carga do chão ou a aérea.
   - Para o alcance máximo, não presuma que o melhor momento seja no ápice. Simule todos os momentos de ativação, com o controle aéreo, os limites e as fases reais.
7. **Wall jump: três eixos.** São a janela de contato, o vetor de saída e o controle após a saída. Um lockout impede que "segurar contra a parede" anule o pulo, mas rouba controle. Prefira recuperar a autoridade aos poucos ou encerrar o lockout com input intencional, se o gênero pedir. Para impedir subida infinita, compare o ganho vertical com o tempo de retorno à **mesma** parede. Ou limite usos, gaste recurso ou troque a regra.
8. **Dash.** Com velocidade constante, `s = v·T`. Com curva, `s = ∫v dt`. Defina separadamente: direção e quando ela é travada, gravidade, velocidade de entrada e de saída, colisão, invencibilidade, cooldown, cargas, cancels e recarga. Um dash curto com saída rápida **não** percorre só `v·T`; meça até o ponto em que o controle normal volta. Teste colisão contínua: em 1 tick, o dash pode andar mais que a espessura de um obstáculo.
9. **Rampas: defina a regra de velocidade.** Manter a velocidade **na superfície** deixa a projeção horizontal menor. Manter a velocidade **horizontal** aumenta a velocidade na superfície em `1/cosθ`. As duas são válidas, com sensações e tempos de percurso diferentes. No pulo, vertical do mundo dá métrica estável, e normal do terreno dá momentum. Desative o ground snap durante o pulo e em lançamentos intencionais. Senão, a própria correção cancela o salto.
10. **Degraus: separe colisão de apresentação.** A cápsula pode subir o degrau de uma vez, com malha e câmera suavizadas. Não atrase a cápsula, que define as colisões. Teste teto baixo, quina diagonal, rampa com degrau e degrau móvel. Step-up aceito no ar pode virar ledge assist sem querer.
11. **Plataformas móveis: defina o referencial.** Durante o contato, use o movimento da plataforma no **ponto de contato**, incluindo rotação. Na saída, escolha herdar tudo, parte, o maior valor recente ou nada, com limite e prazo. Não some o deslocamento da plataforma **e** a velocidade dela no mesmo intervalo; o efeito dobra.

**Ordem recomendada para projetar o pulo** [I]
1. Defina altura útil, vão normal e máximo, e a altura dos obstáculos.
2. Fixe `t_up` e `t_down`, e derive `g_up`, `g_down` e `v0`.
3. Simule no tick real, sem aceleração horizontal. Depois inclua arranque, controle aéreo e pulo parado.
4. Adicione hold ou corte, hang e velocidade terminal, **um por vez**. Recalcule e registre o envelope, do menor ao maior pulo.
5. Crie vãos de teste pelos casos de uso, não só pelo máximo teórico. Deixe margem para latência, câmera e skill, e não use o alcance extra do coyote time como requisito.
6. Congele as métricas com uma versão e rode a simulação de novo nos levels após cada mudança.

### Gaps
- O PDF de Pittman que abri não tem as notas faladas. O trecho da busca dizia que a gravidade de SMB triplica no ápice, citando Swink [NA]. Não confirmei, e a medição da DiGRA descreve outro modelo: `g` de 75 u/s² com força de 60 u/s² enquanto o botão é mantido.
- A gravidade padrão de Psychonauts 2 não foi informada, então não dá para calcular altura e distância só com a tabela.
- O [Sonic Physics Guide](https://info.sonicretro.org/SPG:Air_State) só devolveu a tela antibot. Não tentei contornar, e **não usei nenhum número dele**.
- Um artigo sobre estratégia ótima de multi-jump foi baixado, mas não analisado ([PDF](https://profiles.shsu.edu/mem037/MultiJumpingMonthly.pdf)). Não usei seus resultados.
- Não achei fonte primária com todos os parâmetros de um pulo duplo, nem valores de degraus para um jogo 3D moderno de plataforma ou ação.

---

## 5.1-C Peso, animação e responsividade

### Takeaway
Mostre a reação cedo e coloque boa parte do peso **depois** dela: trajetória, follow-through, recuperação, contato, câmera e som. Antecipação antes do efeito é um custo de design. Use-a quando comprometer-se é parte da decisão, e não para esconder input lag.

### Cited Findings

**Antecipação e follow-through** (Jonathan Cooper, capítulo de *Game Anim*) ([trecho publicado](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)) [O; animador experiente, texto do autor]:
- Com antecipação de menos, o golpe perde peso; com antecipação demais, o jogador perde a sensação de controle. A dose depende do projeto.
- Ações imediatas podem ganhar peso no follow-through: entrada rápida e saída lenta. O follow-through costuma ter menos restrições de gameplay.
- Marque o **frame em que o controle volta antes do fim do clipe**. Sem novo input, a animação termina inteira; com input, ela é interrompida. Sem esse recurso, os animadores precisam encurtar os clipes.
- Em NPCs, antecipação maior serve de telegraph. **Não copie para o jogador o timing feito para o inimigo.**

**Latência e animação.**
- Pôr o impulso do pulo alguns frames depois do início do clipe pode parecer melhor e ser pior de controlar. Para resposta imediata, aplique o impulso no primeiro frame. Eventos de animação processados depois da lógica podem somar mais frames de atraso ([West, *Programming Responsiveness*](https://www.gamedeveloper.com/programming/programming-responsiveness)) [O; ex-Neversoft, texto antigo com princípio ainda útil].
- Uma mesma build pode responder de formas diferentes. Em Heavenly Sword, West mediu 7/60 s para atacar e 18/60 s para virar. Em Halo 3, mediu 8/60 s para atirar e mover e 10/60 s para pular ([West, *Measuring Responsiveness*](https://www.gamedeveloper.com/design/measuring-responsiveness-in-video-games)) [P; medição do autor em hardware da época]. **Meça cada ação separadamente.**

**Cancels em combate** (Eric Williams, ex-designer de combate de God of War) ([*Combat Canceled*](https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design)) [P para God of War; O para os outros jogos; texto antigo]:
- *Partial cancel* só funciona em certas janelas (antes ou depois dos frames de hit). *Complete cancel* funciona a qualquer momento.
- *Buffer* guarda o comando até a janela abrir. *Instant* executa quando o comando chega dentro da janela. **Um bom buffer também pode ser substituído por outro comando antes de executar.**
- No exemplo **ilustrativo** de 60 frames, com hit do 15 ao 20, o próximo ataque é guardado até o frame 21 e depois fica instantâneo. Guard cancela a qualquer momento. Não são valores de uma arma real, nem o texto informa o fps desse exemplo.
- God of War II tinha cerca de 4000 branches de cancel. Quase todos os ataques básicos podiam ser cancelados antes do hit, para facilitar. Os especiais L1 fortes ficavam presos até depois do hit, por equilíbrio e para ensinar risco. Isso não é universal: o autor descreve Ninja Gaiden como um jogo sem cancels antes do hit, para exigir compromisso.

**Root motion, código e soluções mistas** ([The Orange Duck](https://theorangeduck.com/page/code-vs-data-driven-displacement)) [O; artigo técnico de especialista, com protótipo]:

| Abordagem | Vantagem | Custo |
|---|---|---|
| Personagem preso ao objeto de simulação, movido por código | Controle direto | Pés deslizam ou o corpo gira de forma estranha, se o clipe não combinar |
| Simulação segue a animação | Pouco deslizamento, sensação de presença e peso | Fica lenta se os dados forem lentos |
| Mistura das duas a cada frame | Ajustável | Troca uma limitação pela outra |
| As duas se movem, com correção gradual e desvio máximo | Preserva a resposta da simulação e parte da animação | Pode haver desvio da colisão e sensação de "arrasto" |

- Posição e rotação devem ter correções separadas. Corrigir proporcionalmente ao movimento esconde melhor o ajuste em paradas e viradas. O autor também sugere comparar distribuições de velocidade, aceleração e giro da animação com as da simulação, e marcar o comportamento por trecho de animação. Olhar procedural na direção desejada ajuda a **percepção** de resposta sem mover o corpo na hora.
- A descrição da palestra de Just Cause 3 trata do mesmo conflito e cita correção e manipulação de movimento para manter a resposta e a qualidade ([GDC Vault](https://www.gdcvault.com/play/1021981/Finding-Balance-Realizing-Responsive-High)) [P, abstract].
- **Motion warping** limita ajustes de translação e rotação a trechos próprios da animação, para o ataque chegar ao alvo sem grande deslizamento dos pés ([Signals and Light](https://signalsandlight.substack.com/p/how-does-enemy-ranged-and-melee-combat)) [O]. Em The Last of Us Part II, os ataques trazem condições de alcance, orientação e caminho livre. A timeline marca frames de hit, rastreamento do alvo e invencibilidade ([cobertura da palestra da GDC 2021](https://www.gamedeveloper.com/design/how-naughty-dog-defined-melee-attacks-and-behaviors-in-i-the-last-of-us-part-ii-i-)) [S, com falas do dev].

**O que os estudos indicam**
- O resumo do trabalho de Normoyle e Jörg diz que o controlador menos responsivo piorou o desempenho e a percepção de controle. Para quem jogava, o mais natural não recebeu nota maior de qualidade de movimento; para quem apenas assistia, recebeu. Os participantes ficaram mais satisfeitos com o próprio desempenho no controlador **menos natural** ([registro](https://zendy.io/title/10.1002/cav.1731); [trabalho de 2014](https://repository.upenn.edu/hms/141)) [NA]. **Consequência provável:** avalie com alguém **jogando**, não só vendo vídeo [I].
- Para a experiência, simular ou fingir a física muitas vezes dá no mesmo. Easing, animação, som e háptica também podem comunicar peso ([Pichlmair e Johansen](https://arxiv.org/pdf/2011.09201)) [P: revisão da literatura].

**Câmera, contato e som**
- Em Titanfall, uma "mola" na câmera ao pousar, proporcional à altura da queda, fez o pouso parecer muito mais real **sem mudar o movimento**. A equipe também tomou cuidado com enjoo: balançar a câmera com a mira fixa no centro da tela incomodou alguns jogadores ([entrevista](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right)) [P].
- Ao pousar, Celeste muda a escala visual conforme a velocidade de queda e toca som da superfície com vibração leve. Partículas aparecem a partir de metade da queda máxima. A animação de tropeço exige queda maior que 50 px, vy ≥ 160 px/s e |vx| ≥ 90 px/s ([Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P].
- Em Psychonauts 2, a maior parte do som e das partículas vem de notifies da animação. A poeira varia com a superfície, e os clipes acompanham as fases Launch, Float e Fall, com variações ([Double Fine](https://www.doublefine.com/news/devin-article-raz-jump)) [P].

### Inferences

**Orçamento de peso em quatro partes** [I]

| Parte | Comunica peso com | Custo para o controle |
|---|---|---|
| Antes do efeito | agachar, recuar, carregar | **Alto**, se bloqueia o efeito ou o cancel |
| Durante o efeito | trajetória, velocidade, autoridade, arcos | Médio: muda alcance e previsibilidade |
| Contato | compressão, som, vibração, efeitos, deslocamento leve da câmera | Baixo, se não travar input nem esconder perigos |
| Depois do efeito | follow-through, recuperação, inércia | **Ajustável**, com cancel ou buffer |

**Como resolver conflitos** [I]
1. Classifique a ação: correção/evasão, locomoção, ataque normal ou compromisso forte. Evasão costuma ter prioridade. Um compromisso pode ter espera, se ela for visível e previsível.
2. Meça quatro tempos **separados**: input → primeira pista visível; input → primeiro deslocamento; input → efeito de gameplay; fim do efeito → controle devolvido. "Responsivo" pode falhar em só um deles.
3. Se a pista aparece rápido, mas o efeito atrasa, reduza a antecipação ou torne o compromisso mais claro. Se o efeito é rápido e não se vê, ajuste pose, contato e som. Se o conflito está na recuperação, abra cancels ou deixe guardar o próximo comando.
4. Escolha o "dono" do movimento **por fase**: código na locomoção, root motion delimitado ao contato em uma execução, warping só entre início e frame de hit, e assim por diante. Troque de dono uma vez por tick, com a velocidade de saída definida.
5. Marque explicitamente nos dados: frame do efeito, primeiro frame cancelável, ações permitidas, trava de direção, janela de warping, velocidade herdada e fim real.
6. Se interromper um salto ou ataque, defina o que fazer com eventos já disparados. Não repita impulso, som, custo ou hit.

**Som e peso.** Um som com início claro ajuda a reconhecer a ação e o contato, mas não deve chegar antes do evento e prometer um resultado que ainda pode ser cancelado. Varie por intensidade de impacto, superfície e massa aparente, sem deixar variações raras atrapalharem sinais de gameplay [I]. Ofereça controles para shake, balanço e vibração [I].

### Gaps
- Não encontrei duração ótima de antecipação, recuperação ou landing lag válida para todos os gêneros.
- Não achei teste controlado que isolasse som, câmera e animação e medisse a percepção de **peso do personagem**.
- Não abri as palestras completas de Just Cause 3, Last of Us, God of War (2018) ou Ghost of Tsushima, nem os artigos completos de Normoyle e Jörg. CORE recusou o download (403), e UPenn não entregou o texto.

---

## 5.4-A Coyote time (jump grace)

### Takeaway
Coyote time aceita um pulo pouco depois que o apoio físico acaba. É um direito **de uso único** criado na saída válida do chão. Ajuste junto a janela de tempo, o alcance extra e a altura perdida antes do pulo.

### Cited Findings

| Jogo | Valor e contexto | Evidência |
|---|---|---|
| **Celeste** | `0,1 s` no código publicado. O timer é renovado no chão e zerado no pulo | [Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs) [P] |
| **Celeste** | "5 frames" no wiki da comunidade | [wiki](https://celestegame.fandom.com/wiki/File:Wave_hyper.gif) [NA]. Conflita com a conta simples de 0,1 × 60 = 6; ver inferência abaixo |
| **Psychonauts 2, chão** | `0,20 s`; nos primeiros `0,15 s`, gravidade a 25% do padrão | [Double Fine](https://www.doublefine.com/news/devin-article-raz-jump) [P] |
| **Limbo** | até `0,08 s`; o trecho não detalha o método deste valor | [DiGRA 2016](https://dl.digra.org/index.php/dl/article/download/771/771) [P, medição externa] |
| **Canabalt** | O prédio se estende **8 px** para fora da arte à direita, e a hitbox do personagem (12×14 px em sprite de 24×24) fica deslocada para trás | [Saltsman](https://www.gamedeveloper.com/design/tuning-canabalt) [P]. É uma **janela espacial**, não um timer |
| **Smash Bros. (técnica introduzida em Brawl)** | "Softhop" até 4 frames após sair da borda, sem o jump squat | [SmashWiki](https://www.ssbwiki.com/Jump) [S]. É uma técnica relacionada, não um parâmetro confirmado pelos devs |
| **Dead Cells** | Existe ("just in time jump"); janela não informada | [80.lv, sobre vídeo da GameSpot](https://80.lv/articles/dead-cells-hidden-tricks-that-make-the-game-feel-fair) [S] |

- O sistema de Psychonauts 2 vai além do pulo. Ao sair de um modo (andar, trilho, levitação), é possível registrar duração, velocidade mínima e ações para Jump, Attack ou Dodge. Um Jump durante a janela usa o pulo do **modo anterior**, e não o aéreo. O sistema tenta usar esse direito **antes** que o novo modo processe o input ([Double Fine](https://www.doublefine.com/news/devin-article-raz-jump)) [P].
- A gravidade reduzida faz o pulo tardio começar quase da altura da borda ([mesma fonte](https://www.doublefine.com/news/devin-article-raz-jump)) [P].
- Celeste só detecta chão quando a velocidade vertical é zero ou para baixo. Assim, os primeiros frames de subida não renovam o direito ao pulo. O pulo zera a janela e consome o input guardado ([Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P].
- Para Saltsman, o perdão elimina casos em que o jogador sente que deveria ter conseguido, principalmente quando errar significa morte imediata ([Canabalt](https://www.gamedeveloper.com/design/tuning-canabalt)) [P].

### Inferences
- **O alcance extra depende da velocidade:** `x_extra ≈ vx × T_coyote`. Sob gravidade normal, `queda = ½g·T²` e `vy = −gT` no momento do pulo. Em uma escala arbitrária com g = 37,5 u/s², são 0,1875 u após 0,10 s e 0,75 u após 0,20 s. Dobrar o tempo **quadruplica** a queda.
- **Uma janela espacial muda conforme a velocidade.** Os 8 px de Canabalt equivalem a 80 ms a 100 px/s, 20 ms a 400 px/s e 10 ms a 800 px/s, só pela extensão do prédio. A hitbox deslocada muda o total. Se a intenção é compensar timing, prefira tempo. Se é alinhar a colisão à arte, prefira espaço.
- **Por que 0,1 s a 60 Hz pode virar 5 ou 6 updates?** No código, o timer é renovado no update com chão e, na saída, reduzido **antes** do teste `> 0`. Reproduzi só essa ordem em float32. Com `dt = 0,0166667`, sobram 5 updates válidos; com `1/60` arredondado em float32, sobram 6. Não confirmei o `dt` da build nem medi o jogo, então isso **não prova** o valor do wiki. Mostra, sim, por que bordas de janelas devem ser testadas em ticks inteiros e com a ordem definida.
- **Velocidade no pulo tardio.** Substituir `vy` garante o impulso, mas a altura final ainda perde o que já caiu. Reduzir a gravidade diminui essa perda, e reposicionar o personagem a elimina, mas pode causar um salto visual ou atravessar algo. Não some o impulso a uma vy negativa se a altura precisa ser estável.

**Quando prejudica** [I]
- Queda que é ação intencional: drop-down, queda de plataforma one-way, stealth ou sair da escada. Registre **por que** o apoio terminou.
- Janela longa, velocidade alta e borda nítida: o personagem parece pular no vazio.
- Desafio construído no limite extra: o perdão vira requisito e deixa de ser margem.
- O pulo aéreo também está disponível: prioridade errada gasta a carga que o jogador queria guardar.
- Knockback, lançamento, teleporte, morte e piso destruído: conceda ou bloqueie caso a caso. Uma regra única pode permitir escapes absurdos ou punir quem perdeu o chão sem agir.
- Chão perdido por 1 tick em junções: coyote time esconde a falha. Corrija o contato; não aumente a janela.

**Estado mínimo** [I]: `origem`, `normal/velocidade_do_apoio`, `tick_de_saida`, `tick_limite`, `disponivel`. Crie o direito em uma transição de apoio para ar que seja elegível. Invalide ao pular, após lançamento, em certas mudanças de modo, na morte e no teleporte. Decida se o contato com o chão restaura o direito na hora ou só depois de uma separação real, para evitar nova concessão durante a decolagem.

**Teste** [I]: para uma janela que aceita `N` ticks, envie Jump de −1 a N+1 ticks em relação à saída. Faça isso em várias velocidades, fps e fases do tick, em rampas, plataformas móveis e one-way, após knockback e com pulo duplo. Registre aceitação, origem usada, altura do pulo, deslocamento extra e cargas restantes. Em playtest, pergunte sobre justiça e controle **antes** de revelar a assistência.

### Gaps
- Não encontrei valor primário para Dead Cells. Também não abri o wiki de Celeste nem a transcrição da palestra de Dead Cells.
- Não encontrei estudo revisado por pares que isolasse coyote time e definisse uma duração ideal. Faixas genéricas de blogs não entraram como evidência.

---

## 5.4-B Input buffering: pulo e ações

### Takeaway
O buffer guarda uma **intenção** enquanto a ação ainda não é possível. Cada pedido precisa de identidade, validade, contexto, prioridade e consumo único. Não guarde apenas um booleano "Jump foi apertado".

### Cited Findings

| Jogo | Valor e contexto | Evidência |
|---|---|---|
| **Braid** | 0,23 s antes do pouso | [DiGRA 2016](https://dl.digra.org/index.php/dl/article/download/771/771) [P, análise externa; o trecho não descreve o método nem o fps usado neste valor] |
| **Mario (SMB1)** | 1–2 frames antes do pouso | [DiGRA 2016](https://dl.digra.org/index.php/dl/article/download/771/771) [P, análise; dados originais de terceiros. O trecho não informa o fps do jogo] |
| **Super Smash Bros. Brawl** | 10 frames, descritos pela fonte como 1/6 s; nem todas as ações entram | [SmashWiki](https://www.ssbwiki.com/Buffer) [S] |
| **Super Smash Bros. Ultimate** | 9 frames (9/60 = 0,15 s na escala de frames usada pela fonte), mais um buffer ao **segurar** | [SmashWiki](https://www.ssbwiki.com/Buffer) [S; a conversão para segundos é I] |
| **Celeste** | Pressione **e segure** pouco antes do chão para pular no frame do pouso. Duração não está no arquivo publicado | [Thorson](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html) [P]. O valor de 0,08 s apareceu só na minha hipótese de busca e **não foi confirmado** |
| **Super Meat Boy** | Ignora novo pulo pedido durante o pulo atual. É preciso soltar e apertar de novo | [DiGRA 2016](https://dl.digra.org/index.php/dl/article/download/771/771) [P, medição externa] |
| **Limbo** | Segurar o botão repete o pulo cerca de 0,05 s após cada pouso | [DiGRA 2016](https://dl.digra.org/index.php/dl/article/download/771/771) [P, medição]. É repetição ao segurar, não buffer de um toque |

- **Política para múltiplos comandos.** Em Brawl, o primeiro pedido na janela geralmente vence. Smash 4 introduziu prioridades: especial > escudo > ataque > pulo > stick. A wiki registra efeitos indesejados, como um jab guardado que vira ataque aéreo porque o personagem deixou o chão antes da execução ([SmashWiki](https://www.ssbwiki.com/Buffer)) [S]. Ou seja, guardar o **botão** pode trocar a ação quando o contexto muda.
- Em combate, Williams recomenda que o comando guardado possa ser trocado por outro antes da janela ([*Combat Canceled*](https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design)) [O/P de ex-dev]. Isso difere da regra de "primeiro vence" descrita para Brawl. As duas escolhas servem a objetivos diferentes.
- **Direção também pode ser intenção.** Uma análise da demo de Lies of P mostra uma esquiva guardada saindo em direção diferente da que o autor desejava. A recomendação é guardar a intenção, e não só o botão ([Margaris](https://jmargaris.substack.com/p/dodging-in-the-lies-of-p-demo-kinda)) [O; demo, talvez diferente do jogo final].
- Em Celeste, pulo, wall jump, super jump e dash consomem explicitamente seus pedidos guardados. No estado normal, o dash vem antes do pulo e, entre os pulos, o jump grace vem antes do wall jump ([Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P].

### Inferences

**Modelo mínimo** [I]. Código original e independente de engine:
```
ao_pressionar(acao):
    pedidos.adicionar(id, acao, tick, expira_em = tick + janela[acao],
                      direcao = congelar_se_necessario(acao),
                      contexto = filtros_de_validade(acao))

em_cada_tick, depois_de_atualizar_contatos:
    descartar_expirados_ou_invalidos(pedidos)
    candidato = resolver(prioridade, recencia, contexto, direitos_disponiveis)
    se candidato:
        executar_atomicamente(candidato):
            consumir_pedido(candidato.id)
            consumir_direito(candidato.direito)   // chão, coyote, ar, cancel...
            invalidar_direitos_conflitantes()
            aplicar_acao_uma_vez()
```

**Escolhas obrigatórias** [I]
1. **Relógio:** simulação, sem escala ou tempo real? Defina se a contagem pausa em hitstop, cutscene, menu ou slow motion. Nenhum padrão serve para todos. Em hitstop, pausar a janela preserva a chance de agir; deixar correr a encurta para o jogador.
2. **Início:** momento do hardware, recebimento pelo jogo ou tick lógico. Com fps irregular, guarde eventos com timestamp ou fila. Só consultar o estado do botão pode perder um toque curto.
3. **Uso:** só enquanto segura, após um toque, ou ambos? O toque ajuda o timing. Exigir hold até o pouso evita um pulo tardio indesejado.
4. **Pedidos iguais:** substitua pelo mais novo se representam uma nova tentativa. Só mantenha vários se o combo exigir, com limite de fila. Uma fila longa faz o personagem continuar agindo depois que a intenção mudou.
5. **Pedidos diferentes:** primeiro, último, prioridade fixa ou intenção mais específica. Defina uma regra para o mesmo tick; a ordem em que a engine chama os callbacks não deve decidir.
6. **Contexto:** congele a ação e a direção ou interprete na execução? Para esquivas, a direção do toque costuma expressar melhor a intenção. Para um ataque mirado, a mira atual pode ser melhor. Teste caso a caso.
7. **Limpeza:** após morte, teleporte, menu, troca de personagem/controle ou perda de foco, descarte o que for inseguro. Ao voltar, não invente um novo press só porque o botão continua pressionado.

**Pulo curto guardado** [I]. Se o botão foi solto antes do pouso, há três políticas:
- *Pulo mínimo:* respeita o toque curto. Bom para precisão.
- *Pulo cheio:* perdoa mais, mas pode contradizer o toque.
- *Guardar a duração do hold:* mais fiel e mais complexo. A trajetória ainda começa no pouso.

Se o botão continuar pressionado, conte o hold a partir da decolagem, e não do press, salvo decisão intencional. Caso contrário, parte da altura variável será gasta antes de sair do chão.

**Quando prejudica** [I]: combate de compromisso ou leitura com janela longa (a ação sai depois que a ameaça mudou), jogos de ritmo que avaliam o timing exato, pedidos repetidos, ações contextuais na mesma tecla, hitstun longo e latência variável. Feedback de "aceito", "guardado" e "executado" pode ajudar se os estados forem perceptíveis, mas um excesso de efeitos polui a tela.

**Teste** [I]: varra o press em ticks antes e depois da liberação, nos limites da janela. Cubra toque, hold e release, ações no mesmo tick, queda que cancela a ação, pouso em rampa, hitstop, troca de direção, perda de foco, 30/60/120 fps e fps irregular. Afirme que **cada ID gera no máximo uma ação**. Em playtest, compare quantos inputs perdidos foram recuperados com quantas ações surgiram sem intenção. Medir só a taxa de sucesso favorece janelas longas demais.

### Gaps
- Não confirmei valores para Celeste, Street Fighter 6, God of War moderno, jogos soulslike, shooters ou top-downs. O valor de 4 frames para SF6 veio de um comentário da comunidade sem fonte e não deve ser usado.
- Não achei estudo revisado que relacionasse duração do buffer e percepção de controle por gênero ou dispositivo.

---

## 5.4-C Correção de cantos e bordas (corner/ledge correction)

### Takeaway
A correção move o personagem um pouco para evitar um bloqueio contrário à intenção. Só vale quando o destino está livre, o deslocamento é limitado, a direção combina e a geometria não é, de propósito, um bloqueio ou perigo.

### Cited Findings

**Celeste: pequenas correções específicas por contexto.** Resolução lógica de 320×180 px ([Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P]:
- **Teto, ao subir:** se bater, testa deslocamentos laterais de 1 a 4 px e 1 px para cima. A direção da velocidade horizontal limita os lados testados. Parado na horizontal, testa a esquerda antes da direita.
- **Dash horizontal:** em colisão lateral, com `vy = 0`, testa até 4 px na vertical e mais 1 px à frente. Se estiver no chão e couber agachado, abaixa em vez disso.
- **Dash para baixo iniciado no ar:** testa até 4 px na lateral, compatíveis com a velocidade horizontal, para passar por uma borda.
- **Plataforma atravessável em dash horizontal:** pode subir até 6 px para o topo. Perto do chão, há outro ajuste, com verificação de 3 px.
- **Levantar-se, parado sob o teto:** procura espaço a até 4 px de cada lado e desliza a 50 px/s, sem teleporte.
- **Parede removida do caminho:** após bater, a velocidade horizontal é guardada por até 0,06 s. Se a parede sair do caminho, ela volta; se o sentido se inverter, é descartada.
- **Pancada no teto:** nos primeiros 0,05 s da sustentação de 0,2 s, se não houver correção, a pancada não encerra o timer de altura variável. Nos demais casos, encerra.

**Intenção espacial em jogos top-down.** Em The Legend of Zelda (NES), quanto mais Link continua se movendo, mais se alinha a uma meia-grade de 8×8 px. Isso evita que ele fique preso em quinas e melhora o alinhamento dos ataques. Em A Link to the Past, obstáculos têm quinas arredondadas que o desviam em 45°, e a espada faz um arco amplo. O autor admite não lembrar o ritmo exato da correção do NES ([Gilbert](http://troygilbert.com/deconstructing-zelda/movement-mechanics/)) [O; análise externa antiga].

**Perdão na hitbox, e não por deslocamento.** Em Canabalt, a hitbox tem menos área à frente, o que facilita chegar perto das caixas, e mais área atrás, para ajudar na borda. Os obstáculos têm só 2 px de altura de colisão: quase qualquer pulo os supera ([Saltsman](https://www.gamedeveloper.com/design/tuning-canabalt)) [P]. Monteiro também recomenda que o sprite possa ser maior que a hitbox, pois perdoar um quase acerto parece mais justo que punir sem contato visível ([guia](http://higherorderfun.com/blog/2012/05/20/the-guide-to-implementing-2d-platformers/)) [O].

**Dead Cells.** Segundo a cobertura, o jogo ajuda o personagem a subir na borda quando ele quase chega e tem cerca de 30–40 pequenas assistências. Os limites não foram divulgados ([80.lv](https://80.lv/articles/dead-cells-hidden-tricks-that-make-the-game-feel-fair); [transcrição/resumo em russo no DTF](https://dtf.ru/51865-kak-dead-cells-meshaet-vam-umeret)) [S].

### Inferences

**Procedimento seguro** [I]
1. Faça primeiro o movimento normal, com colisão contínua. Entre na correção só depois de uma colisão elegível.
2. Confirme a intenção: direção do input ou da velocidade, estado, velocidade mínima, lado visível e tipo de superfície. Input neutro precisa de regra própria.
3. Celeste, na correção do teto, testa só o **destino** de cada deslocamento, não o caminho ([Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P]. Com até 4 px e a geometria do jogo, o risco pode ser pequeno [I]; não presuma o mesmo em outra escala. Teste posições em ordem previsível, da menor à maior, dentro de um limite em unidades do mundo. **Teste tanto o caminho lateral quanto o destino** com o volume inteiro. Testar só o destino permite atravessar uma parede fina.
4. Se houver empate, use a intenção ou uma regra estável. Não dependa da ordem dos colliders. Se os dois lados forem igualmente válidos e não houver intenção, "não corrigir" pode ser mais justo.
5. Mova a colisão uma única vez e preserve só o movimento pretendido. Registre a correção e o motivo. Depois, atualize o chão, as plataformas e os perigos. A suavização fica no visual.
6. Limite a correção **acumulada** por ação, não só por tick. Quatro pixels por tick viram um trilho. Considere um pequeno cooldown ou exija sair do contato.

**Tipos que não devem se misturar** [I]

| Tipo | Corrige | Risco principal |
|---|---|---|
| Head/corner correction | Pancada no canto do teto durante a subida | Entrar em passagem proibida ou perder um teto intencional |
| Foot/ledge correction | Pés um pouco abaixo da borda | Virar um mantle grátis ou cancelar a queda |
| Dash correction | Dash preso em quina | Muda rota, distância e interação com o alvo |
| Corner sliding/alinhamento | Agarrar na quina em top-down | Desviar de perigos ou de um alinhamento preciso |
| Step offset | Degrau pequeno no chão | Subir no ar ou sobre algo que não deveria ser piso |
| Ledge grab/mantle | Borda escolhida, com mudança de estado | Captura indesejada e perda de controle |

- O tamanho em px de Celeste não serve direto em outro jogo. Compare o deslocamento com a largura da hitbox, a espessura da parede e o menor vão, e converta para pixels na câmera real. Teste o pior caso visual e o menor espaço seguro.
- Em 3D, use volume varrido ou vários testes, o plano da borda e a normal do topo. Uma quina vista pela câmera pode não estar alinhada ao movimento. Limite separadamente a lateral, a altura e o avanço.
- **Quando prejudica:** perigos adjacentes, quebra-cabeças, stealth, portas e plataformas móveis, competição, rotas secretas, corredores apertados ou desafios em que errar a quina é a habilidade testada. Marque exceções na geometria ou no contexto. Evite espalhar exceções pelo código do personagem.

**Teste** [I]: varra a posição relativa à quina, dentro e fora do limite, com direção neutra e contrária, os dois lados, velocidades, teto baixo, perigos, parede fina, objeto móvel e mudanças de fps. Verifique: sem correção fora do limite; volume nunca sobreposto; mesma entrada, mesma decisão; nenhuma correção acumulada acima do teto definido; velocidade, dash e cargas corretos. Mostre as tentativas rejeitadas no debug. Só desenhar a posição final esconde a causa.

### Gaps
- O texto original de Kyle Pulver sobre ledge forgiveness retornou 404. Também deu 404 uma página sobre SMB3 cuja URL tentei deduzir; sua existência nesse endereço não foi confirmada. Não usei seus detalhes, exceto quando outra fonte aberta os relata.
- Não achei valores primários de correção de canto para um personagem 3D.

---

## 5.4-D Magnetismo, snapping e aim assist relacionado

### Takeaway
"Magnetismo" mistura mecanismos diferentes: escolher um alvo, atrair o corpo, corrigir a rota, reduzir a sensibilidade, mover a mira ou desviar o projétil. Nomeie o efeito exato, limite-o e deixe o jogador recusá-lo.

### Cited Findings

**Alvos de locomoção em Psychonauts 2** ([Double Fine](https://www.doublefine.com/news/devin-article-raz-jump)) [P]:
- Saindo de um poste, por exemplo, o pulo procura outros postes ou bordas em uma região. A escolha considera distância e ângulo. Se houver alvo, o jogo calcula uma parábola e **desativa brevemente o controle aéreo**. Isso dá consistência e permite métricas mais tolerantes.
- No pulo vertical para um poste, a área de detecção acompanha a câmera. Quando o ângulo dificulta o alinhamento, o detector fica mais generoso. É uma assistência para erro de **percepção**, e não só de coordenação.
- Parado na borda e com o stick totalmente inclinado, o pulo ignora a aceleração normal e define vx em **cerca de 80%** da velocidade máxima de corrida. Isso ajuda quem anda até a borda, para e tenta saltar. Não é magnetismo, mas resolve a mesma intenção de alcançar o outro lado sem deslocar o personagem para um alvo.

**Outros alinhamentos**
- Celeste amplia o alcance do wall jump a uma folga de até 2 px. Para um super wall jump, Thorson lembra de "acho que 5 px" ([artigo](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)) [P]. O código publicado usa uma sonda de **3 px** para os dois ([Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P]. Em AABBs com posições inteiras, deslocar 3 px detecta uma folga de até 2 px [I], o que combina com o primeiro número. **O super wall jump de 5 px não aparece nesse arquivo.** Pode ser diferença de versão ou lembrança imprecisa; não há base para escolher.
- Em Dead Cells, após pular por cima de um inimigo, um ataque lançado antes da virada pode ser virado para ele, pois o jogo infere a intenção ([resumo no DTF](https://dtf.ru/51865-kak-dead-cells-meshaet-vam-umeret)) [S].
- Motion warping e target tracking aproximam ou giram ataques em janelas delimitadas. Ver 5.1-C.

**Aim assist: só mecanismos e termos.** Os nomes variam entre as fontes.
- **Desvio do tiro** (*bullet magnetism*, "auto-aim" ou "target magnetism"): muda a trajetória do projétil em direção ao alvo. Já *sticky targets* reduz o ganho da mira perto do alvo e *aim dragging* arrasta a mira com ele. A força pode acompanhar a latência ([página da taxonomia de Liu, Xu e Claypool](https://web.cs.wpi.edu/~claypool/papers/lag-taxonomy/ControlAssistance.html)) [P; página dos autores].
- No uso da comunidade de Halo, "auto-aim/bullet magnetism" desvia tiros. "Magnetism", às vezes chamado de friction, reduz a velocidade de giro e pode seguir o alvo de leve, só no controle ([Halopedia](https://www.halopedia.org/Aim_assist)) [S]. Assim, "magnetism" pode querer dizer mover o tiro ou a câmera. **Descreva o efeito; não confie só no nome.**
- O resumo do estudo da CHI 2014 cita três experimentos e cinco técnicas em jogo 3D. Elas foram bem no estande de tiro, mas perderam desempenho com elementos reais de jogo. Bullet magnetism e area cursor funcionaram em mais situações, e algumas técnicas ficaram perceptíveis demais ([registro do artigo](https://www.springermedizin.de/doi/10.1145/2556288.2557308)) [NA]. **Um bom resultado no laboratório não garante um bom resultado no level.**

### Inferences

**Separe seis efeitos no design e na telemetria** [I]

| Efeito | O que altera | Melhor uso | Dano típico |
|---|---|---|---|
| Aquisição | Qual alvo é escolhido | Ledge, interação ou melee | Trocar ou escolher o alvo errado |
| Aceitação ampliada | Distância ou janela, sem mover o corpo | Wall jump, agarrar ou interagir | A ação funciona longe demais |
| Snap | Posição ou orientação em um passo | Encaixe pequeno, em contato | Teleporte ou câmera brusca |
| Atração/warping | Trajetória ao longo do tempo | Lunge, ledge ou trilho | Roubo de controle, colisão ou alcance extra |
| Fricção da mira | Sensibilidade perto do alvo | Stick ou toque | Mira presa ao cruzar outro alvo |
| Desvio do tiro | Direção ou volume do projétil | Compensar mira imprecisa | Resultado difícil de explicar ou injusto em PvP |

**Escolha do alvo** [I]. Primeiro elimine candidatos inválidos: bloqueados, inalcançáveis, perigosos, fora da tela, contrários ao input ou fora do alcance. Depois pontue distância normalizada, ângulo até a **intenção** (input, velocidade ou câmera, conforme a ação), tempo até o contato, continuidade e prioridade de gameplay. Inclua histerese para evitar trocas, mas permita que um input forte em outra direção quebre a escolha. Se a melhor e a segunda melhor opções estiverem próximas e apontarem para lados opostos, é melhor ajudar menos.

**Execução segura** [I]
- Verifique o **caminho varrido** e o espaço de chegada, além da linha de visão. Alvo visível pode ser inalcançável.
- Defina ajuste máximo de posição, ângulo, velocidade, aceleração e duração. Limites por tick precisam ser convertidos de taxas por segundo.
- Reduza a força quando o jogador resiste ou se afasta. Só trave o alvo se a ação deixar isso claro. Cancele se ele morrer, teleportar, ficar bloqueado ou sair do limite.
- Para um lunge de melee, defina `alcance do movimento + alcance da hitbox`. A atração não pode aumentar escondida o alcance usado no balanceamento. Pare na distância de contato correta, não no centro do alvo.
- Em jogos em rede, escolha um alvo e um tick reconhecidos pelo sistema autoritativo. Valide distância, oclusão e tempo, e concilie os movimentos previstos. Não aceite sem validar a posição corrigida enviada pelo cliente.

**Quando prejudica** [I]: grupos densos, aliados entre inimigos, perigos junto ao alvo, PvP, escolha tática de alvo, mudança brusca de câmera, jogos cujo desafio é mirar ou medir distância e jogadores que tentam recuar. Reduza ou desative por contexto. A quantidade de ajuda pode depender do dispositivo, mas faça isso de forma transparente em modos competitivos.

**Teste** [I]: compare sem assistência, só com aquisição, só com movimento e com tudo. Use alvos fixos, móveis, sobrepostos, atrás de paredes, pequenos, distantes, junto de perigos e trocando de prioridade. Mantenha o input neutro, a favor e contra. Meça acerto, erro de seleção, deslocamento ou rotação acrescentados, tempo de controle perdido, cancelamentos e ações contrárias ao input. Pergunte se o jogador percebeu a ajuda, se ela foi justa e se ele conseguia escolher outro alvo.

### Gaps
- Não achei valores primários de alcance, cone, força ou duração de atração em melee para um jogo lançado.
- Não abri o PDF da CHI 2014: CORE retornou 403, e o link do autor, 404. Por isso, não listo magnitudes nem as cinco técnicas.
- Os termos de Halo vêm de wiki; não abri as fontes originais.

---

## 5.4-E Outras formas de perdão e interações entre assistências

### Takeaway
Perdoe uma diferença pequena de **tempo, espaço, direção ou informação**, e não qualquer falha. Coloque todas as assistências sob as mesmas regras de prioridade e consumo. A maioria dos bugs surge nas combinações.

### Cited Findings

**Outras técnicas documentadas**
- **Converter a ação depois do input.** Em Celeste, o climb jump para cima custa stamina. Se o jogador apertar para longe da parede logo depois, o jogo devolve o custo e aplica a velocidade horizontal do wall jump. A janela é de **0,2 s** no código ([Thorson](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html); [Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P].
- **Guardar velocidade** por 0,06 s após uma parede sair do caminho, ou impulso por alguns frames após uma plataforma parar: ver 5.4-C e 5.1-B [P].
- **Atrasar a saída da parede** em cerca de 1/20 s em Super Meat Boy: ver 5.1-B [S].
- **Dar a velocidade que faltou:** pulo parado com 80% da velocidade máxima em Psychonauts 2: ver 5.4-D [P].
- **Hitboxes favoráveis:** Canabalt muda as hitboxes do personagem, dos prédios e dos obstáculos por motivos diferentes ([Saltsman](https://www.gamedeveloper.com/design/tuning-canabalt)) [P]. A survey relata que, em Disc Room, hitboxes letais só se ativam após um atraso de **até 50 ms** ([Pichlmair e Johansen](https://arxiv.org/pdf/2011.09201)) [S para o jogo].
- **Mudança visível da gravidade:** hang no ápice com botão pressionado em Celeste, ou float e queda em fases em Psychonauts 2. Ver 5.1-B.
- A survey chama de *streamlining* o apoio que deixa a ação acompanhar a intenção. *Juicing* reforça eventos, e *tuning* ajusta a fisicalidade. São fins diferentes, mesmo na mesma ação ([Pichlmair e Johansen](https://arxiv.org/pdf/2011.09201)) [P: revisão de mais de 200 fontes, 2020/2022].

**Interações visíveis no código de Celeste** ([Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P]
- O pulo consome o buffer, zera o jump grace, reinicia a altura variável e limpa a janela de conversão do wall boost. Assim, o mesmo pedido não deve gerar um segundo pulo no update seguinte.
- O dash usa seu próprio buffer. O início do dash não zera diretamente o jump grace. No dash horizontal, um Jump com grace ativo aciona o super jump. A margem de tempo, portanto, também participa de uma técnica avançada. **Não significa que todo dash iniciado em coyote deva produzir uma técnica.** Essa é uma decisão intencional a documentar e testar [I].

### Inferences

**Princípio de consumo atômico** [I]. Separe duas coisas:
- **Pedido:** foi apertado um Jump com certo ID.
- **Direito:** o personagem pode pular do chão, do coyote, da parede ou no ar.

Na execução, uma única etapa escolhe e consome **um pedido e um direito compatível**. Ela também remove os direitos conflitantes antes de outro sistema rodar. Consumir só o pedido pode deixar o coyote ativo para outro press. Consumir só o coyote pode fazer o pedido gastar o pulo duplo no mesmo tick.

Ordem de prioridade de **exemplo**, não universal: morte/lock → ação explícita contextual → pulo do chão → coyote → wall jump → pulo aéreo. Se a parede está visível e o input aponta para fora, ela pode ter prioridade sobre o coyote. A regra deve refletir a intenção daquele jogo.

| Combinação | Falha típica | Regra e teste de aceitação |
|---|---|---|
| Buffer + coyote | O press pula no pouso e de novo pelo grace antigo | Mesmo ID gera 1 pulo. Invalidar coyote ao executar e durante a decolagem. Outro **press novo** só pula se houver outro direito |
| Coyote + pulo duplo | Um pulo tardio gasta a carga aérea | Dentro da janela, usar o direito do chão; fora dela, o aéreo. Conferir cargas em cada tick do limite |
| Buffer + pulo duplo | O jogador quer guardar o pulo para o pouso, mas o aéreo sai na hora | Regras possíveis: aéreo imediato, pouso previsto em poucos ticks ou hold/toque. Seja consistente e teste alturas. **Buffer não vê o futuro**: se o aéreo está disponível, o pedido já é válido |
| Buffer + altura variável | Toque curto vira pulo cheio ou o corte some | Guardar ou processar o release, definir hold mínimo e testar release antes, no e depois do pouso |
| Coyote + parede | Pulo do chão no lugar do wall jump, ou o inverso | Usar contato, direção e tempo. Testar a quina em que os dois valem |
| Coyote + queda/one-way | Drop-down vira pulo imediato | Queda voluntária não cria coyote, ou invalida o direito |
| Coyote + plataforma móvel | Velocidade antiga, duplicada ou do momento errado | Guardar origem, velocidade, tick e limite; aplicar uma vez na execução |
| Buffer + plataforma | Pula para fora ao tocar por 1 tick | Exigir contato elegível. Não confundir penetração ou toque lateral com chão |
| Corner correction + coyote | A correção detecta chão e recria o direito | Concessão só em transição válida. Não renovar no impulso de subida |
| Corner correction + dash | Distância extra ou dash cancelado | Separar o deslocamento da correção e o do dash, limitar por ação e manter colisão varrida |
| Snap/magnetismo + correção | Dois sistemas disputam ou somam deslocamento | Uma etapa decide por tick. Definir prioridade e limite total, e recalcular contatos |
| Magnetismo + buffer | Guarda uma ação e mira outro alvo na execução | Escolher se o alvo é travado no press ou revalidado. Testar morte, oclusão e troca |
| Step-up + pulo | O degrau prende, aumenta ou cancela o pulo | Sem step-up na subida, salvo exceção explícita. Testar na quina |
| Ground snap + pulo/rampa | O personagem é puxado de volta | Suprimir até haver separação segura, contato novo ou prazo, conforme a física |
| Hitstop + buffer/coyote | A janela acaba congelada ou fica infinita | Definir um relógio por janela. Aplicar pausas e limites, e testar durações |
| Direção guardada + cancel | Esquiva sai para o lado errado | Política explícita por ação. Testar stick neutro, trocado e câmera girando |
| Troca de estado + conversão | Ação, custo ou efeito ocorre duas vezes | Transação única: reembolsar, converter e marcar como finalizada. Recusar repetição |
| Assistência + rede | Cliente e servidor consomem direitos diferentes | Mesmos ticks, IDs e prioridades; repetição idempotente; teste com perda, atraso e correção |

**Escolha da assistência pelo erro** [I]
- *Cedo demais:* buffer, ou conversão curta depois do input.
- *Tarde demais:* coyote ou guardar o contexto anterior.
- *Um pouco fora do lugar:* hitbox favorável, janela espacial ou correção limitada.
- *Direção um pouco errada:* congelar ou interpretar a intenção, com saída clara.
- *Percepção ruim:* câmera, sombra, indicador ou contraste antes de aumentar a força da física.
- *Motor ou arquitetura falhou:* corrija contato, input e latência. Assistência não deve esconder bug.

**Teste de independência** [I]. Coloque uma flag em cada assistência e teste cada uma sozinha, todos os pares e o conjunto completo. Use testes em pares (pairwise) para reduzir combinações, mas **sempre** cubra todos os trios de risco: buffer × coyote × pulo aéreo; dash × coyote × rampa; e correção × snap × plataforma móvel.

### Gaps
- Não achei estudo que medisse a soma de várias assistências ou o ponto em que elas passam a parecer automáticas.
- Os detalhes das 30–40 técnicas de Dead Cells não foram publicados nas fontes que abri. A página da Game Developer só apresenta o vídeo da GDC 2019, que não assisti; também não abri uma transcrição.

---

## 5.1 + 5.4 Gênero e dispositivo: o que muda?

### Takeaway
O gênero define o risco, o compromisso e a informação disponível. O dispositivo define a precisão, a força do toque e o ruído do input. **Ajuste os dois separadamente**: controle não significa automaticamente aim assist forte, e platformer não significa sempre parada instantânea.

### Cited Findings

**Horror: menos controle não é sinônimo de mais medo.** Em Dead Space, a equipe primeiro limitou o movimento com base em jogos como Resident Evil 4. Depois das queixas em focus tests, aumentou a velocidade de giro e corrida. Segundo Bagwell, atmosfera, situações e timing bastavam, sem precisar tirar tanto poder do jogador. Dead Space 2 seguiu essa direção ([entrevista](https://www.gamedeveloper.com/design/-i-dead-space-2-i-s-bagwell-on-disempowerment-engineering-fear)) [P; fala do dev]. Em sentido oposto, um artigo defende que, em Silent Hill 4, o combate desajeitado ajuda o horror, embora o combate não seja muito bom ([artigo](https://www.gamedeveloper.com/design/the-scary-secrets-of-horror-design-from-silent-hill-4-the-room)) [O]. **Vulnerabilidade pode ser meta; input ruim não é a única forma de criá-la** [I].

**Corrida e veículos**
- Muitos jogos reduzem o ângulo máximo das rodas em alta velocidade. O guia dá exemplos **didáticos** de cerca de 10° em baixa e 2° em alta, para evitar derrapagem por ângulo excessivo. Em sistemas físicos, massa, suspensão, torque e pneus interagem, o que dificulta achar a causa de uma direção ruim. Em sistemas arcade, dá para controlar a curva diretamente, com raio dependente da velocidade e uma troca para slide ao passar do limite de aceleração. Aplicar apenas forças genéricas pode fazer o carro parecer sempre escorregando ([guia de implementação](https://www.gamedeveloper.com/design/implementing-racing-games-an-intro-to-different-approaches-and-their-game-design-trade-offs)) [O; os graus **não** são de jogo lançado].
- Criterion descreve a boa condução como uma base física sólida somada a vários ajustes, incluindo **câmera e assistências** ([Vehicle Feel Masterclass](https://gdcvault.com/play/1025383/Vehicle-Feel-Masterclass-Balancing-Arcade)) [P, abstract].

**Plataforma 3D e toque direcional.** Super Meat Boy 3D usa movimento do stick em oito direções e ângulos de 45° nos levels, para facilitar a previsão. Um círculo no chão e uma linha até ele ajudam a estimar profundidade. A equipe diz que o espaço 3D pode deixar o movimento naturalmente mais floaty ([PlayStation Blog](https://blog.playstation.com/?p=417022)) [P]. Isso é uma escolha para esse jogo de precisão, **não** uma regra para exploração 3D.

**Gamepad: medidas de stick.** A DiGRA testou **três controles específicos** (Xbox One, PS4 e Xbox 360), sem representar todas as unidades ([DiGRA 2016, Tabela 3](https://dl.digra.org/index.php/dl/article/download/771/771)) [P; amostra muito pequena]:
- O módulo máximo lido foi de 1,264, 1,100 e 1,277, acima de 1. A fonte recomenda limitar o vetor a módulo 1.
- As deadzones circulares medidas nos jogos foram **0,358 em Limbo** e **0,5 em Super Meat Boy**, no espaço normalizado do stick. São valores históricos, não recomendações.
- Ao soltar, o stick podia passar do centro (*blowback*). O maior pico horizontal foi 0,777 no Xbox One testado, e quatro jogos testados às vezes viraram o personagem ao parar. A solução **não é** usar uma deadzone de 0,777, pois ela destruiria a faixa útil. O autor pede soluções específicas.

**Toque**
- Em um estudo de 2010 com **12 pessoas**, um mesmo jogo teve 150% mais mortes nos botões virtuais do iPhone 3G que nos físicos do DS Lite. O nível foi concluído 42% mais rápido no DS ([Zaman, Natapov e Teather](https://www.csit.carleton.ca/~rteather/pdfs/fp2010.pdf)) [P]. São aparelhos antigos e diferentes, então não atribua tudo ao toque nem aplique a porcentagem a celulares atuais.
- Em um estudo com um top-down shooter do tipo "dual-analog", o toque teve o melhor desempenho. Mover por inclinação e mirar por toque ficou perto, mas mirar por inclinação prejudicou a navegação em alguns casos ([Teather, Roth e MacKenzie 2017](https://www.csit.carleton.ca/~rteather/pdfs/ec2017.pdf)) [P, abstract]. **Input alternativo depende da tarefa.**

### Inferences

**Por gênero** [I, exceto exemplos já citados]

| Gênero | Prioridades de locomoção e peso | Assistências a testar | Atenção |
|---|---|---|---|
| Platformer de precisão | Parada, reversão e pulo reproduzíveis; envelope e feedback claros | Coyote, buffer e cantos **pequenos**; hitboxes coerentes | Inércia pode ser mecânica central. Não torne a ajuda uma exigência de level |
| Ação/combate | Separar mover, evadir e atacar; efeito, recuperação e cancels legíveis | Buffer por ação, direção guardada, correção ou lunge limitado | Filas longas, alvo errado, alcance escondido e invencibilidade extra |
| Shooter | Aceleração/parada compatíveis com tiro; câmera estável; strafe e momentum conforme o jogo | Coyote e step-up em traversal. Mira por dispositivo, se fizer sentido | Enjoo, justiça em PvP, alvo errado e vantagem de velocidade |
| Horror | Custo e restrições a serviço da tensão; input confiável | Perdão discreto em portas, degraus e interações. Coyote só se houver pulo | Vulnerabilidade não deve vir de latência ou câmera ruim |
| Corrida/veículo | Grip, raio por velocidade, slip, contraesterço, recuperação e câmera | Assistências de direção/estabilidade ajustáveis; perdão curto em bordas, se houver traversal | Coyote/buffer só se houver pulo, boost ou drift adequado. Um só "fator de drift" mistura causas |
| Top-down | Parada e diagonal justas; mira e direção separadas | Alinhar ou arredondar cantos, guardar esquiva, snap discreto | Deslizar para o perigo e guardar a direção errada |
| Plataforma 3D | Ler profundidade; controle relativo à câmera; pulo parado e com corrida | Pista de pouso, pequenos ajustes de borda, alvo explícito e coyote | Seleção de borda errada, eixos que mudam com a câmera e sombra enganosa |

Os estilos se misturam. Por exemplo, um shooter de arena pode valorizar momentum, um de suspense pode travar a ação e um platformer pode ter Mario pesado. **A fantasia e o desafio do projeto vêm antes da etiqueta de gênero.**

**Por dispositivo** [I]

| Input | Característica | Ajuste e teste |
|---|---|---|
| Teclado | Direções digitais e mudanças abruptas. Pode sofrer limites de teclas simultâneas | Defina teclas opostas (neutra, última ou prioridade), normalize a diagonal e teste rollover. Curva de aceleração pode ajudar, mas um atraso pode prejudicar a precisão |
| Gamepad | Direção e intensidade, deadzone, ruído, overshoot e blowback | Use deadzone calibrável, remapeie a faixa válida **sem salto**, limite a módulo 1 e teste centro, cantos e soltura. Antes de inverter, uma defesa curta contra blowback **só** após soltar pode ajudar, mas custa tempo em reversões reais |
| Toque | Pouca referência tátil, polegar cobre a tela e a posição varia | Alvos amplos, base flutuante ou fixa, área segura, histerese e feedback. Teste polegares, aspectos de tela e perda de contato. Mais buffer só se os dados mostrarem toques cedo demais; não presuma janelas iguais |

- **Troca durante o jogo:** aplique pequenas perdas de resolução sem zerar a velocidade. Não reinicie janelas nem transforme o botão já pressionado em novo toque. Atualize os ícones. Em PvP, registre qual assistência estava ativa.
- **Acessibilidade:** assistências de movimento, janelas, mira, repetição por segurar e força da câmera devem poder ser ajustadas separadamente quando o jogo permitir. "Mais assistência" não é uma escala única.

### Gaps
- Não encontrei um conjunto primário de parâmetros comparáveis por gênero.
- Não achei valores de buffer ou dash em fontes primárias para Hades, Hyper Light Drifter ou Enter the Gungeon, nem dados atuais e controlados que comparem teclado, gamepad e toque para pulo. A palestra sobre Rocket League apareceu na busca; baixei só a página do Vault e não usei seu conteúdo. Os 120 Hz vieram de um resumo automático não aberto e não entram como fato.
- A página sobre handling de NFS Heat deu 404. A da Epic e uma entrevista com a equipe de SMB 3D deram 403, e a tese sobre sombras em 3D expirou. Não usei essas fontes. Assim, **não há prova aqui** de que uma sombra circular simples seja sempre melhor que uma realista.

---

## 5.1 + 5.4 Sintomas, causas e testes que separam as causas

### Takeaway
Não ajuste um número ao ouvir "floaty", "lento" ou "injusto". Reproduza o input, registre input, estado, física, animação e tela em uma mesma linha do tempo, e mude **uma variável por vez**.

### Cited Findings
- Jogadores podem dizer "lento", "pouco firme" ou "difícil" sem identificar latência. Vários pequenos atrasos se somam ([West](https://www.gamedeveloper.com/programming/programming-responsiveness)) [O].
- A ordem de input, física, eventos, movimento e renderização pode acrescentar frames. Na arquitetura simples do artigo, o melhor caso leva **até três frames** até a tela, ou cerca de 50 ms a 60 fps e 100 ms a 30 fps. Três erros de ordem dobram esses valores ([West](https://www.gamedeveloper.com/programming/programming-responsiveness)) [O]. Trata-se de um modelo, não de limite para todas as engines e telas atuais.
- Para separar física e feel, Double Fine mostrava fase, altura e distância do pulo no debug, e podia rodar a simulação sem mover o personagem ([Psychonauts 2](https://www.doublefine.com/news/devin-article-raz-jump)) [P].

### Inferences

**Triagem em cinco passos** [I]
1. **O evento chegou?** Registre press/release bruto e tick lógico. Se não, investigue leitura, foco ou perda de toque.
2. **O estado aceitou?** Registre contatos, direitos, lock, cooldown e motivo da rejeição. Se não, investigue as regras ou as janelas.
3. **A simulação agiu?** Compare v, a, g, posição e fase com a previsão. Se não, investigue física, ordem ou colisão.
4. **A tela mostrou?** Compare cápsula, malha, pose e câmera. Se divergirem, investigue interpolação ou animação.
5. **A pessoa entendeu?** Teste som, sombra, câmera, contraste e layout. Se os dados estão certos, pode ser legibilidade ou expectativa.

| Sintoma | Causas prováveis | Teste que separa |
|---|---|---|
| "Demora para responder" | Latência de tela/input, ordem de ticks, antecipação, aceleração ou rotação lenta | Compare press → log → primeiro Δv → primeiro pixel. Use cubo sem animação. Se o log já demora, não é só animação |
| Começa rápido, mas parece lento | Aceleração final baixa, velocidade baixa, câmera ou escala | Plote v(t) e distância(t). Mude só o FOV/câmera numa cópia. Se só a percepção mudar, é apresentação |
| "Escorrega" | Pouca desaceleração, cauda, inversão lenta, input residual ou animação deslizando | Solte e inverta separadamente; compare cápsula/malha e input bruto. Se a cápsula para e a malha não, é visual |
| Trava ou vira ao soltar stick | Deadzone, ruído ou blowback | Grave os eixos e reproduza em outro controle e com input sintético. Se só o hardware gera sinal oposto, não é fricção |
| Para "seco" e parece leve | Física correta, falta de follow-through, pose ou som | Compare a mesma trajetória com a apresentação ligada e desligada |
| "Pesado" vira injogável | Custo antes da reação, lock, giro lento ou pouca correção | Meça os quatro tempos de 5.1-C; ajuste só antecipação e depois só recuperação |
| "Floaty" | Subida/descida longas, hang, controle aéreo, queda terminal ou pouso fraco | Sobreponha y(t) e vy(t). Compare a mesma física com outro feedback. Depois, varie só g ou só `a_ar` |
| "Pulo bate no teto e morre" | Corte de velocidade, perda do hold, colisão ou correção falha | Registre vy e fase **antes e depois** do impacto; desative só a correção |
| Alturas diferentes | Passo variável, integrador, impulso duplicado, hold, plataforma ou dash | Repita input idêntico em fps e ticks diferentes; depois desligue um efeito por vez |
| Às vezes o pulo não sai | Toque perdido, contato falso, janela curta, prioridade, jump lock | Correlacione o ID do evento com motivo de rejeição/consumo. Varra offsets de ticks |
| Às vezes sai pulo duplo sozinho | Um input consumido duas vezes ou novo press real | Siga o mesmo ID e os IDs dos direitos. Dois saltos com **um** ID são bug |
| Pulo do coyote baixo | Queda antes do pulo, soma a vy negativa, corte ou corpo corrigido para baixo | Compare y, vy e fase no press. Teste substituir vy, reduzir a queda e devolver altura, uma alternativa por vez |
| Coyote falha na rampa | Contato pisca, perdeu origem ou normal, janela consumida | Mostre normais/contatos por tick e compare com piso plano |
| Pulo é cancelado na rampa | Ground snap reativo, impulso para o chão ou normal errada | Desligue só o snap, mantendo física/input. Se resolver, confira a regra de supressão |
| Personagem quica ao descer | Pouca aderência, alternância de contato ou projeção errada | Plote altura até o chão e contato em várias velocidades. Compare snap com projeção |
| Prende em degrau/quina | Step-up, skin, malha ou cápsula, correção sem folga | Mostre varredura e normais. Troque só a geometria de teste por uma quina simples |
| Passa por parede no dash | Deslocamento maior que o obstáculo, snap ou correção sem caminho varrido | Compare deslocamento por tick, sweep e os ajustes. Teste parede de várias espessuras |
| Escorrega da plataforma móvel | Plataforma move depois, referencial errado ou atraso visual | Compare posições no **mesmo tick**; depois desligue a interpolação só no visual |
| Salta com impulso errado | Velocidade antiga, somada duas vezes ou limitada | Registre velocidade instantânea, guardada, aplicada e deslocamento |
| Gruda ou muda de alvo | Área longa, histerese, prioridade, pouca saída ou alvo inválido | Mostre pontuações e motivos. Mantenha a direção oposta e bloqueie o caminho |
| Melee parece teleportar | Warping forte, passo, animação ou correção de rede | Compare raiz, cápsula e malha. Limite só o warping; repita localmente e com rede |
| Está visível no chão, mas cai | Contato, hitbox ou câmera/sombra enganosa | Mostre colisão e projeção do centro/pés. Compare uma câmera ortogonal de debug |
| Só com fps irregular falha | `dt` grande, eventos perdidos, catch-up, filtro ou toque só no render | Reproduza timestamps e padrão de frames. Ligue/desligue a fila de eventos **sem mudar a física** |
| Fica ruim só online | Predição/reconciliação, tick diferente, eventos repetidos | Grave os dois lados por ID/tick. Teste zero latência, depois só atraso, jitter e perda |
| Jogador acha injusto, mas o log está certo | Feedback, câmera, escala, regra inesperada ou ajuda ambígua | Peça que preveja o resultado antes de revelar dados. Teste só a apresentação e depois só a regra |

**Evite causas confundidas** [I]. Não mude gravidade e altura variável ao mesmo tempo, por exemplo, e depois atribua a melhora só à gravidade. Para comparar, use uma linha de base imutável, input gravado, o mesmo tick, presets com versão e ordem aleatória em playtests. Só aplique a mudança se ela melhorar o sintoma **sem** estragar o envelope, o acerto intencional e a leitura.

### Gaps
- A tabela é uma síntese de engenharia, não um diagnóstico validado em experimento. Confirme causas raras em um perfilador ou debugger de física.

---

## 5.1 + 5.4 Independência de frame rate

### Takeaway
Multiplicar por `dt` não garante o mesmo movimento. Prefira simulação em passo fixo, interpolação **só para mostrar**, amostras de input com timestamp e testes de aceitação em vários padrões de frames. Para certas equações simples, use solução exata.

### Cited Findings

**Passo fixo** ([Fiedler, *Fix Your Timestep!*](https://gafferongames.com/post/fix_your_timestep/)) [O; referência técnica clássica]:
- Uma simulação que recebe `dt` variável pode mudar a sensação, atravessar paredes ou ficar instável. Limitar o passo evita extremos.
- O padrão usa um **acumulador**: o render fornece tempo, e a simulação o consome em passos fixos. A sobra fica no acumulador. A tela interpola entre o estado anterior e o atual, usando a fração que sobrou.
- Se simular custa mais tempo do que o tempo simulado, surge uma *spiral of death*. Deixe folga de CPU ou limite os passos por frame; com o limite, o jogo fica mais lento sob carga.
- Passos variáveis divididos não produzem **exatamente** os mesmos resultados por causa dos restos e da precisão de ponto flutuante. Passos iguais ajudam a reproduzir resultados, mas não garantem determinismo entre plataformas [última frase é I].

**Integração do pulo.** Pittman recomenda, para **aceleração constante em todo o passo**, `pos += v·dt + ½a·dt²` e depois `v += a·dt` (slides, [PDF](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Pittman_Kyle_BuildingABetterJump.pdf)) [P]. É exata em matemática contínua nos tempos amostrados. O computador ainda arredonda os valores. Se a aceleração depende da posição ou velocidade, muda durante o passo ou há colisão, divida o passo ou use outro método. Para aceleração variável, o slide diz que o erro acumulado em relação a Velocity Verlet é `Δacc·Δt·Δt`, sem informar a grandeza nem mostrar a derivação [P]. A expressão tem unidade de posição. Pelo pseudocódigo dos slides, a diferença de **velocidade** em um passo é `½·Δa·dt`; mantida por mais um passo, ela desloca a posição em `½·Δa·dt²` [I]. **Não use a expressão do slide como limite de erro sem rever a derivação.**

**Quake III: um caso real de arquitetura e quantização** ([bg_pmove.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_pmove.c), [bg_slidemove.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_slidemove.c), [g_main.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/g_main.c)) [P]:
- Na gravidade, o movimento usa a média entre a velocidade inicial e a final, o que é exato para gravidade constante antes dos efeitos seguintes.
- Ainda assim, ao fim de **cada** comando, o jogo ajusta a velocidade por `SnapVector` para economizar rede.
- Comandos longos são divididos em blocos de até 66 ms para evitar dependência do fps. Um modo fixo opcional usa 8 ms por padrão, mas vem **desligado**.

**Suavização por frame.** Um `lerp` com coeficiente fixo em cada frame muda conforme o fps. Use uma exponencial baseada no tempo. Para converter o coeficiente `c` ajustado em certo fps, use `rate = −fps·log2(1−c)` e depois `peso_restante = exp2(−rate·dt)`. O artigo só afirma equivalência para alvo constante no intervalo ([Howling Moon Software](https://howlingmoonsoftware.com/improved-lerp-smoothing/)) [O técnico para a fórmula; a ressalva sobre alvo variável é I].

**Picos de frame também prejudicam, mesmo com a física correta.** Um estudo da FDG 2026 com **31 pessoas** testou picos disparados **pelas próprias ações do jogador** em um platformer 2D (SuperTux Classic) (nominais de 0, 75, 150 e 225 ms; os três picos medidos foram 91,5, 164,4 e 234,4 ms). No conjunto, 75 ms não reduziram significativamente o sucesso, mas 150 ms ou mais reduziram. A suavidade percebida caiu com o tamanho, e tarefas mais precisas foram mais afetadas. Dash, wall jump e planar não foram testados, nem frequências reais de stutter ([Tokey et al.](https://web.cs.wpi.edu/~claypool/papers/spikes-fdg-26/paper.pdf)) [P]. **Isso não torna 75 ms um pico aceitável para todo jogo.** Sucesso e qualidade percebida são métricas diferentes, e o valor medido era cerca de 92 ms.

### Inferences

**Erro em um pulo simples** [I]. Escala arbitrária: `h = 3`, `t_up = 0,4 s`, `v0 = 15/s`, `g = 37,5/s²`. O impulso já foi aplicado antes do primeiro passo. Os picos abaixo são das posições em cada passo:

| Integrador | 30 Hz | 60 Hz | 120 Hz | 240 Hz |
|---|---:|---:|---:|---:|
| Semi-implícito (v antes da posição) | 2,750 | 2,875 | 2,938 | 2,969 |
| Explícito (posição antes de v) | 3,250 | 3,125 | 3,063 | 3,031 |
| Exato para `a` constante | 3,000 | 3,000 | 3,000 | 3,000 |

- Quando o ápice cai em um passo, o erro de altura dos dois métodos de Euler é de aproximadamente `∓v0·dt/2`, negativo no semi-implícito e positivo no explícito. O método exato também pode **mostrar** um pico menor se o ápice cair entre passos. Calcule o ápice contínuo se a métrica exige precisão.
- O pouso ocorre em um passo discreto, salvo se a colisão calcular o instante do contato. Por isso a duração do salto também pode mudar, mesmo com integração exata.
- Um Euler semi-implícito em **passo fixo** pode ser uma boa escolha: ajuste ou meça o pulo no tick real e mantenha esse tick. Mudar 60 para 120 Hz muda a altura. Um método "errado" e estável ainda pode ser consistente; com passo variável, não.

**Exemplo inspirado no Quake III** [I]. Simulei apenas `v0 = 270`, `g = 800`, posição pela média das velocidades e vy arredondada ao inteiro mais próximo por passo. Sem arredondar, o ápice é 45,56 u. Com arredondamento, os maiores pontos amostrados foram 54,59 (3 ms), 48,53 (8 ms), 47,31 (13 ms), 44,89 (16 ms) e 46,13 u (33 ms). Não usei a implementação exata de `SnapVector` da build, outras regras nem medi o jogo, então **não são alturas oficiais**. O exemplo mostra que quantizar estado **depois** de integrar corretamente pode reintroduzir a dependência do passo. Note que a diferença não cresce em uma única direção.

**Outras fontes de dependência e suas defesas** [I]

| Código frágil | Efeito | Solução e teste |
|---|---|---|
| `vy += impulso·dt` para um pulo instantâneo | Menos impulso em fps alto | Impulso já é Δv; aplique **uma vez**. Se for força durante um período, integre cada trecho |
| `v *= 0,9` a cada frame | Para mais rápido em fps alto | `v *= 0,9^(dt/(1/60))` se 0,9 foi ajustado a 60 fps; ou `exp(-k·dt)` |
| `lerp(atual, alvo, 0,1)` por frame | Após 0,5 s restam 20,6% do erro em 30 fps, 4,24% em 60 e 0,18% em 120 | Use exponencial. `c = 0,1` a 60 fps equivale a half-life de cerca de 0,110 s |
| Corte de altura repetido enquanto o botão está solto | Corte mais forte em fps alto | Aplique uma vez na borda do release ou use uma força contínua e exata |
| Limites por fase (`t < T`, `abs(vy) < v_a`) no meio do passo | O efeito começa/termina cedo ou pula a fase | Divida no instante do evento ou use ticks fixos; teste logo antes, no e depois do limite |
| Aceleração, depois clamp, depois drag em ordem diferente | Outra velocidade máxima e outra parada | Documente a ordem e verifique contra a solução ou baseline |
| Timer sem semântica de limite (`0,1 s`, `>` ou `≥`) | 5 ou 6 ticks a 60 Hz | Converta com regra explícita e use ticks inteiros, com início, fim e ordem documentados |
| Input só lido na simulação | Toque curto some ou é contado várias vezes em catch-up | Fila com timestamps/IDs; cada press é atribuído ou consumido uma vez. Em vários passos, o **hold** continua, o press não se repete |
| Input lido só no render e física mais rápida | Atraso e toques perdidos | Coletar eventos de forma independente; atribuir ao tick correto. Sem timestamps, documente a perda de precisão |
| Colisão só na posição final | Atravessa parede, erra pouso e depende do tick | Sweep, cálculo do instante de impacto ou subpassos. Retome o movimento do tempo restante e limite as repetições |
| Contatos/plataformas em ordem diferente | Deslize, velocidade dupla, perda de chão | Plataforma → personagem, deslocamento único e contatos revalidados. Teste ordem e rotações |
| Catch-up executa muitos passos | Input parece acelerar, timers expiram ou jogo congela | Limite de passos, orçamento de CPU, política de descartar ou atrasar tempo e telemetria |
| Interpolação alimenta a física | Estado autoritativo fica atrasado e colisões divergem | Interpole só a apresentação; corte a interpolação após teleporte |
| Eventos da animação comandam a física no render | Frames perdidos atrasam ou repetem o impulso | Evento por tick da simulação, uma vez, com ID. A apresentação reage a ele |

**Teste mínimo** [I]
- Rode em 30, 60, 120 e 240 fps, com 59,94 Hz e frames irregulares. Inclua pausas e catch-up. A simulação deve usar o mesmo tick. Para jogos com passo variável, defina uma faixa de `dt` suportada e recuse passos maiores.
- Meça ápice e tempo contínuos, posição amostrada, distância, pouso, velocidade máxima, distância de parada, janelas e fases. Teste também deslocamentos iniciais menores que um frame.
- Para física fixa, o **estado por tick** deve coincidir (ou ficar dentro da tolerância declarada, entre plataformas). Compare-o antes da interpolação. A imagem pode aparecer em instantes diferentes.
- O input gravado deve usar **timestamps ou ticks**, não números de frames renderizados. Teste um press curto inteiro entre dois renders, press e release no mesmo frame, e várias ações no mesmo tick.

### Gaps
- Não verifiquei o `dt` e o arredondamento da build de Celeste, nem a implementação e o modo de arredondamento de `SnapVector` em cada plataforma de Quake III. Também não medi os dois jogos.
- Limites de erro para cada integrador dependem de forças, colisões e passo. A tabela cobre só o pulo mostrado.

---

## 5.1 + 5.4 Medições objetivas e playtests

### Takeaway
Meça mecanismo, envelope, latência e resultados por tarefa. Depois, use testes cegos com jogadores para avaliar justiça, controle, peso e satisfação. **Métricas não determinam sozinhas o que é bom, e uma nota média também não mostra por que algo falhou.**

### Cited Findings

**Método de latência de West** ([artigo](https://www.gamedeveloper.com/design/measuring-responsiveness-in-video-games)) [P; medições antigas, principalmente PS3/Xbox 360]:
- Filme o controle e a tela, encontre o primeiro frame com o botão todo pressionado e conte até a primeira resposta visível. Com câmera de 60 fps, a resolução é de 16,7 ms; o erro exato depende do alinhamento, da câmera e da tela [conta e ressalva: I]. Desconte a tela só se ela foi medida no mesmo cenário.
- O menu do PS3 respondeu em 3/60 s em CRT e 5/60 s na tela plasma dele. GTA IV mediu 12/60 s com plasma e 10/60 s (166 ms) após descontar 2/60 s. Skate parecia responsivo com 10/60 s, em parte porque a ação começa **antes do fim** do gesto. Genji conseguia 6/60 s a 30 fps. **FPS e latência não são a mesma coisa.**
- As metas sugeridas por West eram 4/60 s a 60 fps e 6/60 s a 30 fps, sem passar de 8/60 s a 30 fps. São recomendações para aquele contexto, **não limites universais de hoje**.

**Latência e desempenho não têm um limite único**
- Em navegação em primeira pessoa, um estudo com **30 pessoas** encontrou piora linear do desempenho e da qualidade percebida entre **25 e 375 ms**. A pontuação média foi mais de 25% maior a 25 ms do que a 375 ms. Não houve diferença significativa entre latência local e de rede **sem técnicas de compensação** ([Liu e Claypool, CHI 2022](https://web.cs.wpi.edu/~claypool/papers/nav-chi-22/paper.pdf)) [P]. O jogo era hide-and-seek, e não um pulo.
- O resumo de um estudo de platformer diz que atrasos **constantes de até 300 ms** não afetaram a experiência, mas jitter somado a 200 ms aumentou a percepção do lag e atrapalhou aprendizado e desempenho ([registro](https://repository.upenn.edu/handle/20.500.14332/36410)) [NA]. Outro resumo dos mesmos pesquisadores diz que atrasos afetam diversão **e** desempenho ([registro](https://repository.upenn.edu/handle/20.500.14332/36434)) [NA]. Os trechos não bastam para explicar a diferença. Eles também se chocam com a recomendação de West. **Não transforme 300 ms em meta de latência.** Meça atraso e variação, e teste a própria tarefa.

**Evidência direta e fraca sobre assistências.** Uma dissertação universitária de 2026 comparou versões sem assistência, com ajuda invisível e com ajuda visível em um platformer 3D. As notas médias de **habilidade percebida** foram 5,5, 5,5 e 5,63. Nos comentários, alguns elogiaram o controle do pulo na versão invisível, mas outros a acharam menos desafiadora ([Staffordshire University, PDF](https://gradex.staffs.ac.uk/wp-content/uploads/2026/04/5594_Assistance-in-Games-Emphasis-Games-Development-Project-Dissertation-Ryan-Lusty.pdf)) [P; não revisado por pares]:
- O plano era recrutar 10–20 pessoas. Não localizei a amostra final nos trechos que consultei.
- A versão invisível mudou **também** gravidade e velocidade no ápice, limite da queda e corte do pulo. Portanto, o estudo não isola coyote time nem buffering.
- A conclusão de que a ajuda invisível aumenta a percepção de habilidade não aparece na média (5,5 e 5,5). Use-a só como pista para uma pesquisa melhor, **não como prova**.

**Ferramentas de prática.** O GMTK Platformer Toolkit permite mudar mais de 30 variáveis, inclusive velocidade máxima, altura do pulo, coyote e squash/stretch, e testar em um level ([página](https://gmtk.itch.io/platformer-toolkit)) [S/educacional]. Serve para explorar. Não usei números da ferramenta nem do vídeo como evidência.

### Inferences

**Painel objetivo por build e preset** [I]. Registre tick, escala, câmera, input, fps e versão.

| Categoria | Medidas | Como medir |
|---|---|---|
| Aceleração | t10, t50, t90, tempo até v_max ou tolerância, distância até t90 | Degrau 0→100%, em várias intensidades analógicas. Use t90/t95 em curvas exponenciais |
| Parada e inversão | Tempo e distância para soltar, frear e inverter; excesso de velocidade | Partir de cada faixa de velocidade, na mesma superfície |
| Giro | Tempo para 45°, 90° e 180°, raio e perda de v; corpo e movimento separados | Controle parado, correndo, com stick parcial e câmera parada/em movimento |
| Pulo no chão | Altura mín./máx., t_up, t_down, tempo total, vy e velocidade de impacto | Press/release em todos os ticks relevantes; ápice contínuo, se necessário |
| Alcance | Distância parada, correndo e com hold; vãos de altura diferente | Simulação mais teste no level, dos dois lados, com e sem controle aéreo |
| Ar | Aceleração, inversão, correção máxima, v_max e terminal | Parado, a favor e contra o input; cada fase do pulo |
| Estados especiais | Ganho e momento do segundo pulo, wall jump e dash; carga, lock e saída | Matriz de estados e momentos, mais logs de consumo |
| Superfície | Velocidade, contato, degraus, descida e impulso herdado | Rampas no limite, emendas, degraus, rotação e aceleração da plataforma |
| Assistências | Aceitos/rejeitados por offset, Δposição/Δângulo, alcance extra, janelas, consumo e motivo | Matriz automática, curva de aceitação e registro por ID |
| Resposta | Evento → lógica, Δv, primeiro pixel, efeito e retorno do controle | Logs sincronizados e câmera de alta velocidade. Informe mediana e p95, não só média |
| Consistência | Mesmo estado por tick, sucesso, erro espacial/temporal, perda/duplicação | Muitos testes, fps irregulares, controladores e condições de rede |
| Animação | Erro malha–cápsula, deslizamento do pé, tempo de warping e eventos | Posições locais e do mundo, sem confundir com a interpolação |

**Métrica do envelope** [I]. Não registre só a altura e a distância máximas. Faça um mapa `(x, y)` dos pontos alcançáveis, com início, plataforma, direção, hold, velocidade de entrada e assistência. Marque também a **fração de tentativas bem-sucedidas** de jogadores. Um ponto alcançável em uma simulação perfeita pode ser difícil demais como requisito de level.

**Erros de intenção** [I]. Classifique cada tentativa:
- *Verdadeiro positivo:* a ajuda executou o que a pessoa queria.
- *Falso negativo:* a pessoa queria a ação, e o jogo recusou.
- *Falso positivo:* a ajuda executou algo não pretendido.
- *Verdadeiro negativo:* o jogo não ajudou quando não deveria.

Reduzir falsos negativos costuma aumentar falsos positivos. Por isso, **não avalie só se mais jogadores passaram do obstáculo.** Para descobrir a intenção, combine input, trajetória, vídeo e uma pergunta logo após a tentativa. Os dados do input sozinhos não leem pensamentos.

**O que precisa de jogadores** [I]: sensação de peso, controle e resposta; se a física e o resultado são previsíveis; se uma recusa ou ajuda parece justa; aprendizagem e domínio; qual alvo queriam; conforto; diferenças de dispositivo, acessibilidade e experiência; e se a fantasia do personagem foi transmitida. Um especialista e um iniciante podem preferir resultados diferentes sem que um deles esteja errado.

**Protocolo de playtest** [I]
1. Escreva a hipótese e a métrica de segurança, por exemplo: "coyote reduz pulos atrasados sem aumentar pulos não pretendidos".
2. Teste uma variável ou efeito por vez e registre o preset. Faça primeiro testes automáticos e sem níveis ajustados para a versão nova.
3. Use comparação cega, com a ordem das versões equilibrada ou aleatória, e tarefas e levels equivalentes. Equilibre a experiência e o dispositivo. Dê tempo de adaptação, pois jogar primeiro com uma versão influencia a seguinte.
4. Antes de explicar a ajuda, pergunte: o que você tentou fazer? O que esperava? O que aconteceu? Pode repetir? Só depois peça notas de controle, justiça e peso. Evite perguntas sugestivas, como "a nova versão não está mais responsiva?".
5. Compare falsos positivos e negativos, erros, tempo e tentativas com comentários e gravações. Inclua iniciantes, especialistas, quem tem dificuldades motoras e quem prefere assistência desligada.
6. Inclua uma sessão posterior quando quiser medir domínio. Cinco minutos mostram a primeira impressão, não o aprendizado.
7. Na conclusão, informe amostra, variação, limites e possíveis regressões. Com poucos jogadores, trate os resultados como descobertas de usabilidade, não como uma estimativa para a população.

**Critérios de aprovação** [I]. Defina-os **antes** do teste: altura e tempo com tolerâncias, zero consumo duplicado, nenhuma correção fora do limite, estados iguais no tick fixo e latência p95 dentro do orçamento do projeto. Para jogadores, defina também a melhora esperada, o aumento máximo de falsos positivos e os grupos a proteger. Não use uma meta global de milissegundos só porque outro jogo a adotou.

### Gaps
- Não há evidência aqui para um questionário validado especificamente para movimento. O Game Experience Questionnaire citado na dissertação avalia a experiência de forma mais ampla, e não verifiquei sua validade para este uso.
- Não encontrei amostra ideal, janela de justiça nem limite de falsos positivos válidos para qualquer jogo.

---

## Confiança, fontes antigas e discordâncias

### Takeaway
As melhores evidências são os dados e códigos dos próprios desenvolvedores, **cada um no seu contexto**. Medições externas, opiniões de praticantes e estudos pequenos ajudam a formular testes, mas não a definir padrões universais.

### Cited Findings
- **Janela do super wall jump em Celeste:** Thorson lembra de cerca de 5 px; o arquivo publicado usa uma sonda de 3 px. Ver 5.4-D ([artigo](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html); [código](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) [P × P]. **Não resolvido.**
- **Coyote em Celeste:** 0,1 s no código; "5 frames" no wiki não aberto. Os passos do timer podem dar 5 ou 6. Ver 5.4-A. **Não resolvido para a build final.**
- **Pulo ideal:** 0,70–0,80 s (Daniels) contra máximos de 0,85–1,05 s em três jogos da DiGRA. Os métodos diferem. Ver 5.1-B.
- **Gravidade assimétrica:** Psychonauts 2 muda a gravidade por fase. Celeste usa a mesma gravidade básica na subida e na queda, com hang e velocidade máxima. As duas soluções funcionaram em jogos lançados. Ver 5.1-B.
- **Controle aéreo de Mario:** Swink diz que a resposta no ar é bem menor que no chão; a DiGRA lista os mesmos valores de aceleração e inversão nos dois casos. Ver 5.1-A. **Não resolvido.**
- **Cancels:** jogos e designers escolhem liberdade ou compromisso conforme o público e o risco. Ver 5.1-C.
- **Horror:** Dead Space reduziu a restrição após testes; outro texto defende o efeito positivo de um combate desajeitado. Ver a seção sobre gêneros.
- **Latência:** recomendações e resultados mudam com a tarefa, o hardware, o jitter e a métrica. Ver a seção de medições.
- **Pressão sobre a resposta:** Daniels diz que jogadores esperam resposta imediata no pulo, mesmo que pareça "arcade" ([artigo](https://derek-daniels.squarespace.com/blog/2013/2/23/game-feel-part-2)) [O]. Cooper apresenta a antecipação como uma troca que depende do projeto ([capítulo](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)) [O].

### Inferences
- Se duas fontes usam unidades, versões ou métodos diferentes, **mantenha os dois valores** e descubra por que diferem. Uma média inventada não representa nenhum dos jogos.
- As fontes sobre arquitetura do loop, deadzones antigas, latência de PS3/Xbox 360 e iPhone 3G são úteis pelo método e pelo conceito. Os números precisam de medição nova no hardware de hoje.
- A amostra favorece platformers 2D com código ou textos públicos. Não trate a falta de valores públicos em ação, shooters e corrida como prova de que esses gêneros não usam essas técnicas.
- Todo valor inicial de um projeto deve ser marcado como **hipótese a testar**. Defina-o a partir do envelope, dos ticks e dos erros observados, e não pela média das tabelas.

### Gaps
- Não encontrei uma base pública comparável, com unidades e versões padronizadas, que cubra todos os gêneros.

---

## Checklist de cobertura

Legenda: **[x]** coberto com evidência; **[~]** coberto, mas com evidência limitada ou forte dependência de inferência; **[GAP]** não há boa evidência na pesquisa.

### 5.1 Personagem
- [x] **Locomoção**: curvas, velocidades, relações e exemplos (5.1-A).
- [x] **Aceleração**: arranque, desaceleração, inversão, modelos e medições (5.1-A).
- [~] **Fricção/drag e velocidade máxima**: Quake, Celeste e equações. A ligação direta com palavras usadas por jogadores é inferência (5.1-A).
- [~] **Turn rate**: inversão medida em 2D; em 3D, princípios e testes. **[GAP]** curva completa de jogo 3D lançado (5.1-A e C).
- [~] **Controle aéreo**: valores de Celeste e DiGRA; limites por gênero são inferência (5.1-A e B).
- [~] **Snappy, heavy, floaty e slippery**: mapa testável. **[GAP]** faixas com validação controlada (5.1-A).
- [x] **Pulo**: altura, tempo, distância, v0 e g, com derivação (5.1-B).
- [x] **Gravidade**: simétrica, assimétrica e por fase, além da velocidade terminal (5.1-B).
- [x] **Apex hang**: equações, Celeste e Psychonauts 2 (5.1-B).
- [x] **Altura variável**: quatro modelos e exemplos (5.1-B).
- [~] **Pulo duplo**: design de Plague Knight, equações e testes. **[GAP]** conjunto completo de parâmetros de um jogo lançado (5.1-B).
- [x] **Wall jump**: Celeste, Super Meat Boy e regras de controle; Titanfall complementa com wall-run (5.1-B, 5.4-D e E).
- [x] **Dash**: Celeste, cálculo e aspectos de implementação (5.1-B e 5.4-C).
- [~] **Rampas**: Quake III, Action Henk e guia 2D; regras gerais também por inferência (5.1-B).
- [~] **Degraus**: algoritmo de Quake III. **[GAP]** valores de jogo moderno 3D (5.1-B).
- [x] **Plataformas móveis**: Celeste/TowerFall, herança de velocidade e testes (5.1-B e 5.4-E).
- [~] **Peso**: antecipação, recuperação, animação, câmera e som. **[GAP]** efeito isolado de cada recurso e duração ideal (5.1-C).
- [x] **Animação × controle**: cancels, root motion, código e warping. Palestras não abertas estão identificadas (5.1-C).

### 5.4 Assistências
- [x] **Coyote time**: mecanismo, valores, contexto, riscos e testes (5.4-A). **[GAP]** janela ideal isolada por estudo.
- [x] **Input buffering de pulo**: mecanismo, valores, riscos e testes (5.4-B). **[GAP]** valor verificado de Celeste.
- [~] **Input buffering de ações**: Smash, God of War, Lies of P (demo), regras e testes. **[GAP]** valores primários modernos por gênero (5.4-B).
- [~] **Correção de borda/canto**: Celeste, Zelda, Canabalt e Dead Cells, procedimento e testes. **[GAP]** valores primários em 3D (5.4-C).
- [~] **Magnetismo e snapping**: Psychonauts 2, Celeste, melee e testes. **[GAP]** valores primários de atração em melee (5.4-D).
- [~] **Aim assist relacionado a magnetismo**: termos, limites e resumo da CHI 2014. **[GAP]** resultados completos e magnitudes (5.4-D).
- [x] **Outras técnicas de perdão**: hitboxes, conversão, impulso guardado e velocidade no pulo parado, entre outras (5.4-E).
- [x] **Consumo duplo e outras interações**: regra atômica e matriz de testes, com evidência de código em Celeste; a generalização é inferência (5.4-E).
- [~] **Quando cada ajuda prejudica e como testar**: coberto nas quatro assistências principais; em grande parte, inferência de engenharia (5.4-A a E).

### Temas transversais
- [~] **Platformer de precisão, ação, shooter, horror, corrida/veículo, top-down e plataforma 3D**: todos cobertos. A comparação é, em parte, inferência. **[GAP]** parâmetros comparáveis por gênero.
- [~] **Teclado, gamepad e toque**: todos cobertos. Há medidas para gamepad e toque, mas são antigas ou limitadas. **[GAP]** teclado e comparação atual em tarefas de pulo.
- [~] **Sintomas, causas e testes diferenciais**: tabela completa; baseada em engenharia e inferência, não validada experimentalmente.
- [x] **Independência de frame rate**: integração, passo fixo, input, suavização, limites e testes.
- [x] **Medições objetivas**: locomoção, pulo, assistências, latência e consistência.
- [~] **Necessidade de playtest**: perguntas, método e critérios. **[GAP]** questionário e limites validados especificamente para movimento.
- [x] **Fontes antigas, conflitos e fontes não abertas**: marcados ao longo do texto e resumidos acima.
