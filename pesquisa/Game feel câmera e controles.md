# Ajuste a resposta antes do espetáculo

**Game feel de alta qualidade vem de um método, não de uma lista de valores.** Trate cada ação como uma cadeia: input → ação reconhecida → simulação → apresentação → percepção. Ache o elo que falha e mude uma variável por vez, nesta ordem: evento correto e latência, envelope de movimento, câmera, assistências e, só então, juice. A evidência lida é forte sobre mecanismos e fraca sobre limiares: **nenhuma fonte sustenta um valor universal** de aceleração, coyote time, hit stop, deadzone, FOV ou latência segura. Três resultados mostram por quê. Super Meat Boy leva cerca de 0,516 s para acelerar e 0,016 s para parar, o que torna as razões mais informativas que os valores isolados ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)). Em estudos de mira e navegação em primeira pessoa, a piora foi aproximadamente linear desde a menor condição testada, 25 ms, sem patamar seguro visível ([Liu e Claypool 2023, seleção, E](https://web.cs.wpi.edu/~claypool/papers/3d-selection-23/paper.pdf); [Liu e Claypool 2022, navegação, E](https://web.cs.wpi.edu/~claypool/papers/nav-chi-22/paper.pdf)). Em um action RPG, amplificar todo o feedback por igual **reduziu** a competência percebida (−0,43 em escala de 7 pontos; n=678), enquanto condicioná-lo ao sucesso a **aumentou** (+0,45; n=1.699) ([Kao et al. 2024, E](https://publikationen.bibliothek.kit.edu/1000171104/152952099)). No Roblox, com corte em 30/11/2026, a base estável é Humanoid com network ownership no cliente, Input Action System (IAS) e câmera padrão ou Scriptable. Server Authority (SA) já saiu do beta como opt-in, mas depende de uma replicação ainda em beta ([Server Authority, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993); [Server Authority, DOC](https://create.roblox.com/docs/projects/server-authority)). Não foi encontrado suporte pronto a coyote time, input buffering no Humanoid, lock-on ou extensão pública da câmera padrão: tudo isso exige código próprio. **Nenhum trecho Luau deste relatório foi executado no Studio**, e esta pesquisa não fez playtests.

## Cada número é uma hipótese com contexto

Este relatório tem duas camadas. O **núcleo** (5.1 a 5.5, mais simulação e testes) vale para qualquer engine e gênero. A **camada Roblox** traduz os mesmos problemas para as APIs, os limites e o estado da plataforma na data de referência. Ela não baixa o padrão do núcleo: quando a plataforma não oferece um recurso, o texto diz isso e propõe uma alternativa testável.

Cada link traz o tipo de evidência. Uma frase sem fonte marcada como **[I]** é inferência de engenharia. **[C]** é cálculo ou simulação matemática: confirma a fórmula, não o jogo nem a sensação. Nas tabelas, a nota logo acima ou abaixo diz se a síntese inteira é inferência. Pseudocódigo e Luau são originais e ilustrativos.

| Marca | O que significa | O que não permite concluir |
|---|---|---|
| **P** | Desenvolvedor sobre o próprio trabalho, código publicado, slides ou documentação técnica, lidos diretamente | Que a solução funcione em outro jogo |
| **M** | Medição externa, com método e erro próprios | A intenção do desenvolvedor ou uma constante oficial |
| **E** | Estudo lido no texto ou nas seções relevantes; **E-resumo** é só abstract ou página do trabalho | Efeito fora da tarefa, da amostra e do hardware testados |
| **D** | Diretriz oficial ou comunitária | Prova experimental ou garantia médica |
| **S** / **O** | Fonte secundária / opinião de praticante | Consenso ou medida verificada |
| **via resumo** | Página lida por ferramenta que a resume | Citação literal confiável |
| **NA** | Página não aberta, vista só em registro ou trecho de busca | Nada além de uma pista para pesquisa |
| **DOC, ANÚNCIO, STAFF, DUMP, ESPELHO, COMUNIDADE** | Origem das fontes do Roblox, explicada no início da camada Roblox | DUMP não prova comportamento; ESPELHO não é contrato |

**Normalize antes de comparar.** Converta distâncias para alturas do personagem ou larguras do vão típico. Converta tempos para segundos e só depois para ticks. Converta janelas espaciais para tempo com `janela = distância / velocidade`. O estudo que mediu Super Meat Boy, Super Mario Bros. (SMB1) e Limbo também normaliza pela altura do personagem, para anular o zoom ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)). “N frames” só faz sentido com a taxa de simulação, e “N pixels” só com a resolução interna. Todo valor inicial do seu projeto deve ser registrado como **hipótese a testar** [I], com a escala, o tick, a câmera, o dispositivo e a tarefa em que foi escolhido.

A ordem de ajuste abaixo evita que uma camada esconda o defeito de outra. É uma síntese [I] apoiada nas fontes das próximas seções.

| Ordem | Antes de avançar, prove que | Por que vem antes |
|---|---|---|
| 1. Evento e latência | Cada press gera no máximo uma ação, e a cadeia até a tela foi medida | Curvas e efeitos não devolvem um input perdido |
| 2. Envelope de movimento | O conjunto de velocidades, alturas e distâncias alcançáveis está registrado no tick real | Câmera, fases e assistências dependem dele |
| 3. Câmera | O jogador vê o que precisa **antes** de decidir, sem clipping nem inversão de controle | Mudar a câmera muda o controle percebido |
| 4. Assistências | Cada uma corrige um erro observado e tem limite e consumo único | Ligadas cedo, escondem bugs de contato e de input |
| 5. Juice | O evento já é legível com a decoração desligada | Intensidade pode mascarar causa, atraso ou oclusão |
| 6. Conforto e acessibilidade | Cada efeito chega a zero sem apagar informação | É requisito desde o primeiro protótipo, não polimento final |

## Núcleo 5.1: o personagem se define por razões, não por velocidade máxima

### Parar, inverter e acelerar são três decisões separadas

A comparação mais útil encontrada mediu três jogos na mesma unidade, `u` = altura do personagem. Super Meat Boy e Limbo foram medidos em vídeo a 60 fps; os dados de SMB1 vêm de engenharia reversa de terceiros. Os modelos foram ajustados à mão, com erro informado, e **não são constantes oficiais nem valores para copiar** ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)).

| Medida | Super Meat Boy | SMB1 | Limbo |
|---|---:|---:|---:|
| Velocidade máxima no chão (u/s) | 18 | 6 | 0,226–2,1 |
| Tempo de aceleração (s) | 0,516 | 0,457 | 0,06–0,2 |
| Tempo de desaceleração ao soltar (s) | **0,016** | **0,457** | 0,06–0,2 |
| Skid (derrapagem) ao inverter (u) | **2,157** | 0,458 | 0,118 |
| Duração da inversão (s) | 0,782 | 0,657 | 0,23 |

Em Meat Boy, **soltar** freia quase na hora, mas **inverter** gera uma derrapagem longa. Os autores leem isso como precisão contra armadilhas e punição para quem inverte em vez de frear. Em SMB1, eles veem na derrapagem peso, personalidade e incentivo ao pulo ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)). Celeste mostra outra decisão. No código publicado (resolução lógica de 320×180 px), a corrida vai até 90 px/s com taxa de 1000 px/s², multiplicada por 0,65 no ar. Acima do limite e com input no mesmo sentido, o excesso decai a 400 px/s² em vez de ser cortado. Superfícies escorregadias reduzem a taxa no chão a 0,3 e **mantêm** a velocidade máxima ([Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs); [Thorson, Celeste and Forgiveness, P](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)). Nesse jogo, portanto, “escorregadio” quer dizer pouca autoridade, não muita velocidade.

A física correta também pode perder para a sensação. O código de Quake III traz desativada a variante que evitaria o ganho de velocidade por strafe jump, com o comentário de que ela “feels bad”. A fricção é proporcional à velocidade, com um piso de 100 unidades/s que evita uma parada sem fim ([Quake III, bg_pmove.c, P](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_pmove.c)). **As fontes discordam sobre o ar em SMB1.** Swink descreve um movimento lateral bem menos responsivo no ar ([Swink, Principles of Virtual Sensation, O](https://www.gamedeveloper.com/design/principles-of-virtual-sensation)), mas a DiGRA lista as mesmas acelerações no chão e no ar ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)). Estado, método ou percepção podem explicar a diferença; ela não foi resolvida.

Escolha o modelo pela previsibilidade que o jogo precisa. As equações abaixo são derivações padrão [C]. Use `v` para velocidade, `a` para aceleração, `d` para desaceleração e `k` para a taxa de resposta em 1/s.

| Modelo | Tempo e parada | Efeito típico [I] |
|---|---|---|
| Linear, taxa constante | `t = v/a`; parada em `v/d` segundos e `v²/(2d)` de distância | Tempo finito, fácil de prever e testar |
| Exponencial, `dv/dt = k(v_alvo − v)` | `t90 = ln(10)/k`; parada em cerca de `v/k` de distância | Arranque forte e cauda; exige limiar de parada |
| Aceleração mais drag, `dv/dt = a − kv` | `v_max = a/k` | Mexer em `a` ou `k` também muda a velocidade máxima |
| Por faixas de velocidade | Soma de `Δv/a` de cada faixa | Separa arranque de ganho final |

Canabalt usa faixas. Na versão Flash, com visão de 480×160 px, a aceleração cai de 50 para 30, 20 e 10 px/s² (o texto escreve “pps”; a leitura como px/s² é [I]). O máximo de 800 px/s foi conciliado com a largura da tela, que dá **0,6 s de visão à frente**. O autor diz que chegou a isso por tentativa, e não por cálculo prévio ([Saltsman, Tuning Canabalt, P](https://www.gamedeveloper.com/design/tuning-canabalt)). Velocidade, câmera e fase formam um só ajuste. Swink chega à mesma ideia: espaço apertado demais faz o controle parecer desajeitado, e espaço demais esvazia a tunagem ([Swink, The Secret Ingredient, O](https://www.gamedeveloper.com/design/game-feel-the-secret-ingredient)).

**Dobrar `v_max` com as mesmas taxas dobra os tempos e quadruplica a distância de parada [C].** Por isso, “deixar mais rápido” costuma tornar o jogo escorregadio. Para preservar tempos, escale `a` e `d` com `v`. Para preservar distâncias de parada, escale com `v²`. Mudando só essa escala, não dá para preservar os dois. A inversão linear dura `v/a_inv + v/a`, com derrapagem ideal de `v²/(2·a_inv)`. Com os dados da DiGRA, essa conta dá 0,771 s para Meat Boy (medido: 0,782), mas superestima as derrapagens. Serve para diagnosticar, não para substituir a medição [C].

| Razão a registrar em cada build [I] | O que ela revela |
|---|---|
| `t_parar / t_acelerar` | Inércia ao soltar, separada de demora no arranque |
| `distância_de_parada / largura_da_plataforma` | Risco real de escorregar e cair |
| `t_inverter / t_parar` | Se vale soltar antes de inverter |
| `Δx` aéreo em um pulo: `½·a_ar·T²` a partir do repouso, sem atingir o limite de velocidade | Controle aéreo real; o mesmo multiplicador rende muito mais em pulo longo |
| `distância_visível / v_max` | Tempo para ler o que vem à frente |
| Raio de curva, `r = v/ω`, e tempo para virar 45°, 90° e 180° | Se corpo e trajetória viram juntos |
| `t_primeira_resposta / duração_da_ação` | Latência alta vira atraso, não peso |

Turn rate (velocidade de giro) merece ajuste próprio. Um erro comum é deixar a rotação rápida demais: o corpo gira de modo irreal sem ganhar controle de posição ([Holden, Code vs Data Driven Displacement, O técnica](https://theorangeduck.com/page/code-vs-data-driven-displacement)). Ajuste separadamente a direção do movimento, a orientação do corpo e o olhar. Em diagonais, limite o vetor de input a módulo 1 **sem** normalizar valores menores. Sem o limite, a diagonal digital fica √2 vez mais rápida; se sempre normalizar, o stick perde a faixa analógica [C].

```text
alvo = limitar_modulo(input, 1) * v_max
se |alvo| ≈ 0:              taxa = desaceleracao
senão se v aponta contra:   taxa = inversao          // em 2D livre ou 3D, use transição contínua
senão se |v| > |alvo|:      taxa = retorno_do_excesso // preserva dash e plataforma sem somar para sempre
senão:                      taxa = aceleracao
se no_ar: taxa *= autoridade_aerea                    // pode variar por taxa
v = mover_ate(v, alvo, taxa * dt)
```

As palavras dos jogadores não identificam a causa. Não foi encontrado estudo controlado que ligue faixas de tempo a essas sensações. O mapa abaixo é ponto de partida para investigar [I].

| Sensação | Assinatura provável | Quando funciona | Quando falha |
|---|---|---|---|
| **Snappy** | Reação cedo, parada e inversão curtas | O resultado fica perto da intenção | Com câmera presa ao corpo ou stick analógico, fica brusco e os pés deslizam |
| **Heavy** | Primeira resposta rápida; mudança de momento e recuperação mais caras | A massa aparece no compromisso | Se o custo vem antes da reação, parece input lag |
| **Floaty** | Muito tempo no ar, pouca mudança perto do ápice, pouso fraco | Float com bom controle aéreo pode ser intencional | O jogador fica sem apoio e sem ação por muito tempo |
| **Slippery** | Parada longa para a plataforma, inversão lenta | Gelo, corrida e momentum legíveis | A posição final fica imprevisível |

### O pulo começa pela altura, pelo tempo e pela distância

Escolha a altura `h`, o tempo até o ápice `t_up` e a distância. **Derive** daí a velocidade inicial `v0` e o módulo da gravidade `g` ([Pittman, Building a Better Jump, GDC 2016, P](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Pittman_Kyle_BuildingABetterJump.pdf)). As fórmulas supõem um projétil simples, sem arrasto e com aceleração constante em cada trecho.

```text
g = 2h / t_up²          v0 = 2h / t_up
com vx constante e distância x_up até o ápice:  t_up = x_up / vx
                                                g = 2h·vx² / x_up²   v0 = 2h·vx / x_up
```

Toda mudança de fase altera a métrica do level. As extensões abaixo são deduções originais [C]. Foram conferidos numericamente só a gravidade assimétrica, o hang e o corte; o restante vem por álgebra direta.

| Recurso | Relação | Consequência que costuma passar despercebida |
|---|---|---|
| Queda mais pesada, `g_down = k·g_up` | `t_down = t_up/√k` | Com `k = 2`, a altura não muda, mas tempo e alcance caem **14,6%**, e o impacto fica mais rápido |
| Pouso a `Δy` da origem | `T = t_up + √(2(h − Δy)/g_down)` | Vale para alvos mais altos ou mais baixos, antes da velocidade terminal |
| Velocidade terminal `v_T` | Atingida após cair `v_T²/(2·g_down)` | Limita o impacto, mas alonga quedas altas; se só aparece em vãos raros, surpreende |
| Apex hang, gravidade `m·g` (0<m<1) quando `abs(vy) < v_a` | Ganho de altura: `v_a²/(2g)·(1/m − 1)`; tempo extra: `2·v_a/g·(1/m − 1)` | **Hang também sobe mais.** Recalcule `v0` ou `g`; um passo grande pode saltar a faixa inteira |

Celeste e Psychonauts 2 resolvem isso de formas opostas, e as duas funcionaram em jogos lançados. Celeste tem a mesma gravidade básica de 900 px/s² na subida e na queda. Ela cai à metade quando `|vy| < 40` px/s e o botão está pressionado (ou há auto-jump). O impulso é de 105 px/s, sustentado por até 0,2 s; a queda normal é limitada a 160 px/s, ou até 240 px/s segurando para baixo ([Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)). Thorson explica que o hang dá tempo para ajustar o pouso ([Thorson, Celeste and Forgiveness, P](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)). **Dobrar a gravidade na queda, portanto, não é requisito.** Psychonauts 2 divide o pulo em Launch, dois trechos de Float e Fall, com multiplicadores de gravidade de 1,45, 0,26 e 1,50. As velocidades são dadas em cm/s, para um personagem de cerca de 125 cm. O texto não informa a gravidade de base, então não dá para reconstruir o arco. A equipe queria subida rápida, flutuação útil e queda firme, e usou cerca de 80 jump assets, arcos de debug e uma simulação fora do personagem real ([Double Fine, Designing Raz's Jump, P](https://www.doublefine.com/news/devin-article-raz-jump)).

A altura variável tem quatro famílias, e elas não são equivalentes. A aplicação prática abaixo é [I]; as equações são [C].

| Família | Altura resultante | Decisão de feel |
|---|---|---|
| Cortar a velocidade ao soltar, `vy ← c·vy` | `y_c + (c·v_c)²/(2g)` | Resposta direta. Aplique **uma vez**, só na subida; repetir por tick cria dependência de FPS |
| Aumentar a gravidade ao soltar, `m_r·g` | `y_c + v_c²/(2·m_r·g)` | Arco mais suave, menos resposta ao soltar |
| Sustentar a velocidade por `T_h` | `v0·T_h + v0²/(2g)` | O hold muda a altura diretamente; a fórmula do pulo simples não vale |
| Reduzir a força ou a gravidade enquanto segura | Integre cada fase | Mais controle, mais fases para testar |

Aqui, `y_c` e `v_c` são altura e velocidade no corte. Para garantir a altura mínima `h_min`, limite a velocidade de corte a `√(2g(h_min − y_c))` quando `y_c < h_min`. Se a altura já passou, só um corte mais cedo resolve. Super Meat Boy zera a velocidade vertical ao soltar, com hold mínimo de 0,1 s; as alturas medidas vão de 2,211 a 5,554 u. SMB1 combina gravidade de 75 u/s² com força para cima de 60 u/s² enquanto o botão é mantido e `vy > 8` u/s ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771); [Pichlmair e Johansen, survey 2020, E](https://arxiv.org/pdf/2011.09201)). Em Canabalt, a velocidade vertical fica em 300 px/s por até 0,35 s, conforme a velocidade de corrida, e em 200 px/s nos primeiros 0,08 s, para permitir pulos curtos ([Saltsman, Tuning Canabalt, P](https://www.gamedeveloper.com/design/tuning-canabalt)). **Também não há uma duração ideal confirmada.** Daniels sugere 0,70–0,80 s, com cronometragem manual e margem de erro admitida ([Daniels, Game Feel Part 2, O](https://derek-daniels.squarespace.com/blog/2013/2/23/game-feel-part-2)). Os pulos máximos medidos pela DiGRA duram de 0,85 a 1,05 s ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)). Os métodos não são equivalentes.

Construa o pulo nesta sequência [I]: fixe os obstáculos e o vão normal, derive `g` e `v0` e simule **no tick real**. Depois acrescente corrida, hold, hang, queda e controle aéreo, **um por vez**. A cada mudança, refaça o mapa dos pontos alcançáveis. Congele as métricas com versão e deixe margem para latência, câmera e habilidade. Não faça um vão que só possa ser vencido com coyote time. A Double Fine definiu cedo as métricas de altura e alcance, e mudá-las depois exigia cuidado com os layouts prontos ([Double Fine, Designing Raz's Jump, P](https://www.doublefine.com/news/devin-article-raz-jump)). Em Canabalt, o vão máximo equivale a cerca de 2/3 da velocidade horizontal, para que uma batida numa caixa quase sempre ainda permita o pulo ([Saltsman, Tuning Canabalt, P](https://www.gamedeveloper.com/design/tuning-canabalt)). São exemplos de **métrica de level derivada do movimento**, não proporções a copiar.

### Pulo duplo, wall jump e dash precisam dizer o que acontece com o momento

O **pulo duplo** pode substituir ou somar velocidade [C]. Substituir por `v2` dá ganho de `v2²/(2g)` mesmo em queda, mas apaga a subida; usar `max(vy, v2)` evita que um segundo pulo mais fraco reduza a altura. Somar `Δv` faz o timing pesar muito. Action Henk mostra esse risco nas rampas: somar impulso quando a velocidade vertical já era alta aumentava demais a altura. O jogo aplica metade do impulso na hora e o resto ao longo de 0,2 s enquanto o botão é mantido; a equipe reduziu o excesso com uma queda quadrática da força, sem remover a técnica ([RageSquid, pulo de Action Henk, P](https://www.gamedeveloper.com/design/game-design-deep-dive-i-action-henk-s-i-jump-physics)). Defina se gravidade, hold e corte recomeçam, se é preciso soltar o botão entre pulos e qual carga se gasta ao sair andando da borda [I]. Se a autoridade aérea for baixa, ofereça outra recuperação. Em Plague of Shadows, o burst quase não aceita correção, mas arremessar bombas reduz a velocidade no ar ([Yacht Club Games, mobilidade de Plague of Shadows, P](https://www.gamedeveloper.com/design/shovel-knight-plague-of-shadows-mobility-design)).

O **wall jump** combina três controles: janela de contato, vetor de saída e autoridade depois da saída. Celeste usa 130 px/s na horizontal e 105 px/s na vertical e, se houver input, força o movimento para fora por 0,16 s. O wall slide começa em 20 px/s e se aproxima de 160 px/s em 1,2 s ([Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)). Em Super Meat Boy, segundo um relato de Refenes **citado pela DiGRA** (a entrevista original não foi aberta), a saída da parede foi atrasada em cerca de 1/20 s quando o jogador empurra para fora, depois que a equipe viu wall jumps falhando ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)). Em Titanfall, os jogadores desconfiavam do wall-run e pulavam cedo demais; a equipe inclinou a câmera **antes** do contato e ensinou a mecânica pelo level ([Respawn sobre os controles de Titanfall, P](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right)). Um lockout impede que o input contra a parede cancele o salto, mas rouba controle. Devolva a autoridade aos poucos e teste se dá para subir sem limite voltando à mesma parede [I].

No **dash**, defina a direção e quando ela trava, gravidade, velocidade de entrada e saída, colisão, invencibilidade, cargas, cooldown, cancels e recarga. Celeste usa 240 px/s por 0,15 s, com freeze de 0,05 s no começo e saída de 160 px/s nos dashes horizontais e para cima. Uma velocidade horizontal maior no mesmo sentido é preservada, e a direção é lida **depois** de uma espera na rotina ([Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)). A distância nominal é 36 px [C], mas o deslocamento percebido vai até a volta do controle normal. Use colisão contínua: em um tick, o dash pode andar mais que a espessura de uma parede [I].

### Rampas, degraus e plataformas exigem regras visíveis no debug

Em **rampas**, manter a velocidade ao longo da superfície reduz a projeção horizontal. Manter a velocidade horizontal aumenta a da superfície em `1/cosθ` [C]. As duas regras são válidas. Um pulo no eixo vertical do mundo mantém a altura; um pulo pela normal transfere momentum. Suspenda o ground snap durante decolagens intencionais [I]. Quake III aceita como chão normais com `z ≥ 0,7`, cerca de 45,6° de inclinação [C], e considera fora do chão quem se afasta a mais de 10 unidades/s ao subir ([Quake III, bg_local.h, P](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_local.h); [Quake III, bg_pmove.c, P](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_pmove.c)). Em tiles, se a gravidade não acompanhar a descida da rampa, o personagem quica; certos tiles sólidos vizinhos também precisam ser ignorados nas junções ([Monteiro, guia de platformers 2D, O técnica](http://higherorderfun.com/blog/2012/05/20/the-guide-to-implementing-2d-platformers/)).

Para **degraus**, Quake III tenta deslizar, testa o espaço acima, repete o movimento mais alto e empurra para baixo. O limite é de 18 unidades, e em geral não há subida com velocidade vertical positiva, salvo se houver chão caminhável logo abaixo ([Quake III, bg_slidemove.c, P](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_slidemove.c); [Quake III, bg_local.h, P](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_local.h)). Separe colisão de apresentação: a cápsula sobe de uma vez, enquanto malha e câmera suavizam a mudança [I]. Teste teto baixo, quina diagonal, rampa com degrau e degrau móvel. Um step-up aceito no ar pode virar uma ajuda de borda acidental. Em **plataformas one-way**, não basta checar a queda: o corpo precisa ter estado **inteiro acima** delas antes do movimento ([Monteiro, guia de platformers 2D, O técnica](http://higherorderfun.com/blog/2012/05/20/the-guide-to-implementing-2d-platformers/)).

Em **plataformas móveis**, atualize a plataforma antes do personagem e defina quem a move. Na arquitetura usada em Celeste e TowerFall, a lista de passageiros é feita **antes** do movimento e a colisão da plataforma é desativada durante a resolução. Uma sobreposição empurra só a diferença, e os demais passageiros recebem o deslocamento inteiro; **empurrar tem prioridade sobre carregar** ([Thorson, física de Celeste e TowerFall, P](https://maddymakesgames.com/articles/celeste_and_towerfall_physics/index.html)). O pulo de Celeste herda até 250 px/s na horizontal e 130 px/s para cima, mas nunca velocidade para baixo; o impulso também fica guardado por alguns frames depois que a plataforma para ([Thorson, Celeste and Forgiveness, P](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html); [Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)). Use a velocidade **no ponto de contato**, incluindo rotação, e escolha se a saída herda tudo, parte ou nada. Não some o deslocamento e a velocidade da plataforma no mesmo intervalo: o efeito dobra [I].

### O peso vem depois da primeira resposta

Cooper resume a troca: pouca antecipação tira peso; demais tira a sensação de controle. O **follow-through** costuma ter mais liberdade. Marque o frame em que o controle volta antes do fim do clipe: sem novo input, a animação termina; com input, ela pode ser interrompida. **Um timing longo de inimigo serve de telegraph e não deve ser copiado para o jogador** ([Cooper, 12 princípios de animação em jogos, O](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games)). West mostra o custo: adiar alguns frames o impulso do pulo pode parecer melhor e ser pior de controlar. Aplique-o no primeiro frame e evite que eventos de animação processados depois da lógica acrescentem outro atraso ([West, Programming Responsiveness, P](https://www.gamedeveloper.com/programming/programming-responsiveness)). Na mesma build de Heavenly Sword, atacar levou 7/60 s e virar, 18/60 s. São medições antigas, em um hardware específico, mas provam por que **cada ação precisa da própria medição** ([West, Measuring Responsiveness, 2008, M](https://www.gamedeveloper.com/design/measuring-responsiveness-in-video-games)).

| Fase da ação [I] | Como comunica peso | Custo para o controle |
|---|---|---|
| Antes do efeito | Agachar, recuar, carregar | **Alto** se bloqueia o efeito ou o cancel |
| Durante | Trajetória, velocidade, autoridade e arcos | Médio: muda alcance e previsão |
| Contato | Compressão, som, háptica, efeito e leve reação da câmera | Baixo se não trava input nem esconde perigo |
| Depois | Follow-through, recuperação e inércia | Ajustável com cancel ou buffer |

Meça quatro tempos por ação [I]: input → primeira pista, input → primeiro deslocamento, input → efeito de gameplay e fim do efeito → controle devolvido. Uma ação pode ser ótima em três e falhar no quarto. Williams, sobre God of War, diferencia **partial cancel**, válido em janelas específicas, de **complete cancel**, válido sempre. Ele prefere um buffer que aceite trocar o comando antes da execução. God of War II tinha cerca de 4.000 branches de cancel, e os especiais L1 fortes prendiam o jogador até depois do hit. Ele descreve Ninja Gaiden sem cancels antes do hit, como exigência de compromisso ([Williams, Combat Canceled, O de dev](https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design)). É uma diferença de **design**, não uma hierarquia entre jogos.

Código e root motion resolvem problemas diferentes. Mover o personagem por código dá controle direto, mas permite foot sliding. Seguir o clipe reduz o deslizamento e transmite peso, mas fica lento se os dados forem lentos. Uma solução mista deixa simulação e animação se moverem e corrige a diferença até um desvio máximo, com ajustes separados de posição e rotação; pode haver desvio da colisão ou sensação de arrasto ([Holden, Code vs Data Driven Displacement, O técnica](https://theorangeduck.com/page/code-vs-data-driven-displacement)). **Motion warping** restringe correções a trechos próprios do clipe ([Signals and Light, motion warping, O técnica](https://signalsandlight.substack.com/p/how-does-enemy-ranged-and-melee-combat)). The Last of Us Part II usa condições de alcance, orientação e caminho livre e marca hits, rastreamento e invencibilidade na timeline, segundo a cobertura da palestra ([Cobertura da palestra de TLOU2, GDC 2021, S](https://www.gamedeveloper.com/design/how-naughty-dog-defined-melee-attacks-and-behaviors-in-i-the-last-of-us-part-ii-i-)). Escolha um **dono do movimento por fase** e troque esse dono uma vez por tick, com velocidade de saída definida. Nos dados, marque o frame do efeito, o primeiro cancel, a trava de direção, a janela de warping e o fim real. Se um ataque for interrompido, não repita custo, impulso, som ou hit [I].

Câmera, som e contato ajudam sem mudar a trajetória. Em Titanfall, uma mola de câmera proporcional à queda tornou o pouso mais real **sem alterar o movimento**. A mesma equipe alerta que balançar a câmera com a mira fixa no centro incomodou parte dos jogadores ([Respawn sobre os controles de Titanfall, P](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right)). Celeste muda escala, som, vibração e partículas com a queda ([Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)), e Psychonauts 2 varia som e poeira pelas fases e superfícies ([Double Fine, Designing Raz's Jump, P](https://www.doublefine.com/news/devin-article-raz-jump)). O som do contato não deve prometer um resultado que ainda pode ser cancelado [I]. Um registro **não lido no texto completo** sugere que o controlador menos responsivo piorou desempenho e controle percebido, enquanto a naturalidade só pesou para quem apenas assistia ([Normoyle e Jörg, registro, E-resumo](https://zendy.io/title/10.1002/cav.1731)). Trate isso como motivo para julgar resposta com alguém **jogando**, não vendo vídeo [I].

### O gênero define o risco; o dispositivo define a precisão

A tabela é síntese [I], salvo os casos citados depois. A fantasia e o desafio do projeto vêm antes da etiqueta de gênero.

| Contexto | Prioridade de personagem | Assistência a testar | Erro comum |
|---|---|---|---|
| Platformer de precisão | Parada, reversão e pulo reproduzíveis | Coyote, buffer e cantos pequenos | Tornar a ajuda obrigatória ou tratar inércia como defeito |
| Ação e combate | Evasão, efeito, recuperação e cancels legíveis | Buffer por ação, direção e lunge limitado | Fila longa, alvo errado, alcance escondido |
| Shooter | Movimento compatível com a mira e câmera estável | Traversal; mira por dispositivo | Enjoo, injustiça em PvP, parallax de mira |
| Horror | Custo e restrição com input confiável | Perdão discreto em portas e interação | Criar vulnerabilidade com atraso ou câmera ruim |
| Corrida e veículo | Aderência, raio por velocidade, slip e recuperação | Estabilidade e direção ajustáveis | Um único “fator de drift” misturar as causas |
| Top-down | Diagonais justas; movimento e mira separados | Alinhamento de quina e direção guardada | Deslizar para o perigo |
| Plataforma 3D | Leitura de profundidade e pulos parado e correndo | Pista de pouso, coyote e borda explícita | Alvo errado, eixos que mudam com a câmera |

Dead Space começou com movimento restrito. Depois de testes com jogadores, a equipe aumentou a velocidade de giro e corrida porque situação e ritmo bastavam para o medo ([Bagwell sobre Dead Space 2, P](https://www.gamedeveloper.com/design/-i-dead-space-2-i-s-bagwell-on-disempowerment-engineering-fear)). Outro autor defende que o combate desajeitado ajuda Silent Hill 4, embora não o considere muito bom ([Artigo sobre Silent Hill 4, O](https://www.gamedeveloper.com/design/the-scary-secrets-of-horror-design-from-silent-hill-4-the-room)). As duas leituras podem coexistir: **vulnerabilidade não exige input ruim** [I]. Em veículos arcade, controlar a curva diretamente pode evitar a sensação de deslizar sempre. O exemplo de 10° de direção em baixa velocidade e 2° em alta é didático e não vem de jogo lançado ([Guia de jogos de corrida, O técnica](https://www.gamedeveloper.com/design/implementing-racing-games-an-intro-to-different-approaches-and-their-game-design-trade-offs)). A Criterion descreve a boa condução como base física, ajustes, **câmera e assistências** ([Criterion, Vehicle Feel Masterclass, P, só resumo](https://gdcvault.com/play/1025383/Vehicle-Feel-Masterclass-Balancing-Arcade)). Super Meat Boy 3D usa oito direções, levels em ângulos de 45° e um marcador com linha até o chão para ajudar com a profundidade. É a escolha de um jogo de precisão, não regra para exploração 3D ([PlayStation Blog, Super Meat Boy 3D, P](https://blog.playstation.com/?p=417022)).

## Núcleo 5.2: a câmera mostra a decisão sem roubar o controle

### Escolha a câmera pelo que precisa ser visto antes da ação

A câmera apresenta o mundo, dá a referência que transforma input em movimento e arbitra pedidos concorrentes. Prototipe-a antes de fechar ambiente e arte ([Haigh-Hutchinson, GDC 2005, P](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)). Nesky separa câmera fixa distante, primeira pessoa e terceira pessoa dinâmica, e recomenda as opções simples para prazos curtos. A terceira pessoa dinâmica herda problemas das outras duas ([Nesky, GDC 2014, parte 1 (tradução), S](https://habr.com/en/articles/272401/)). Cada vista esconde uma dimensão: primeira pessoa dificulta julgar distância; isométrica, altura; lateral, profundidade ([The Curse of the Camera, O de dev](https://gamedeveloper.com/design/the-curse-of-the-camera)). Em terceira pessoa, ver os pés ajuda nos saltos, mas isso pesa menos se o salto for automatizado ([Haigh-Hutchinson, GDC 2005, P](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)).

Não há vencedor geral. Com 40 jogadores de Skyrim e 15 min de jogo, a imersão (IEQ) foi maior em primeira pessoa (t(38)=2,57; p=0,014). Isso não mostra superioridade em desempenho, sessões longas ou outros gêneros ([Denisova e Cairns, CHI 2015, E](https://www-users.york.ac.uk/~pc530/pubs/Denisova_CHI2015.pdf)). A escolha também altera o espaço e a produção. Devs relatam que câmera e cápsulas de colisão ajudam a explicar portas e interiores maiores que os reais ([GamesRadar, portas grandes, S](https://www.gamesradar.com/why-are-the-doors-so-big-in-video-games-some-developers-explain)). No pipeline de split-screen da Hazelight, o mundo é renderizado duas vezes, e sobra menos espaço para esconder foot sliding fora do enquadramento ([80 Level, Hazelight, P](https://80.lv/articles/the-making-of-split-fiction-behind-the-scenes-of-character-design-animation)).

| Câmera [I] | Boa opção quando | Exige de level, combate e UI | Principal risco |
|---|---|---|---|
| 1ª pessoa | Mira e interação próximas | Landmarks, avisos laterais, corpo visível aos outros | Near plane, consciência lateral, conforto |
| 3ª pessoa orbital | Corpo, traversal e melee | Folga para pivot e recuo; ameaças fora da tela | Colisão, oclusão e autocâmera |
| Over-the-shoulder | Mira com personagem visível | Cobertura dos dois lados, retículo e cano coerentes | Parallax e informação por trás da cobertura |
| Lateral | Saltos e timing em um plano | Espaço à frente; profundidade simples | Reversão e perigo fora da tela |
| Top-down | Rotas e ameaças ao redor | Teto removível e leitura por cima | Altura ambígua |
| Isométrica ou oblíqua | Espaço tático com volume | Células, outlines e alturas legíveis | Oclusão e seleção ambígua |
| Fixa ou rail | Composição, puzzle, horror, rota autoral | Entradas, saídas e retorno testados | Troca de referência do input |
| Grupo ou split | Multiplayer local | Regra para separação e legibilidade por viewport | Um jogador encolhido, favorecido ou fora da tela |

Liste cada decisão do jogador e o que ele precisa enxergar **antes** dela. Prototipe o pior caso de velocidade, altura, canto e inimigos, e compare duas câmeras simples. Só acrescente comportamento para corrigir uma falha vista. A prioridade geral é segurança visual e intenção explícita, informação para agir, alvo secundário, composição e efeito [I]. Se a rotação pedida levar a uma parede, preserve a rotação e ajuste a posição.

### FOV, view model e efeitos da primeira pessoa pedem controles separados

Guarde sempre o **eixo do FOV**. Com `a = largura/altura` e ângulos em radianos, `h = 2·atan(a·tan(v/2))` e `v = 2·atan(tan(h/2)/a)`. A conversão não é regra de três. Mantendo `v=58,7°`, o FOV horizontal é de 73,7° em 4:3, 90,0° em 16:9 e 105,4° em proporção 2,333 [C]. Use a proporção real de cada viewport. Em split-screen e ultrawide, isso também afeta a informação disponível e o equilíbrio em PvP.

**As fontes discordam sobre o FOV confortável.** A GAG cita cerca de 60° para TV e 90° para monitor, sem informar o eixo nem um experimento ([GAG, FOV padrão, D](https://gameaccessibilityguidelines.com/if-the-game-uses-field-of-view-3d-engine-only-set-an-appropriate-default-for-the-expected-viewing-environment/)), e pede ajuste pelo jogador ([GAG, FOV ajustável, D](https://gameaccessibilityguidelines.com/if-the-game-uses-field-of-view-3d-engine-only-allow-a-means-for-it-to-be-adjusted/)). Um exemplo do XAG associa FOV menor a menos enjoo ([XAG 117, D](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117)). Nesky alerta para o FOV pequeno, que amplia o movimento na tela ([Nesky, GDC 2014, parte 2 (tradução), S](https://habr.com/en/articles/272825/)). Haigh-Hutchinson, em 2005, associava cerca de 90° à distorção, sem experimento ([Haigh-Hutchinson, GDC 2005, P](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)). A geometria ajuda a entender parte disso: a 180°/s, a imagem cruza 18 telas/s com 10° horizontais e 3 com 60°. Na **translação**, porém, o FOV alto pode aumentar o fluxo óptico ([de Vries et al., VIMS 2007, E](https://www.ieda.ust.hk/dfaculty/so/pdf/Pages89-95-VIMS2007.pdf)). Ofereça ajuste nos dois sentidos, com prévia, eixo e efeito em ADS, sprint e veículos. O FOV geométrico de uma tela plana, `2·atan(largura física/(2·distância))`, descreve a instalação e não prescreve o FOV do jogo [C].

Separe a câmera da cabeça animada, sobretudo na vertical, para não transmitir cada degrau ([Haigh-Hutchinson, GDC 2005, P](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)). Prender a câmera ao osso é mais realista, mas traz bob e respiração ([Martel, Game AI Pro, cap. 47, P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)). Um view model pode ter FOV e escala próprios. A implementação documentada na Unreal encolhe e deforma a geometria vista pelo dono; sombras, reflexos e outros jogadores usam a representação do mundo ([Epic, First Person Rendering, P](https://dev.epicgames.com/documentation/en-us/unreal-engine/first-person-rendering)). Para imitar um FOV `fv` dentro de uma projeção `fw` no mesmo eixo, escale `x,y` no espaço da câmera por `tan(fw/2)/tan(fv/2)` e preserve `z` [C]. Traçantes e flashes precisam da mesma transformação visual, sem mudar a origem lógica do tiro [I].

Use esta ordem: controle de yaw e pitch, posição estabilizada da cabeça, recoil de gameplay e efeitos cosméticos. Bob deve seguir distância ou contato dos pés e chegar a zero parado, no ar e ao mirar; a fase por tempo cria passos no lugar. Sway mecânico mostra a direção real do tiro; sway cosmético não a altera. No pouso, capture a velocidade normal **antes** de a física zerá-la, filtre degraus, limite e deixe expirar o efeito. Comece pela arma, pelo corpo e pelo som; a queda da câmera é opcional [I]. GAG e XAG pedem opções para bob, sway, shake e blur; a GAG inclui mouse smoothing ([GAG, comando e câmera, D](https://gameaccessibilityguidelines.com/avoid-or-provide-option-to-disable-any-difference-between-controller-movement-and-camera-movement/); [XAG 117, D](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117)).

### A terceira pessoa precisa de rig estável e prioridade manual

Represente a órbita com yaw, pitch, distância, offsets e FOV em torno de um pivot estável. Cada grau de liberdade deve ter **um dono**, com prioridade para o jogador ([Nesky, GDC 2014, parte 1 (tradução), S](https://habr.com/en/articles/272401/)). Um exemplo documentado separa yaw na origem, pitch no ombro e altura na mão. Seus offsets e distâncias pertencem à demonstração e não servem de default ([Cinemachine 3.1, Third Person Follow, P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineThirdPersonFollow.html)). Para evitar que a câmera baixa atinja o chão ao olhar para cima, aproxime-a pelo pitch; ao olhar para baixo, ela pode recuar ([Nesky, GDC 2014, parte 1 (tradução), S](https://habr.com/en/articles/272401/)). Guarde distância e FOV juntos: perto do eixo óptico, o tamanho na tela é proporcional a `1/(distância·tan(v/2))` [C]. Desacelere antes do limite de pitch ([Nesky, GDC 2014, parte 2 (tradução), S](https://habr.com/en/articles/272825/)).

No **seguimento**, use a velocidade efetiva, não só a inclinação do stick: correr contra uma parede não deve fazer a câmera olhar para ela ([Nesky, GDC 2014, parte 1 (tradução), S](https://habr.com/en/articles/272401/)). Depois do input manual, espere antes de ajudar e não repita dicas já cumpridas ([Nesky, GDC 2014, parte 2 (tradução), S](https://habr.com/en/articles/272825/)). Separe espera e duração de recentralização ([Cinemachine 3.1, Orbital Follow, P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineOrbitalFollow.html)). Uncharted 3 permitia giro automático na travessia, mas **nunca no combate**, para preservar a mira ([Gregory e McIntosh, câmeras de Uncharted 3, P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf)). Um resumo automático da palestra de God of War (2018), que não foi aberta, relata assistência em strafe e ataques ([Resumo automático da palestra de Sheth, 2019, S](https://videohighlight.com/v/hE5tWF-Ou2k)). A diferença vem da tarefa, não de um erro universal. Se andar para trás significa andar rumo à câmera, reduza o recenter nessa direção: ele pode transformar a reta em círculo [I].

```text
se input de olhar:
    aplicar delta do mouse, ou velocidade do stick × dt
    cancelar ou reduzir a assistência e reiniciar a espera
senão se a regra permite, a espera terminou e o personagem anda:
    mover yaw ao rumo efetivo, pelo menor arco, com limites de velocidade e aceleração
limitar pitch com desaceleração
```

Mouse entrega deslocamento e **não** recebe outro `dt`; stick comanda velocidade e recebe `dt` uma vez [C]. No sprint, reserve tela na direção do movimento antes de mexer na distância ou no FOV. Não afaste em um corredor apertado nem quando o inimigo já está pequeno. Separe exploração, melee, lock-on e ADS, com um dono e uma saída para cada um. Em lugares apertados, reduza ombro e distância, teste o outro lado com histerese e, se o corpo cobrir a cena, use fade parcial ou câmera autoral. Não troque o ombro sozinho durante ADS, salvo emergência bem sinalizada [I].

O retículo no ombro tem **parallax**. Se câmera e arma fossem paralelas, o tiro passaria ao lado. Para eixos quase paralelos com separação lateral `s` e convergência em `D`, o erro na distância `d` é `s·|1−d/D|`. Com `s=0,5 m` e `D=50 m`, chega a 0,45 m em um alvo a 5 m [C]. Procure o alvo pela câmera e confira o caminho desde o personagem ([Cinemachine 3.1, Third Person Aim, P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineThirdPersonAim.html)). Monday Night Combat separava **mão → cano**, **câmera → mundo** e **cano → alvo**; mover o retículo para o impacto real confundia os jogadores. Limitar o último teste a cerca de 7 m evitava bloqueios injustos naquele jogo, mas não é solução universal nem uma regra segura para PvP ([Forrest Smith, Monday Night Combat, P](https://www.forrestthewoods.com/blog/adventures_with_guns_in_a_third_person_shooter/)).

```text
inicio = posição da câmera projetada até, no mínimo, o plano do personagem
desejado = primeiro alvo válido visto pela câmera, ou o fim do alcance
se personagem → cano está bloqueado: política de cano bloqueado + aviso visível
senão se desejado está atrás ou fora do cone do cano: política próxima; nunca vire o tiro para trás
senão: testar cano → desejado conforme a regra da arma
```

Começar depois do plano do personagem evita acertar algo **atrás** dele, mas pode pular um alvo próximo em ângulos extremos; teste isso à parte. Projéteis lentos exigem trajetória e colisão próprias. Se a cobertura bloquear o cano, mantenha estável o retículo principal e mostre outro marcador no obstáculo. A autoridade valida origem, direção, tempo e obstrução; nunca aceita só o ponto informado pelo cliente [I].

### Câmeras laterais, de cima, isométricas e de grupo filtram movimento

A taxonomia de Keren descreve jogos de terceiros; só o relato de Mushroom 11 é primário ([Keren, Scroll Back, P/S](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers)). Não adote como padrão exemplos como o foco deslocado em cerca de 25% da tela em Defender.

| Técnica de seguimento | Melhor uso | Custo |
|---|---|---|
| Position lock | Resposta direta e espaço igual dos dois lados | Transmite saltos e ruído |
| Camera window ou dead zone | Movimento pequeno sem arrasto | O alvo pode ficar na borda; a entrada em movimento pode dar tranco |
| Platform snapping | Ajusta a altura no pouso | Falha em voo, queda longa ou sem pouso |
| Forward focus fixo, duplo ou projetado | Mostra espaço à frente | Ruído, reversões e previsão ruim de saltos |
| Região, cue ou atrator | Puzzle e objetivo autoral | Limites ambíguos disputam a câmera |
| Rail | Rota e composição previsíveis | Precisa funcionar em ida, volta e exploração |
| Média mais zoom | Manter um grupo em quadro | Pode encolher alguém ou favorecer um jogador |

Um look-ahead pela velocidade amplifica o ruído; mais smoothing atrasa a previsão ([Cinemachine 3.1, Position Composer, P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachinePositionComposer.html)). Prefira intenção filtrada, com magnitude limitada e histerese ao inverter. Na dead zone, corrija só o excesso: `fora = sinal(e)·max(|e|−z,0)`, mantendo um hard limit. Platform snapping precisa seguir imediatamente uma queda longa, plataforma ou elevador. Nos limites do mapa, se a região for menor que a tela, **centralize** em vez de usar um clamp impossível [I]. Vale combinar look-ahead, soft zone e cue, desde que uma camada controle cada eixo.

Em vista **top-down ou isométrica**, um outline localiza a unidade, mas nem sempre mostra altura ou espaço andável ([The Curse of the Camera, O de dev](https://gamedeveloper.com/design/the-curse-of-the-camera)). O experimento inicial de Hellenica agrupa tiles e esconde só a geometria que cobre personagens ou áreas interativas; o custo cresce com o número de grupos, e não houve medição ([Dragonloft, oclusão em Hellenica, P](https://thedragonloft.blogspot.com/2014/04/an-experiment-in-dealing-with-occlusion.html)). Em outro protótipo, abrir um círculo completo na parede tornou difícil entender onde ela estava ([Devlog Slippery time evades me, P](https://gamedeveloper.com/design/slippery-time-evades-me)). Preserve parte da silhueta. Em ortografia inclinada, com pitch `p` abaixo do horizonte, distâncias no chão na direção vertical da tela são multiplicadas por `sin(p)` e alturas por `cos(p)`. A isométrica verdadeira usa cerca de 35,264°; a grade 2:1 com yaw de 45° usa 30° e é dimétrica [C]. Se houver zoom ao cursor, preserve o ponto do chão sob ele; defina também andar e altura da seleção. Não foi encontrada fonte primária forte sobre edge scroll, zoom ao cursor ou andares [I].

Em **câmera fixa e rail**, teste a rota nos dois sentidos, use volumes de entrada e saída diferentes e mostre um landmark comum no corte [I]. Martel projeta o jogador em um caminho ou mapeia um volume para 0–1 ([Martel, Game AI Pro, cap. 47, P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)). Haigh-Hutchinson permite tratar a curva como trilho exato ou alvo com folga ([Haigh-Hutchinson, navegação e oclusão, P](https://www.gamedeveloper.com/design/real-time-cameras---navigation-and-occlusion)). Em pixel art, escolha uma grade coerente para sprites e câmera ou renderize em resolução virtual e desloque a imagem final. Hyper Light Drifter usa a segunda opção, segundo Keren ([Keren, Scroll Back, P/S](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers)). Arredonde a apresentação, não a simulação; movimento lento e escalas não inteiras revelam shimmer [I].

Em **multiplayer local**, uma média simples salta quando alguém morre ou aparece; pesos graduais, janela compartilhada ou líder mudam a regra do jogo ([Keren, Scroll Back, P/S](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers)). Sair da tela, teletransportar, arrastar, morrer, dar zoom ou dividir a tela são políticas de design. Eiserloh defende que só split preserva totalmente o gameplay, com viewports de 50% ou 25%. O Voronoi dinâmico precisa de uma faixa de transição para evitar pop ([Eiserloh, Juicing Your Cameras, GDC 2016, P/O](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Eiserloh_Squirrel_JuicingYourCameras.pdf)). Teste o menor viewport em pixels, tamanho do personagem, telegraphs e quem controla zoom e centro [I]. Não foi achada comparação controlada dessas opções.

### Colisão garante espaço; oclusão garante leitura

**Colisão** pergunta se a câmera cabe; **oclusão**, se o jogador vê. Um raio atravessa frestas. Um volume deve cobrir os cantos do near plane e as superfícies visíveis, mas objetos fora da física ainda vazam ([Haigh-Hutchinson, navegação e oclusão, P](https://www.gamedeveloper.com/design/real-time-cameras---navigation-and-occlusion)). Para um frustum simétrico, a esfera centrada na câmera que alcança esses cantos tem raio `r = n·√(1 + tan²(v/2)·(1+a²))`, mais uma margem testada. Em 16:9, isso dá `1,522n` com `v=58,7°` e `2,272n` com 90° [C]. Recalcule no ADS e no split-screen. Uma esfera é conservadora; uma box orientada pode evitar aproximação demais. Martel chegou a achar que **aumentar o near clip** teria sido mais simples no jogo dele ([Martel, Game AI Pro, cap. 47, P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)), o que contradiz em parte a solução por volume e pode recortar mãos e objetos próximos [I].

Uncharted 3 usa dois leques de sphere casts para achar espaço e uma mola crítica depois da colisão. Cada câmera era válida, mas um **blend entre câmeras válidas** ou um shake grande podia atravessar geometria. A equipe propunha uma verificação final ([Gregory e McIntosh, câmeras de Uncharted 3, P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf)). Whiskers antecipam oclusão ([Nesky, GDC 2014, parte 1 (tradução), S](https://habr.com/en/articles/272401/)). Um protótipo da Daedalic, **baseado na palestra de Nesky** e, portanto, não independente, escolhe entre aproximar e contornar cada obstáculo ([Daedalic, Six Ingredients, P](https://www.unrealengine.com/tech-blog/six-ingredients-for-a-dynamic-third-person-camera)). Parede atrás da câmera costuma pedir recuo; colina pede movimento vertical; coluna fina não precisa virar a órbita, mas ainda não pode entrar na câmera ([Nesky, GDC 2014, parte 1 (tradução), S](https://habr.com/en/articles/272401/)).

```text
pivot = mover_pivot_com_volume(ponto_seguro, pivot_desejado)
se não houver pivot seguro: usar plano B explícito
L = sweep_do_volume(pivot, posição_desejada)
verificar sobreposição inicial e final; diminuir L ou usar plano B

se L < distância_atual: distância_atual = L          // segurança sem atraso
senão: depois de uma espera, aproximar gradualmente de L

aplicar blend, composição, colisão e efeitos
validar o caminho e o volume da POSE FINAL; se falhar, usar plano B
```

Casts que começam dentro da geometria variam entre engines, por isso faça uma overlap query. Antecipe para evitar puxões, mas não atrase a segurança. No retorno, use histerese. Meça oclusão por cabeça, tronco, pés, alvo e zona de pouso, não só pelo centro. Se os dois lados falharem, aproxime ou use fade em vez de alternar whiskers. Em grades, agrupe o fade. Inimigos pequenos podem sumir parcialmente; grandes podem ter colisor simplificado. Fade não deve esconder uma cobertura real nem revelar informação secreta em PvP. Portas e plataformas precisam usar o estado **exibido**; teleporte e streaming reiniciam o histórico [I].

As respostas divergem porque os objetivos divergem. Martel deixa o jogador causar oclusão ([Martel, Game AI Pro, cap. 47, P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)); Haigh-Hutchinson evita que ele consiga esconder o personagem ([Haigh-Hutchinson, GDC 2005, P](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)). God of War clássico dispensava colisão de câmera e preferia enquadramentos autorais, o que **não** resolve uma órbita livre ([Wilkins, câmera dinâmica de God of War, P](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970)). Parte da prática prefere distância fixa com outline ([The Curse of the Camera, O de dev](https://gamedeveloper.com/design/the-curse-of-the-camera)), enquanto A Hat in Time combina fade e silhueta ([Vice, com Nesky e Kaerlev, S](https://www.vice.com/en/article/lights-camera-distraction-the-problem-with-virtual-camera-systems)). Não há comparação controlada que prove uma solução geral.

### Enquadramento prioriza o chão e as ações, não só o personagem

Nesky pede espaço para o chão próximo, o destino e as referências ([Nesky, GDC 2014, parte 1 (tradução), S](https://habr.com/en/articles/272401/)). Haigh-Hutchinson lembra que manter o personagem no centro durante o movimento desperdiça tela ([Haigh-Hutchinson, GDC 2005, P](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)). Um composer separa **dead zone**, sem reação; **soft zone**, com retorno amortecido; e **hard limits**, que o alvo não ultrapassa. O composer de rotação só gira; o de posição só desloca. A documentação do exemplo se contradiz sobre a escala das bordas (±0,5 ou ±1), então confirme a convenção da versão usada ([Cinemachine 3.1, Rotation Composer, P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineRotationComposer.html); [Cinemachine 3.1, Position Composer, P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachinePositionComposer.html)).

Proteja primeiro o personagem, o chão necessário e o alvo que exige resposta; depois, inimigos, objetivo e composição [I]. Martel faz o menor ajuste para cada inimigo próximo e termina no personagem para garantir que ele apareça ([Martel, Game AI Pro, cap. 47, P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)). God of War clássico começou com médias ponderadas e depois trocou por **esferas** e prioridades: a média perdia o tamanho e a separação do grupo e não protegia o herói. Um alvo novo entra por interpolação de posição **e tamanho**, e os yaws opostos têm tratamento próprio ([Wilkins, câmera dinâmica de God of War, P](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970)). Eiserloh modela pontos de interesse por proximidade e importância ([Eiserloh, Juicing Your Cameras, GDC 2016, P/O](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Eiserloh_Squirrel_JuicingYourCameras.pdf)).

Para encaixar um alvo esférico em `(x,z)`, com raio `r` e meia-abertura útil `t`, exija `z ≥ (|x| + r/cos t)/tan t`. Calcule o recuo máximo para todos os alvos e eixos, com tangentes separadas para safe areas assimétricas. A fórmula supõe base fixa e esfera inteira à frente do near plane [C]. Para algo próximo, mover a câmera costuma desorientar menos; para algo distante, girar revela mais ([Nesky, GDC 2014, parte 2 (tradução), S](https://habr.com/en/articles/272825/)). Tente offset, depois recuo, FOV e só então rotação, mas mude essa ordem para paisagens ou ADS. Distância, FOV e grupo não podem disputar o mesmo tamanho na tela [I]. Três ou mais alvos às vezes não têm solução exata. O autor do Toric Space sugere priorizar dois e reduzir o erro dos demais ([Lino, Toric Space, P, página do autor](https://sites.google.com/site/christophelino/research/toric-space)); o paper completo não foi lido.

### Lock-on precisa separar seleção, visão, movimento e acerto

Um **hard lock** pode orientar a câmera sem garantir que o tiro acerte. Armored Core VI documenta isso: Target Assist alinha câmera e mecha, mas o alinhamento das armas atrasa ([Entrevista sobre Armored Core VI, P](https://onemoregame.ph/armored-core-vi-interview-fromsoftware/)). Separe `visualLock`, `attackTarget` e `softAimHint` e mostre quando eles divergem [I]. Em Psychonauts 2, as condições eliminam candidatos e pesos ordenam o resto. No exemplo de pegar objetos, tela vale 1, distância vale 3 e linha de visão vale **0**, porque ela já bloqueia o alvo. O debug mostra notas e motivos de rejeição ([Double Fine, target search de Psychonauts 2, P](https://www.doublefine.com/news/devin-target-search)). Um estúdio indie usa direção relativa à câmera, distância, cooldown e margem; com o stick parado, **não troca** ([Ravenwhisp, seleção direcional, P](https://ravenwhisp.github.io/Ravenwhisp/blog/implementing-directional-target-selection-for-player-combat)). Cooldown longo demais também pode impedir uma troca urgente [I].

```text
validar ID, vida, time, fase, alcance, visibilidade e ponto funcional
nota = pesos_do_modo · (proximidade_na_tela, direção_do_input, distância, ameaça)
registrar parcelas e motivos; usar ID para desempate estável
trocar sozinho só se a vantagem superar a histerese
flick manual: projetar alvos na tela no instante do input,
              filtrar o lado pedido e exigir retorno ao neutro antes do próximo flick
```

Não conte centro da tela e direção da câmera como dois votos idênticos. Mantenha estados para `Livre`, `Adquirindo`, `Travado`, `Oculto`, `Trocando` e `Liberando` [I]. Para romper, use alcance de saída maior que o de entrada, tolerância breve à oclusão e motivos explícitos, como morte, despawn, teleporte, mudança de fase ou time, corte e respawn. Se o alvo morrer, escolha entre soltar e trocar; uma troca automática precisa de ameaça clara e giro pequeno ou opcional. Depois de soltar, não readquira no mesmo press. Uma parede pode bloquear o ataque sem apagar imediatamente a referência da câmera [I].

Enquadre o personagem, o chão, o ataque e os pontos **funcionais** do alvo. A direção `atan2(altura, distânciaHorizontal)` ainda precisa respeitar limites e colisão. De perto, o giro explode: a 6 m/s laterais e 1 m de distância, a direção muda a cerca de **344°/s** [C]. Congele ou reduza o yaw automático dentro de uma zona próxima, com saída em distância maior, mas preserve o input manual. Para boss ou voo, escolha cabeça, tronco e ponto fraco com histerese; afaste **se houver espaço** e proteja o ataque e o chão antes de tentar mostrar o corpo inteiro. Para um alvo quase acima, mantenha o último yaw estável [I]. Em Skyward Sword, câmera, boss gigante e arena foram projetados em conjunto ([Iwata Asks, Skyward Sword, P](https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-The-Legend-of-Zelda-Skyward-Sword/Vol-2-The-Dense-Forest/3-Making-Huge-Bosses-and-Stages/3-Making-Huge-Bosses-and-Stages-216733.html)). Não foi achado algoritmo comprovado para voo ou alturas extremas.

Ao mover, defina se esquerda e direita seguem a **câmera** ou a **tangente ao alvo**. A órbita em passos retos alarga o raio; corrija pouco, sem impedir recuo ou atravessar parede. Em Ocarina of Time, a câmera trabalhava com a organização dos inimigos: os demais esperavam enquanto um lutava ([Iwata Asks, Ocarina of Time 3D, P](https://www.nintendo.co.uk/Iwata-Asks/Iwata-Asks-The-Legend-of-Zelda-Ocarina-of-Time-3D/Vol-2-Original-Development-Staff-Part-1/3-Let-s-Go-to-Toei-Kyoto-Studio-Park-/3-Let-s-Go-to-Toei-Kyoto-Studio-Park--231680.html)). Isso é um exemplo, não regra de combate. Ameaças fora da tela precisam de som, indicadores, IA ou janela de reação; não gire para todas. Em multiplayer, valide no servidor o alvo, a linha de visão, o alcance e o tempo, e não revele informação oculta [I]. Duas patentes próximas do tema constam como ativas no Google Patents: ([US 8.834.245, Google Patents, P](https://patents.google.com/patent/US8834245B2/en)), até 27/04/2031, e ([US 9.327.191, Google Patents, P](https://patents.google.com/patent/US9327191B2/en)), até 06/10/2033. Esses dados podem mudar. **Não copie o fluxo reivindicado; procure revisão jurídica do país e da implementação.** Isto não é parecer jurídico.

### A câmera cinematográfica explica o takeover e devolve a referência

Dicas autorais ajudam em espaços apertados porque um algoritmo não conhece a intenção da fase ([Nesky, GDC 2014, parte 2 (tradução), S](https://habr.com/en/articles/272825/)). Uncharted 3 usava esta prioridade: câmeras comuns, depois pedidos do designer e, acima deles, as especiais, como mira e morte. Seus **31 tipos** também exigiam uma pilha de blends. A câmera comum ocupava mais de 50% do tempo ([Gregory e McIntosh, câmeras de Uncharted 3, P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf)). Tipos não garantem qualidade: cada pedido precisa de prioridade, entrada, saída e debug [I].

Só tire o controle quando houver informação nova, o jogador estiver seguro ou o tempo parar de forma justa, e luz, som ou composição não bastarem. Mostre logo o ponto importante, permita skip quando possível, trate dano e multiplayer e restaure a referência [I]. Nesky alerta contra iniciar a dica assim que o jogador solta o stick ou repeti-la durante a exploração ([Nesky, GDC 2014, parte 2 (tradução), S](https://habr.com/en/articles/272825/)). O jogador também precisa de um instante para entender uma nova vista ([Haigh-Hutchinson, GDC 2005, P](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)).

Para transições, interpole orientação, alvo no mundo e alvo no espaço da câmera, não só as posições finais ([Wilkins, câmera dinâmica de God of War, P](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970)). Martel usa posição, rotação e FOV nos casos comuns e considera cortar quando a orientação difere em **mais de 90°** ([Martel, Game AI Pro, cap. 47, P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)). Nesky usa **30°** para evitar cortes sutis demais e prefere corte a um blend rápido sem controle ([Nesky, GDC 2014, parte 1 (tradução), S](https://habr.com/en/articles/272401/); [Nesky, GDC 2014, parte 2 (tradução), S](https://habr.com/en/articles/272825/)). Os números respondem a problemas diferentes. Depois de um corte, interpole a referência do input ou conserve a antiga até o jogador soltar ou redirecionar o stick. Martel a mantém **enquanto o stick continua pressionado** e evita ping-pong entre volumes ([Haigh-Hutchinson, GDC 2005, P](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929); [Martel, Game AI Pro, cap. 47, P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)).

### Suavize a câmera, não o input, e use o mesmo instante para tudo

`lerp(atual, alvo, 0,1)` por frame muda com o FPS; usar `taxa·dt` como peso ainda é aproximação ([Holden, Spring Roll Call, O técnica](https://theorangeduck.com/page/spring-roll-call); [Driscoll, damping com lerp, O técnica](https://www.rorydriscoll.com/2016/03/07/frame-rate-independent-damping-using-lerp/)). Com alvo fixo, depois de 0,5 s esse lerp deixa 20,59% do erro a 30 FPS, 4,24% a 60 e 0,05% a 144. A forma exponencial elimina essa diferença [C]:

```text
x1 = alvo + (x0 − alvo)·exp(−λ·dt)       λ = ln(2)/meia_vida
```

**A exponencial só é independente do FPS se o alvo ficar parado dentro do passo.** Para um alvo que vai de `g0` a `g1` a velocidade constante `u = (g1−g0)/dt`, use:

```text
exponencial: x1 = g1 − u/λ + (x0 − g0 + u/λ)·exp(−λ·dt)

mola crítica: e0 = x0 − (g0 − 2u/ω); w0 = v0 − u; j = w0 + ω·e0; E = exp(−ω·dt)
              x1 = g1 − 2u/ω + (e0 + j·dt)·E;  v1 = u + (w0 − ω·j·dt)·E
```

Com alvo a 5 u/s e passos irregulares de 1/120, 1/60 ou 1/30 s, usar só a posição final deixou o atraso entre **0,423 e 0,467 u** na exponencial e entre **0,418 e 0,467 u** na mola. As formas acima mantiveram **0,500 u constantes** nas duas, com `λ=10/s` e `ω=20/s` [C: 20 mil passos, descartado o transiente]. Isso só vale para movimento reto e constante dentro do passo. `ω` é dado em rad/s, não em Hz. A mola crítica pode passar do alvo se já começar com velocidade suficiente. No corte, respawn ou teleporte, reinicie posição, velocidade e histórico. Ao limitar o atraso, descarte só a parte da velocidade que empurra para fora do limite [I].

Use o menor ângulo, `atan2(sin(Δ), cos(Δ))`, e mantenha o lado anterior perto de ±180°. Médias ponderadas de yaw podem somar vetores `(cos, sin)`; se a soma for curta, escolha uma rota explícita. Euler não resolve gimbal nem wrap, e quaternions não resolvem a escolha de rota em 180° [C/I]. Wilkins usa vetor 2D para yaw e acusa direções quase opostas ([Wilkins, câmera dinâmica de God of War, P](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970)).

Adote esta ordem: leia o input e aplique yaw e pitch; simule o gameplay; gere um estado visual **do mesmo instante** para plataforma, corpo e âncora; avalie a animação e escolha um pivot que o IK não altere; componha, trate colisão e limites; resolva a mira e aplique IK. Por fim, some efeitos opcionais, **valide a pose final**, atualize a mira se algo mudou e renderize [I]. Jitter costuma surgir ao misturar instantes. Teste com marcador na câmera, depois com objeto em velocidade constante, câmera simples, personagem e animação, sempre com FPS irregular ([Jitternator, O técnica](https://github.com/huwb/jitternator)). No corte, reinicie também motion blur, TAA e outros efeitos temporais ([Cinemachine 3.1, Brain, P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineBrain.html)). Interpolar a física e suavizar a câmera são funções diferentes. Atraso de seguimento não equivale a latência do clique até a tela [I].

### Conforto exige opções, não promessas

O movimento na tela, a pessoa, a tela, a distância e o controle interagem. Os estudos abaixo não criam um limite seguro.

| Evidência | Resultado e limite |
|---|---|
| VIMS 2007; 20 pessoas **assistindo** até 50 min; 15 por condição | FOV interno e externo **diferentes** causaram menos enjoo no MISC máximo, ao contrário da hipótese. Oito pessoas interromperam 12 sessões; houve habituação. O FOV absoluto não teve efeito claro ([de Vries et al., VIMS 2007, E](https://www.ieda.ust.hk/dfaculty/so/pdf/Pages89-95-VIMS2007.pdf)). **As dimensões impressas não fecham geometricamente [C]; não derive uma proporção ideal.** Um resumo de 2010 relata direção parecida, mas tem autores em comum e pode reutilizar dados ([Bos et al. 2010, E-resumo](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1016/j.apergo.2009.11.007&resultType=core&format=json)) |
| Diels e Howarth; 24 pessoas; oscilação **linear frente–trás** de 0,025–1,6 Hz | Sintomas piores entre **0,2 e 0,4 Hz** ([Diels e Howarth 2013, E-resumo](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1177/0018720812469046&resultType=core&format=json)). Não é corte universal para bob ou shake |
| Guo et al.; 12 e 7 pessoas; Mirror’s Edge | Assistir gerou mais náusea média que jogar (2,2 contra 1,7; p<0,01), mas o SSQ final não mudou. Os autores chamam o resultado de preliminar ([Guo et al. 2013, E](https://www.ieda.ust.hk/dfaculty/so/pdf/Guo-et-al-2013-EHF2013.pdf)) |
| Motion blur; 68 pessoas em cinco experimentos; 29,97 FPS | Não mudou desempenho nem experiência em Split/Second. A busca no texto não achou uma medida de náusea ([Sharan et al., MIG 2013, E](https://people.csail.mit.edu/lavanya/PDF/sharanetal13_MIG.pdf)) |
| Head bob em **VR**; revisão de 44 artigos, só resumo | Vection aumentou; cybersickness teve resultados conflitantes ([Revisão de oscilações em VR, 2024, S, só resumo](https://doi.org/10.1109/tvcg.2024.3436858)). Não é prova para monitores |
| Snap turn em **HMD**; 12 pessoas | Passos de 22,5° reduziram o SSQ em cerca de 40% nesse FPS ([Farmani e Teather 2018, E](https://www.csit.carleton.ca/~rteather/pdfs/GI_2018_viewpoint_snapping.pdf)). Não autoriza snap automático em monitor |

As diretrizes XAG 117 e GAG pedem controle de shake, bob, sway, blur, FOV, sensibilidade e câmera automática ([XAG 117, D](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117); [GAG, comando e câmera, D](https://gameaccessibilityguidelines.com/avoid-or-provide-option-to-disable-any-difference-between-controller-movement-and-camera-movement/)). São boas práticas, não garantia médica. Faça um ajuste para cada efeito: FOV do mundo e da arma, mudança de FOV, shake por categoria, head e weapon bob, sway, recoil visual, blur, inclinação, recenter e autocâmera, inversão e lock-on. Valor zero também desliga movimento embutido em animações. Permita configurar antes da primeira cena, aplique na hora e preserve informação em som, forma ou HUD. Roll automático raramente é necessário ao andar; veículos podem ter horizonte estável ou roll limitado [I]. Em playtest, avise sobre possíveis sintomas, faça perguntas ativas, permita parar e **não exponha alguém até vomitar**.

## Núcleo 5.3: controles bons evitam espera, ambiguidade e perda de dados

### Mapear é resolver simultaneidade e custo de erro

Comece pelas **ações**, não pelos botões. Para cada uma, registre frequência, urgência, duração, precisão, custo de erro e possibilidade de desfazer. Marque depois o que **precisa junto**, é **útil junto** e **nunca ocorre junto**. Duas ações necessárias ao mesmo tempo não devem disputar o mesmo dedo; inclua também o tempo de ida e volta do polegar. Só então otimize frequência e convenção [I]. Face buttons e stick direito disputam o mesmo polegar; os shoulders ficam acessíveis com os dois sticks em uso ([Teather, Roth e MacKenzie 2017, E](https://www.csit.carleton.ca/~rteather/pdfs/ec2017.pdf)). Em twin-stick, um praticante prefere até duas ações em triggers e shoulders e trata três ou quatro como máximo. É heurística de gênero, não limite humano ([Venturelli, controles dual-stick, O](https://www.gamedeveloper.com/design/everything-i-learned-about-dual-stick-shooter-controls)). Não foi encontrada fórmula validada que combine frequência, urgência e percurso.

| Critério [I] | Pergunta | Quando deixa de guiar |
|---|---|---|
| Simultaneidade | O que esse dedo precisa continuar fazendo? | As ações são de fato exclusivas |
| Urgência | Quanto custa atrasar a ação? | Não há prazo |
| Frequência e percurso | Quantas vezes, e quanto custa voltar ao controle anterior? | Uma ação rara é crítica, como um parry |
| Convenção | O público já conhece o gesto? | Iniciantes, gênero novo ou mecânica diferente |
| Custo de erro | A ação destrói algo ou pode ser desfeita? | Confirmação prejudicaria uma ação urgente |

WASD ajuda quem já o aprendeu, não iniciantes; convenções devem vir com alternativas ([Jibb Smart, 7 building blocks, O](https://www.gamedeveloper.com/game-platforms/7-building-blocks-for-better-controls)). A Apple recomenda ação principal em Space, comandos importantes perto de WASD, bindings editáveis e glyphs do controle em uso ([Apple HIG, Game Controls, D](https://developer.apple.com/design/human-interface-guidelines/game-controls)). Uma pesquisa da Meta com 345 donos de Quest 2 mede associações autorrelatadas **em VR**, não desempenho em gamepads comuns ([Meta, mapeamento no Quest, S](https://developers.meta.com/horizon/blog/button-action-mapping-user-inputs-controller-meta-quest-horizon-developers-vr-mr/)).

**Botões contextuais** funcionam quando as ações nunca são necessárias ao mesmo tempo; mais comandos no mesmo botão aumentam a chance de erro ([Bycer, comandos contextuais, O](https://gamedeveloper.com/design/implementing-context-sensitive-commands-in-ui-design)). Filtre por alcance, direção, visão e estado, aplique prioridade e histerese e mostre o alvo. Decida se a intenção é capturada no press ou reavaliada na execução. Revalide antes do efeito; se o alvo sumiu, dê feedback em vez de executar outra ação. Quem consome o press também controla hold e release. Ao trocar de modo, mostre o estado; movimento pode continuar, mas ações destrutivas devem pedir novo press [I]. Nos menus, o Android sugere ações primárias nos face buttons e uma segunda camada com bumper. Para menu radial, recomenda pausar ou desacelerar ([Android, práticas para controles, D](https://developer.android.com/games/sdk/game-controller/recommended-practices)). Um praticante cita cerca de oito opções por roda, porque mais opções exigem mais precisão ([Jibb Smart, 7 building blocks, O](https://www.gamedeveloper.com/game-platforms/7-building-blocks-for-better-controls)).

| Padrão com significados exclusivos [I] | Espera mínima | Saída se o custo for alto |
|---|---|---|
| Press imediato | Nenhuma para reconhecer | Um só significado |
| Tap ou hold | Tap no **release**; hold no limiar | Começar ação comum no press e evoluir; resolver por interrupção |
| Single ou double tap | Single espera a janela do segundo tap | Primeiro tap imediato e segundo aditivo; botão separado |
| Hold para confirmar | O limiar inteiro | Progresso cancelável; o feedback não adianta a ação |
| Toggle | Sem espera para ligar, novo press para desligar | Estado visível e regra de saída |
| Chord | Se os botões têm ação própria, espera a janela | Modificador sem ação própria |
| Sequência | Se o comando curto for prefixo do longo, espera | Comandos sem prefixo comum ou cancel compatível |

O custo é real. Navegadores móveis esperavam cerca de 300–350 ms para descartar um double tap, segundo um resultado de busca **não aberto** ([Chrome, fim do atraso de 300 ms, NA para os números](https://developer.chrome.com/blog/300ms-tap-delay-gone-away)). O firmware de teclados ZMK documenta 200 ms como padrão e regras diferentes para interrupção ([ZMK, hold-tap, P de firmware](https://zmk.dev/docs/keymaps/behaviors/hold-tap)). São exemplos de web e digitação, não janelas de jogos. Use timestamps do evento, não do frame; um engasgo não pode transformar tap em hold. Meça **ação errada e ação perdida**, além do atraso. No cancelamento, nunca emita tap. Se press e release chegarem no mesmo frame, preserve as duas bordas:

```text
press:    inicio = t_evento; estado = PENDENTE
no tick:  se PENDENTE e duração ≥ limiar: emitir HOLD_INICIO; estado = HOLD
release:  se PENDENTE e duração < limiar: emitir TAP
          se PENDENTE e duração ≥ limiar: emitir HOLD_INICIO e HOLD_FIM
          se HOLD: emitir HOLD_FIM
          estado = OCIOSO
cancel:   cancelar HOLD, se existir; nunca emitir TAP; estado = OCIOSO
```

**Remapping não elimina exigência de velocidade, duração ou coordenação.** A XAG 107 pede remap dentro do jogo, inclusive entre analógico e digital, e alternativas a taps rápidos e holds longos ([XAG 107, D](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107)). Detecte conflitos por contexto, proteja uma rota para restaurar o padrão, mostre o rótulo do layout físico correto e teste a combinação mais difícil. Ofereça hold e toggle, mas defina o estado após pausa, morte, troca de arma e perda de foco [I].

### Latência é uma distribuição e depende da tarefa

Separe periférico, coleta, simulação, fila de render, GPU, composição e tela. Na taxonomia da NVIDIA, **PC latency** exclui periférico e display; **system latency** vai de ponta a ponta. Algumas etapas se sobrepõem ([NVIDIA, Reflex, 2020, P de fabricante](https://www.nvidia.com/en-gb/geforce/news/reflex-low-latency-platform)). Não some os piores casos da tabela: os métodos e períodos são diferentes.

| Parte e contexto | Valor encontrado | Limite |
|---|---:|---|
| Press de dispositivo USB; estimativa de Wimmer et al., 2019 | Total de **23–70 ms**; polling de cerca de 1–10 ms | Botões em Raspberry Pi/Linux; a parte mecânica é estimada ([Wimmer et al. 2019, M](https://epub.uni-regensburg.de/40182/1/On_the_Latency_of_USB-Connected_Input_Devices_author_version.pdf)) |
| Três frames de pipeline, modelo de 2008 | 50 ms a 60 FPS; 100 ms a 30 FPS | Arquitetura exemplificada por West, não limite das engines atuais ([West, Programming Responsiveness, P](https://www.gamedeveloper.com/programming/programming-responsiveness)) |
| Seis sistemas no estudo de Halbhuber, 2022 | Média 55,51 ms; SD 17,29 | Jogo web do estudo ([Halbhuber et al. 2022, E](https://epub.uni-regensburg.de/53769/1/3549492.pdf)) |
| Sistemas variados medidos por Ivkovic, 2017 | **23–243 ms** locais | Amostra de conveniência antiga ([Ivkovic 2017, E](https://harvest.usask.ca/bitstream/10388/7707/1/IVKOVIC-THESIS-2017.pdf)) |

Wimmer mediu 36 dispositivos, com 5.000 amostras por combinação de aparelho e polling. Muitas distribuições tinham mais de um pico, então média ± SD esconde o comportamento. Forçar 1.000 Hz ajudou só alguns, e um gamepad barato parou de responder de forma permanente ([Wimmer et al. 2019, M](https://epub.uni-regensburg.de/40182/1/On_the_Latency_of_USB-Connected_Input_Devices_author_version.pdf)). **Não force polling em hardware de usuários.** De 125 para 1.000 Hz, o intervalo cai de 8 para 1 ms, e a espera **média** pela amostra cai só 3,5 ms [C]. Frame generation suaviza imagens, mas não cria input nem simulação novos [I]. Em Cyberpunk 2077, com uma RTX 5070 e saída 4K usando DLSS Ultra Performance e path tracing, a PC latency medida subiu de 35,0 ms sem frame generation para 46,6 (2X), 53,2 (4X) e 52,6 (6X). São valores desse teste, sem periférico nem display ([Tom's Hardware, DLSS 4.5, M](https://www.tomshardware.com/pc-components/gpus/we-go-hands-on-with-nvidias-dlss-4-5-dynamic-multi-frame-generation-and-its-5x-and-6x-multipliers-more-generated-frames-now-tailor-made-for-your-monitors-refresh-rate)).

Detecção, preferência, desempenho e aprendizado **não são o mesmo limite**.

| Estudo e faixa | Resultado | Limite |
|---|---|---|
| Deber 2015: toque direto e indireto | JND (menor diferença percebida) no arrasto: **11 / 55 ms**; no tap: **69 / 96 ms** | Detecção, não prejuízo de mira ([Deber et al. 2015, E](https://www.tactuallabs.com/papers/howMuchFasterIsFastEnoughCHI15.pdf)) |
| Jota 2013: arrasto direto, 1/10/25/50 ms; 45 recrutados | Throughput caiu; só o par 1/10 ms não diferiu. No feedback ao encostar, JND médio de 64 ms, faixa 20–100 | “Não diferiu” não prova equivalência ([Jota et al. 2013, E](https://www.tactuallabs.com/papers/howFastIsFastEnoughCHI13.pdf)) |
| Raaen, Eg e Griwodz: botão → visual | Medianas de 51–90 ms; pessoas mais sensíveis perceberam 26–40 ms | Há latência da montagem; não é desempenho sob pressão ([Raaen, Eg e Griwodz, E](https://web-backend.simula.no/sites/default/files/publications/files/paper_5.pdf)) |
| Liu 2021: CS:GO; 68 pessoas em dois grupos | De 125 ms totais, reduzir **100 ms locais** deu +6% de precisão e +1,6 de QoE; reduzir 100 ms de rede deu +2% e +0,7 | O efeito depende do jogo e da compensação ([Liu et al. 2021, CS:GO, E](https://web.cs.wpi.edu/~claypool/papers/csgo-net-local-21/paper.pdf)) |
| Liu 2023: seleção em FPS; 39 pessoas; 25–200 ms totais | Piora aproximadamente linear; a 25 ms, seleção cerca de 60% mais rápida que a 200. QoE caiu cerca de 0,4 a cada 100 ms | Tarefa e protótipo próprios ([Liu e Claypool 2023, seleção, E](https://web.cs.wpi.edu/~claypool/papers/3d-selection-23/paper.pdf)) |
| Liu 2022: navegação; 30 pessoas; 25–375 ms | Piora linear; pontuação mais de 25% maior a 25 ms que a 375. Sem compensação, latência local e de rede não diferiram de forma significativa | Contradiz uma regra universal de “latência local pesa o dobro” ([Liu e Claypool 2022, navegação, E](https://web.cs.wpi.edu/~claypool/papers/nav-chi-22/paper.pdf)) |
| Long e Gutwin 2019: 16 pessoas, quatro dispositivos, 60–410 ms | O toque resistiu melhor em alvo **parado** que em alvo **móvel**; gamepad partia de base menor | Só resumo; “resistente” não significa melhor ([Long e Gutwin 2019, E-resumo](https://doi.org/10.1145/3290605.3300438)) |
| Spjut 2021: 12 contra 20 ms; 8 pessoas | Mediana caiu 182 ms; só **3 de 8** melhoraram individualmente de forma significativa | NVIDIA, amostra pequena; não atribua os 182 ms só à diferença de 8 ms ([Spjut et al. 2021, E de fabricante](https://arxiv.org/pdf/2105.10498)) |

O conflito é real. Um abstract sobre platformer relata que atrasos **constantes** até 300 ms não afetaram a experiência, mas que jitter em torno de 200 ms prejudicou aprendizado e desempenho ([Normoyle et al. 2014, E-resumo](https://repository.upenn.edu/handle/20.500.14332/36410)). Ele não anula a piora em FPS: tarefa, medida e distribuição mudaram. Em um FPS com 28 pessoas, ±50 ms não tiveram efeito principal significativo ([Schmid et al. 2023, E](https://epub.uni-regensburg.de/55003/1/schmid_halbhuber_latency_variation_2023.pdf)); em pointing 2D, houve efeitos pequenos só com alvos parados ([Schmid et al. 2026, E](https://epub.uni-regensburg.de/78952/1/varying-latency-chi26.pdf)). Em outro estudo com 264 pessoas, trocar o nível de latência piorou o flow, e 12 trocas prejudicaram a precisão. A base de cada participante foi **estimada** ([Halbhuber et al. 2022, E](https://epub.uni-regensburg.de/53769/1/3549492.pdf)). Não encontramos limiar geral de jitter; média, amplitude, frequência e patamar importam separadamente [I]. Um atraso imperceptível ainda pode prejudicar o desempenho ([Eg, Raaen e Claypool 2018, E-resumo](https://www.uni-marburg.de/en/irtg1901/study-program/seminars/eg-et-al-2018-2.pdf)).

Os estudos também discordam sobre refresh rate. Um resumo de 2019 diz que, isolada a latência, ele teve pouco efeito ([Spjut et al. 2019, E-resumo de fabricante](https://research.nvidia.com/labs/amri/publication/spjut2019latency)). Um piloto encontrou desempenho 14% melhor a 60 que a 30 FPS, com peso maior do frame rate que da latência associada ([Janzen e Teather, piloto, E](https://www.csit.carleton.ca/~rteather/pdfs/Frame_Rate_Latency.pdf)). Os limites de 100, 500 e 1.000 ms atribuídos a Claypool para primeira pessoa, terceira pessoa e visão onisciente foram vistos só em citação indireta. **Não são limites de detecção nem metas de sensação local** ([Ivkovic 2017, E](https://harvest.usask.ca/bitstream/10388/7707/1/IVKOVIC-THESIS-2017.pdf)). A velocidade do jogo também muda o efeito, e Long propõe *Time to React* para relacionar velocidade e latência ([Long, tese, E, trechos](https://harvest.usask.ca/handle/10388/12131)). Como aproximação, `erro ≈ velocidade relativa × latência`: um alvo a 60°/s se move 3° em 50 ms, sem contar previsão do jogador [C]. Sabet et al. relacionam a sensibilidade à precisão temporal e espacial, à previsibilidade, ao número de ações, às consequências e ao feedback. Gênero é amplo demais para prever o efeito ([Sabet et al. 2020, E](https://arxiv.org/pdf/2004.05609)).

Separe **reconhecimento**, **início da ação** e **resultado**. Um estado de botão pode responder já e a simulação pode começar localmente, mas som ou vibração não encurtam o espaço entre o dedo e um objeto arrastado. Predição local só ajuda se a ação não esperar a rede; a confirmação e eventuais correções continuam visíveis [I]. Em **botões virtuais**, uma tese sugere 30–85 ms para imagem, 20–70 ms para som e 5–50 ms para tato, quando cada canal age sozinho. Não use essas faixas em arrasto, mira ou no orçamento total ([Kaaresoja 2016, tese, E-resumo](https://theses.gla.ac.uk/7075)). Em jogos de ritmo, um teste com áudio mede **áudio + input**, e um com visual, **visual + input**. Calibre cada apresentação separadamente ([Rhythm Quest, devlog 10, P](https://ddrkirby.com/rhythm-quest/devlog/10.html)).

Para medir, defina início (contato, evento recebido etc.) e fim (simulação, primeiro pixel ou mudança legível). Compare um flash que siga o **mesmo caminho de render** com a ação real: se só a ação atrasa, procure animação ou lógica; se ambos atrasam, investigue a cadeia. Varie o instante do input para não sincronizar com polling e frame; faça testes sem carga, normais e no pior caso. Informe N, mediana, p95, histograma e casos falhos; com poucas amostras, p99 não é confiável. Registre hardware, firmware, conexão, FPS, VRR, V-sync, modo da tela e build [I]. O YALMD fecha eletricamente o clique e usa um sensor na tela. Em 99 comparações com câmera a 240 FPS, o erro ficou abaixo de **2,64 ms**; ele exige modificar o mouse ([Schmid e Wimmer, YALMD, M](https://epub.uni-regensburg.de/45570/1/yet-another-latency-measuring-device.pdf)). Uma câmera a 240 FPS tem intervalos de cerca de 4,17 ms, mas essa não é a margem total [C]. Métricas internas localizam etapas, e medição externa confirma o total; nenhuma substitui a outra.

Remova primeiro esperas de gameplay, press resolvido no release, animation lock e dependência do servidor. Depois leia, simule e mostre no mesmo frame quando possível. Controle a fila de render, frame pacing, limites de CPU e GPU e modos de baixa latência, medindo cada troca. V-sync pode reter o frame; desligá-lo pode gerar tearing [I]. O Reflex controla a fila quando a GPU limita o jogo, mas a afirmação da NVIDIA de que a maioria estaria entre 50 e 100 ms é de 2020 e não representa o parque atual ([NVIDIA, Reflex, 2020, P de fabricante](https://www.nvidia.com/en-gb/geforce/news/reflex-low-latency-platform)). Num estudo de late warp com nove jogadores experientes a 60 Hz, a técnica removeu **até 80%** da perda no tempo da tarefa causada por 80 ms adicionais. A arena e a implementação eram experimentais, e o limite ideal do paper não equivale a um produto ([NVIDIA Research, late warp 2020, E de fabricante](https://research.nvidia.com/publication/2020-07_post-render-warp-late-input-sampling-improves-aiming-under-high-latency)). Ao avaliar frame generation ou warp, meça também a simulação e o alvo.

### Preserve eventos, estados e dispositivos

Guarde **estado** (botão está pressionado?) e **transições** (quando subiu e desceu?). Ler só o estado perde um press e release entre dois frames. XInput retorna o estado atual, aceita até quatro controles e recomenda consultar conectados a cada frame ([Microsoft, XInput, D](https://learn.microsoft.com/en-us/windows/win32/xinput/getting-started-with-xinput)). A documentação atual recomenda GameInput para projetos novos ([Microsoft, GameInput, visão geral, D](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/input/overviews/input-overview)), e seu histórico cobre **até 0,5 s** ([Microsoft, GameInput, leituras, D](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/input/overviews/input-readings)). No Android, um MOVE pode carregar amostras históricas; use-as em ordem antes da atual ([Android, MotionEvent, D](https://developer.android.com/reference/android/view/MotionEvent)). Nenhuma API reduz a latência se o jogo só consumir o evento muito depois [I].

```text
por frame: receber eventos(timestamp, dispositivo, sequencia) -> fila
           aplicar o delta acumulado do mouse uma vez
por tick:  consumir uma vez as transicoes com timestamp anterior ao fim do tick
           simular o estado mantido; carregar eventos nao consumidos
           reiniciar so as transicoes ja consumidas
```

Mouse e scroll também devem ser consumidos **uma vez** ou divididos entre ticks, sem repetir na câmera. Um evento anterior a um tick já simulado vai para o próximo tick ou para um rollback explícito, nunca para o lixo. Limite o catch-up, mas defina a validade de ações antigas. Para direções opostas (**SOCD**), escolha neutral, last input, first input ou prioridade absoluta, e não misture as regras do teclado, do remapper e do jogo.

| SOCD ao segurar esquerda e depois pressionar direita [I] | Enquanto ambos estão pressionados | Depois de soltar direita |
|---|---|---|
| Neutral | 0 | Esquerda |
| Last input | Direita | Esquerda |
| First input | Esquerda | Esquerda |
| Absolute | Direção definida | Depende das teclas mantidas |

Teste D→A+D→D, A→A+D→D, simultâneos e os dois eixos. Regras competitivas prevalecem. A página da Evo, que cita 2020 e deve ser conferida para cada evento, proíbe que controles enviem direções opostas simultâneas, com exceção de alguns controles de fábrica ([Evo, regras, D](https://evo.gg/rules)). CS2 informou em 2024 que detectaria counter-strafing assistido por hardware em servidores oficiais ([Valve, anúncio de CS2, 2024, P](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6909171012611544764)). A regra atual da Capcom não foi confirmada.

Use um único `reset_input(motivo)` para perda de foco, pausa, remoção da view, troca de contexto ou dono e desconexão. Ele cancela holds e chords, zera deltas e encerra toques sem disparar tap. Ao voltar, não invente uma borda se o botão continua pressionado; peça neutro em ações perigosas. SDL passou a soltar as teclas **antes** do aviso de perda de foco, pois o app poderia ignorar o release ([SDL, perda de foco, P](https://discourse.libsdl.org/t/sdl-events-raise-keyboard-keys-before-sending-the-focus-lost-message/65671)). `CANCEL` no Android encerra o gesto de **todos** os dedos ([Android, multitouch, D](https://developer.android.com/develop/ui/views/touch-and-input/gestures/multi)), e o iOS também pode cancelar toques ([Apple, touchesCancelled, D](https://developer.apple.com/documentation/uikit/uiresponder/touchescancelled%28_:with:%29)).

Aceite vários dispositivos ao mesmo tempo. A Valve diz que limitar o jogo a um por vez é a principal causa de incompatibilidade com Steam Input ([Steam Input para desenvolvedores, D](https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_devs)). Na recomendação para Steam Deck, as rotações de mouse e stick devem ser **somadas**, e os prompts só mudam com clique, não com movimento do mouse ([Recomendações para Steam Deck, D](https://partner.steamgames.com/doc/steamdeck/recommendations)). Essa regra de glyph pode ser lenta em menus usados só com mouse [I]. Converta cada fonte para ângulo antes de somar, separe a escolha de glyphs e exija uma ação clara ou histerese. Vincule cada jogador local aos seus dispositivos. Não leia o mesmo aparelho por duas APIs.

### Sticks precisam de calibração, uma deadzone e uma curva previsível

A sequência recomendada é **valor bruto → centro e alcance → deadzone → curva → limite → velocidade → rampa** [I]. Para `m = √(x²+y²)`, raio interno `i` e externo `o`, com `o > i`, use a versão radial com rescale em movimento ou mira 2D:

```text
se m ≤ i: saida = (0, 0)
senão:    t = limitar((m − i)/(o − i), 0, 1)
          saida = (x/m, y/m) · curva(t)
```

Com `i=0,24` e `o=0,95`, uma leitura de 0,25 gera cerca de 0,014. Sem rescale, ela pularia de zero para 0,25 [C: números só de exemplo]. A versão **axial** serve a eixos independentes e tiles, mas distorce diagonais. Um perfil **bowtie** facilita linhas retas ([Sutphin, dead zones, O técnica](https://www.gamedeveloper.com/disciplines/doing-thumbstick-dead-zones-right)), mas pode apagar correções pequenas perto dos eixos [I]. Juckett recomenda medir vários controles e usar deadzones internas e externas, remaps próprios e snapping suave. Na fórmula dele, `high` é a **largura** da faixa externa, não o raio onde ela começa ([Juckett, sticks em Inversus, P](https://gamedeveloper.com/design/interpreting-analog-sticks-in-inversus)). Calcule `o` pela menor excursão confiável ao redor da borda. Não some a deadzone do driver à do jogo: duas de 24% com rescale deixam só a faixa acima de **42,24%** do alcance original [C].

XInput oferece constantes de 7.849 (esquerdo), 8.689 (direito) e 30 (trigger) ([Microsoft, XInput, D](https://learn.microsoft.com/en-us/windows/win32/xinput/getting-started-with-xinput)). Isso equivale a 24,0%, 26,5% e 11,8% nas respectivas escalas [C], mas são opções da API, não medidas de controles modernos. A Microsoft avisa que as unidades variam ([Microsoft, XInput, D](https://learn.microsoft.com/en-us/windows/win32/xinput/getting-started-with-xinput)). A DiGRA testou três controles antigos, com módulo acima de 1, e mediu deadzones em jogos de 0,358 (Limbo) e 0,5 (Super Meat Boy). Ao soltar, um Xbox One chegou a 0,777 no sentido oposto (blowback), e quatro jogos testados às vezes viravam o personagem ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)). **Não use 0,777 como deadzone.** Guarde o último ângulo acima de um limiar e trate a soltura; o Android recomenda não mudar a direção pelo retorno natural do stick ([Android, erros comuns com controles, D](https://developer.android.com/games/sdk/game-controller/common-pitfalls)).

Aplique a curva à **magnitude**. `t^p` com `p>1` suaviza o centro; com `0<p<1`, a inclinação no zero tende ao infinito e amplia o ruído. Uma mistura linear + potência permite transição gradual. `t²(3−2t)` é uma S-curve; a inversa pode ser nervosa no centro. Dual zone separa uma faixa de precisão e outra de giro, mas uma quebra brusca na inclinação pode ser sentida. Cheque `f(0)=0`, `f(1)=1`, crescimento, continuidade **e inclinação**. Se aplicar `x²,y²`, o vetor `(0,8; 0,4)` muda de 26,6° para 14,0°, o que distorce a mira [C]. Não foram encontradas fórmulas oficiais atuais para as curvas de Overwatch, Call of Duty ou Apex.

Stick de câmera é **rate control**: `Δyaw = velocidade · dt`, em °/s. Com aceleração constante `A` até `Vmax`, se `θ ≥ Vmax²/(2A)`, um giro leva `θ/Vmax + Vmax/(2A)`; senão, `√(2θ/A)`. Virar 180° a 360°/s com 1.800°/s² leva **0,6 s** [C], sem frenagem nem latência. Ajuste separadamente aceleração, parada, reversão e velocidade extra. Uma rampa ajuda no controle fino, mas faz o mesmo ângulo depender do histórico. Teste primeiro centro, tracking, flick, reversão, 180° e ADS **sem aim assist**, e só depois acrescente a ajuda. A Insomniac ajustou Resistance 3 na ordem câmera, aceleração e desaceleração e, por fim, aim assist ([Insomniac, mira de Resistance 3, S/P](https://gamedeveloper.com/design/gdc-2012-nailing-the-core-aiming-controls-of-i-resistance-3-i-)).

Drift pode ser ruído, centro deslocado, erro de retorno, desgaste ou alcance irregular. Grave várias **solturas naturais**, pausas e giros completos em cada direção. Calibre centro e alcance e só então cubra o resíduo. **Não recalibre enquanto a pessoa pode estar segurando o stick:** uma inclinação intencional pode virar centro [I]. Uma anti-deadzone corresponde à forma e ao valor aplicados no destino. Se cancelar toda a deadzone do jogo, **qualquer posição gera input**, e o buffer do Steam vira a deadzone efetiva ([Steam Input, Source Modes, D](https://partner.steamgames.com/doc/features/steam_controller/input_source_modes)). Se você controla o jogo, corrija a origem. Sensores Hall evitam o contato resistivo do potenciômetro ([iFixit, joysticks Hall, S](https://ts.ifixit.com/Wiki/Hall-Effect_Joysticks)), mas não garantem centro, mola, calibração ou firmware perfeitos [I].

### Mouse entrega deslocamento; gyro entrega velocidade

No mouse, some **todos** os counts e converta diretamente: `Δθ = Σcounts × graus_por_count`, sem `dt`. `cm/360 = (360/graus_por_count)/CPI × 2,54`. Com 800 CPI e 0,04°/count, isso dá 28,575 cm/360 [C]. Multiplicar por `dt` faz o mesmo gesto girar cerca de quatro vezes mais a 30 que a 120 FPS [C]. Um estimador de velocidade só para aceleração pode dividir por `dt`, desde que a multiplicação posterior recupere deslocamento. Preserve frações, não use só o último evento e não leia raw input e cursor em duplicidade. `WM_INPUT` evita a aceleração do Windows ([Microsoft, mouse de alta definição, D](https://learn.microsoft.com/en-us/windows/win32/dxtecharts/taking-advantage-of-high-dpi-mouse-movement)). RAWMOUSE pode ser relativo ou absoluto, então confira as flags ([Microsoft, RAWMOUSE, D](https://learn.microsoft.com/en-us/windows/win32/api/winuser/ns-winuser-rawmouse)). Isso não elimina filtros do sensor, do firmware ou do jogo [I].

Quinze jogadores experientes foram testados de 0,225 a 7,2°/mm. Entre **0,45 e 1,8°/mm** (80 a 20 cm/360), ajustes vizinhos não diferiram significativamente em tempo, mas **todos** os vizinhos diferiram em throughput. Muitos preferiram cerca de 1,2°/mm, embora nem sempre esse fosse seu melhor resultado. O estudo é da NVIDIA, restrito a targeting, e não define a sensibilidade ideal ([Boudaoud, Spjut e Kim 2022, E de fabricante](https://arxiv.org/pdf/2203.12050)). Mostre cm/360 ou °/mm, ofereça passos finos, entrada numérica, escalas X/Y e inversão. Filtros trocam ruído por atraso: uma média de N amostras atrasa `(N−1)/2` amostras, e uma exponencial de primeira ordem, cerca de `τ` em velocidade constante [C]. Aceleração exige tempo real, opção desligada e aviso de que o mesmo gesto pode girar ângulos diferentes [I]. Não foi achada evidência direta de aceleração ou smoothing em FPS.

No zoom, escolha o que preservar. Para FOVs `H` (hip-fire) e `Z` (zoom) **no mesmo eixo** e projeção retilínea, `s = sens_zoom/sens_hip`:

| Objetivo [C] | Razão | O que se perde |
|---|---|---|
| Mesma distância para 360° | `1` | Velocidade na tela do zoom |
| Velocidade perto do centro (focal length ou 0%) | `tan(Z/2)/tan(H/2)` | cm/360 e flicks distantes |
| Ponto na fração `d` da meia-tela, `0<d≤1` | `atan(d·tan(Z/2))/atan(d·tan(H/2))` | Os outros pontos; para `d=1`, vira `Z/H` |

De 90° para 60° horizontais, os multiplicadores a 0%, 50% e 100% são **0,577, 0,606 e 0,667** [C]. Ajustes de FOV horizontal e vertical não são intercambiáveis. Durante a transição, recalcule com o FOV renderizado atual. Não existe comparação revisada, entre as fontes lidas, que eleja um método. A Ubisoft documentou em 2019 modificadores diferentes de FOV e sensibilidade em Rainbow Six Siege; esse caso **não descreve a versão atual** ([Ubisoft, Rainbow Six Siege, 2019, P](https://www.ubisoft.com/en-us/game/rainbow-six/siege/news-updates/6kY6b5JByBY3P6vQWWinla)).

Para **gyro**, converta velocidade angular para °/s, subtraia o bias, escolha o espaço, filtre opcionalmente, aplique a sensibilidade e integre com o `dt` da **amostra**. Só então some seus graus aos do mouse e do stick [I]. O bias `0,1°/s`, com sensibilidade 4, gera 24°/min de giro fantasma [C]. Calcule a média parado, valide o repouso, permita recalibrar e desligar a autocalibração. Mira muito lenta pode ser confundida com repouso ([GyroWiki, parte 1, O de especialista](http://gyrowiki.jibbsmart.com/blog:good-gyro-controls-part-1:the-gyro-is-a-mouse)).

| Espaço | Como usar | Limite |
|---|---|---|
| **Local** | Yaw e pitch nos eixos do aparelho; recomendado pelo autor para handhelds | Muda com a forma de segurar |
| **World** | Yaw em torno da gravidade, com pitch projetado | Erro na gravidade afeta a câmera; pode falhar com o jogador reclinado |
| **Player** | Pitch local e yaw composto pela gravidade; recomendado para controles separados | O autor criou o método, e a gravidade ainda afeta parte do yaw |
| **Lean** | Roll vira yaw | O próprio autor diz que pouca gente prefere |

A tabela reúne recomendações de um especialista que cria essas ferramentas, não uma comparação independente ([GyroWiki, Player Space, O de especialista](http://gyrowiki.jibbsmart.com/blog:player-space-gyro-and-alternatives-explained)). Filtro de gravidade de 2% **por frame** muda com FPS: a constante de tempo é 0,825 s a 60 Hz e 0,198 s a 250 Hz. Use `alpha = 1 − exp(−dt/τ)` [C]. Tiered smoothing suaviza o movimento lento e deixa o rápido direto; tightening reduz movimentos lentos sem acrescentar atraso de filtro ([GyroWiki, parte 1, O de especialista](http://gyrowiki.jibbsmart.com/blog:good-gyro-controls-part-1:the-gyro-is-a-mouse)). Os limiares do autor dependem do ajuste 2D. Ao sair da faixa suavizada, alimente o buffer com zeros para ele não prender input ([GyroWiki, soft tiered smoothing, O de especialista](http://gyrowiki.jibbsmart.com/blog:tight-and-smooth:soft-tiered-smoothing)). Teste tremor, tracking lento, flick e parada com todos os filtros desligados.

**Ratcheting** desliga a mira para reposicionar o controle, como levantar um mouse; o autor prefere isso a recentralizar a câmera ([Jibb Smart, Absolute Basics, O de especialista](https://gamedeveloper.com/design/the-absolute-basics-of-good-gyro-controls)). Desligue **no press** e ofereça hold, toggle, gyro só no ADS ou stick que pausa o gyro; este último impede correções simultâneas. Teste cada opção com a transição de FOV. Na retomada, zere tempo e buffers para evitar salto. Stick para giros grandes e gyro para ajustes é uma combinação natural; some ângulos em graus, sem normalizar os dois como um vetor [I]. Flick stick soma seu giro ao gyro. O exemplo do autor gira em 0,1 s depois de um limiar de 0,9, uma preferência dele ([GyroWiki, parte 2 (flick stick), O de especialista](http://gyrowiki.jibbsmart.com/blog:good-gyro-controls-part-2:the-flick-stick)). Confirme os eixos, o espaço do sensor, a orientação e a fusão que o driver talvez já faça.

### No toque, redesenhe a ação em vez de copiar um gamepad

Dois polegares oferecem dois contatos contínuos naturais. Faça uma linha do tempo da pior luta para descobrir quais ações coincidem. Reduza primeiro essa **simultaneidade**, depois os botões visíveis. Alternativas: toque direto, tap-to-move, andar e correr no mesmo stick, hold que arrasta a mira, selecionar e depois posicionar, menus contextuais, autorun ou auto-fire com opção manual. Automação muda **quem** decide, então mostre seu gatilho e teste o equilíbrio [I]. Mikey Shorts é um relato de movimento simplificado e fases tolerantes, não prova geral ([Kang, Mikey Shorts, P](https://gamedeveloper.com/design/mikey-shorts-a-case-study-of-optimizing-controls-for-mobile-platformers)).

A Apple sugere movimento à esquerda, câmera à direita e as maiores áreas de input possíveis. O stick nasce onde o polegar toca, e a câmera usa **pan direto**, não um stick virtual. Controles frequentes têm pelo menos 44×44 pt e os menos importantes, 28×28 pt ([Apple HIG, Game Controls, D](https://developer.apple.com/design/human-interface-guidelines/game-controls)). Pontos não garantem milímetros [C]. O Google recomenda alvos com pelo menos 48×48 dp, separados por 8 dp, e cita 7–10 mm ([Google, acessibilidade Android, D](https://support.google.com/accessibility/android/answer/7101858?hl=en)). Não há faixa física comprovada para jogos.

| Stick virtual [I] | Vantagem | Custo |
|---|---|---|
| **Fixed** | Origem conhecida e espaço previsível | O dedo perde o centro sem tato |
| **Floating** | Começa onde o dedo toca | A origem muda e pode ficar perto da borda |
| **Dynamic ou follow** | Segue o dedo, o que evita perder alcance e facilita reverter | A referência muda; pode parecer drift |

“Dynamic” às vezes só significa floating; registre onde a base nasce e se ela se move. Para seguir um raio `R`, use `base = p − normalizar(p−base)·R` quando a distância passa de `R`. A deadzone virtual cobre tremor e intenção, não ruído de potenciômetro. Converta slop de gestos, velocidade e limites para **mm**, não px, e depois valide no aparelho [I]. Em um estudo de 2006 com 20 destros, um polegar e um PDA de 8,9 cm, os autores recomendaram **9,2 mm** para taps isolados e **9,6 mm** em série; alvos maiores ainda foram mais rápidos ([Parhi et al. 2006, E](https://www.telerik.com/docs/default-source/blogs-docs/parhi-mobilehci06-pdf)). Isso não simula dois polegares em landscape. Outra pesquisa estimou 15,0 mm de diâmetro para conter 95% dos toques em um touchpad comum de laboratório ([Holz e Baudisch 2010, E](https://static.siplab.org/papers/chi2010-generalized_perceived_input_point_model.pdf)). Use esses números só para escolher uma faixa inicial que inclua **9–10 mm e valores maiores**, sem tratá-la como meta universal [I].

Cada contato pertence a **um controle até up ou cancel**. No Android, o ID persiste enquanto o pointer está ativo, mas seu índice pode mudar ([Android, multitouch, D](https://developer.android.com/develop/ui/views/touch-and-input/gestures/multi)). Guarde também a origem, o dono e a posição: sair da área inicial não encerra um stick. No down, a UI específica tem prioridade sobre uma zona ampla; move só atualiza o dono; up finaliza; cancel apenas cancela. Um ID pode ser reutilizado depois, então não mantenha posse antiga [I]. Se slide-to-press for permitido, trate-o como outra regra e meça o acionamento acidental.

Use pan `Δgraus = Δmm × graus_por_mm`, sem `dt`, e não crie salto ao descobrir que um toque virou drag. Física e inércia de scroll não servem de padrão para mira. Um tap exclusivo só confirma no up. Single tap espera o double; hold, o limiar; swipe só é conhecido depois de parte do gesto; pinch usa dois IDs. Diferencie por tempo, distância líquida e caminho total. Os padrões do Android (por exemplo, 100 ms para tap e 8 dp de slop no espelho AOSP) são para UI e podem mudar, **não para gameplay** ([AOSP, ViewConfiguration, P (espelho)](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/master/core/java/android/view/ViewConfiguration.java)). Dê alternativa visível a cada gesto e meça ação errada, atraso e cancelamento [I]. O PX de um stick, pan, swipe ou alvo muda com a densidade; não use largura da tela como substituto de tamanho físico.

Alcance, visibilidade e conforto são problemas diferentes. Separe ações críticas das bordas, respeite safe areas em aparência **e hitbox** e mantenha perigos fora do dedo. Permita tamanho, posição, opacidade, controles invertidos para canhotos e perfis por tela. Resolva sobreposições por dono ou distância física, não pela ordem de desenho. Haptics confirma o toque, mas não mostra a borda do botão antes dele; combine com reação visual ao redor do dedo e som [I]. A Apple também pede feedback visual ao redor do dedo, com som e haptics ([Apple HIG, Game Controls, D](https://developer.apple.com/design/human-interface-guidelines/game-controls)).

Os estudos de toque **não** se somam: num estudo com 12 pessoas, o iPhone 3G gerou 150% mais mortes que o DS Lite e a conclusão foi 42% mais rápida no DS, com aparelhos muito diferentes ([Zaman, Natapov e Teather 2010, E](https://www.csit.carleton.ca/~rteather/pdfs/fp2010.pdf)). Em outro jogo, o toque foi melhor em dual-stick, e a mira por inclinação atrapalhou a navegação ([Teather, Roth e MacKenzie 2017, E](https://www.csit.carleton.ca/~rteather/pdfs/ec2017.pdf)). Em navegação por smartphone com jogo em outra tela, direções digitais foram precisas, mas exigiram mais atenção visual que o stick floating ([Baldauf et al. 2015, E](https://publications.ait.ac.at/en/publications/investigating-on-screen-gamepad-designs-for-smartphone-controlled/)). Em uma tarefa com 12 pessoas, botões reduziram movimentos fora da rota em 84–95% comparados às outras opções, enquanto tilt foi 2,8% mais rápido, e a preferência não seguiu uma só medida ([HCII 2022, E](https://www.yorku.ca/mack/hcii2022a.pdf)). Um estudo tipo Pong sugere que controle por **posição**, e não velocidade, pesou mais que a escolha entre touch e tilt ([Teather e MacKenzie 2014, E](https://www.csit.carleton.ca/~rteather/pdfs/IE2014.pdf)). Esse último só apoia câmera por arrasto **por analogia**.

Teste grips e mãos diferentes, portrait e landscape, capas, menus do sistema e vários tamanhos. Meça também alcance extremo, ações repetidas, hold contínuo e queixas por região do corpo. Um estudo com 12 pessoas em Subway Surfers viu quedas no EMG de músculos do polegar em 10 e 20 min e desconforto aos 30 min. Isso **não** prova lesão nem limite seguro ([Estudo de EMG em celular, E](https://pmc.ncbi.nlm.nih.gov/articles/PMC7045664)). Dê pausas e alternativas, permita interromper por dor e não diagnostique ninguém.

## Núcleo 5.4: assistências corrigem erros observados, não bugs

### Um pedido e um direito são consumidos na mesma transação

Um **pedido** é um press com ID; um **direito** diz que o personagem pode pular do chão, da parede, no ar ou cancelar uma ação. Consuma ambos, de uma só vez, antes que outro sistema rode. Gastar só o pedido deixa o coyote ativo; gastar só o coyote pode disparar o pulo duplo [I].

```text
press: adicionar {id, acao, instante, validade, direcao?, contexto}
tick:  atualizar contatos e descartar pedidos inválidos
       escolher par {pedido, direito} por contexto e prioridade
       se houver par: consumir pedido e direito, remover direitos conflitantes e agir UMA vez
```

Escolha relógio de jogo ou real, validade, prioridade e comportamento com pausa, hit stop, perda de foco, morte e troca de contexto. Um pedido repetido pode substituir o anterior; ações diferentes podem usar primeiro, último ou prioridade. Defina o que ocorre com dois comandos no mesmo tick; a ordem dos callbacks não pode decidir. Para um dash, talvez seja melhor guardar a direção do press; para um ataque com mira, talvez a direção da execução. Ambos exigem teste [I].

### Coyote time é uma janela de saída com uso único

Coyote time aceita o pulo logo **depois** de o apoio acabar. Os valores conhecidos dependem do jogo:

| Caso | Janela ou espaço | Evidência e cuidado |
|---|---:|---|
| Celeste | 0,1 s; timer renovado no chão e zerado no pulo | Código ([Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) |
| Psychonauts 2 | 0,20 s no chão; gravidade a 25% nos primeiros 0,15 s | Dev; a gravidade reduzida preserva a altura inicial ([Double Fine, Designing Raz's Jump, P](https://www.doublefine.com/news/devin-article-raz-jump)) |
| Limbo | Até 0,08 s | Medição externa; o trecho não detalha este método ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)) |
| Canabalt | 8 px extras do prédio; hitbox também deslocada | Janela **espacial**, dependente da velocidade ([Saltsman, Tuning Canabalt, P](https://www.gamedeveloper.com/design/tuning-canabalt)) |
| Dead Cells | Existe “just in time jump” | Valor não informado pela cobertura ([80.lv sobre Dead Cells, S](https://80.lv/articles/dead-cells-hidden-tricks-that-make-the-game-feel-fair)) |

O alcance horizontal extra é cerca de `vx·T`. Em queda normal, o corpo já perdeu `½gT²` e tem `vy=−gT`. Dobrar a janela **quadruplica** a queda [C]. Os 8 px de Canabalt equivalem a 80 ms a 100 px/s e 10 ms a 800 px/s, só pela extensão do prédio [C]. Substituir a velocidade vertical no pulo garante o impulso, mas não devolve a altura perdida; reduzir a gravidade limita essa perda. Reposicionar o corpo pode causar um salto visual ou atravessar algo. Se a altura deve ser estável, não some o impulso à velocidade de queda [I].

Crie o direito só em saída válida do chão, e guarde origem, velocidade da plataforma e tick limite. Psychonauts 2 estende essa ideia: ao sair de andar, trilho ou levitação, uma ação na janela pode seguir o **modo anterior**, com duração, velocidade mínima e ações próprias ([Double Fine, Designing Raz's Jump, P](https://www.doublefine.com/news/devin-article-raz-jump)). Um contato piscando em rampa ou emenda precisa ser corrigido; aumentar coyote time esconde a falha. Bloqueie ou adapte o direito após drop-down, queda de one-way, saída intencional de escada, knockback, lançamento, teleporte ou morte. Defina se o contato restaura o direito já ou só depois de uma separação real, para não recriá-lo na decolagem [I].

**As fontes sobre Celeste não fecham em 5 ou 6 frames.** O wiki, não aberto, diz cinco frames, enquanto `0,1×60=6` ([Wiki de Celeste, NA](https://celestegame.fandom.com/wiki/File:Wave_hyper.gif)). A simulação da mesma ordem de timer em float32 gerou 5 updates com `dt=0,0166667` e 6 com `1/60` [C: registrada nas notas, não repetida nesta redação]. Isso só mostra a sensibilidade às bordas; a build final não foi medida. Teste um N inteiro e cada press de −1 a N+1 ticks da saída, em rampas, plataformas, one-way, knockback, quedas e vários FPS.

### Input buffering guarda a intenção sem criar uma fila indesejada

O buffer aceita um comando **antes** que ele seja válido. Na DiGRA, Braid usa 0,23 s antes do pouso, enquanto SMB1 aceita 1–2 frames ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)). A SmashWiki descreve 10 frames em Brawl (informados como 1/6 s) e 9 em Ultimate (0,15 s na escala de 60 FPS usada pela fonte), além de um buffer de hold. São valores de uma wiki e não defaults ([SmashWiki, Buffer, S](https://www.ssbwiki.com/Buffer)). Em Celeste, é preciso pressionar **e manter** o botão antes do pouso ([Thorson, Celeste and Forgiveness, P](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)); a duração não está no arquivo lido, e o valor de 0,08 s **não foi confirmado**. Super Meat Boy ignora um novo pulo durante o atual. Limbo, ao manter o botão, repete cerca de 0,05 s depois do pouso; isso não é buffer de um toque ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)).

Uma fila pode **mudar a intenção**. A SmashWiki diz que, em Brawl, o primeiro pedido costuma vencer. Smash 4 usou prioridades, e um jab guardado podia virar ataque aéreo quando o personagem deixava o chão ([SmashWiki, Buffer, S](https://www.ssbwiki.com/Buffer)). Williams prefere que um novo comando substitua o guardado ([Williams, Combat Canceled, O de dev](https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design)). Uma análise da **demo** de Lies of P relata esquiva em direção diferente da desejada e defende guardar a intenção ([Margaris, demo de Lies of P, O](https://jmargaris.substack.com/p/dodging-in-the-lies-of-p-demo-kinda)). Essas regras têm objetivos diferentes. Compare inputs recuperados com ações **não desejadas**: medir só o sucesso favorece janelas longas demais [I]. Pulo curto guardado pode virar mínimo, cheio ou reproduzir o hold. Conte o hold a partir da decolagem, salvo regra explícita.

Evite ou reduza buffer em ritmo por timing, combate de leitura e compromisso, hitstun longo e ações contextuais no mesmo botão. Uma ação antiga não pode sair depois que a ameaça mudou. Em menu, foco perdido, teleporte ou troca de personagem, descarte o que for inseguro. Com hit stop, pausar o relógio preserva a chance; deixá-lo correr pode gastar a janela. Teste cada offset antes e depois da liberação, releases, duas ações no tick, troca de direção e câmera, FPS irregular e pedidos repetidos. **Cada ID deve gerar no máximo uma ação** [I].

### Corrija bordas e cantos com caminho livre e limite acumulado

Separe correção de cabeça, pé, dash, quina em top-down, degrau e mantle. Cada uma responde a outra intenção. Celeste corrige até 4 px ao bater no teto e em certos dashes; um dash horizontal em plataforma atravessável pode subir até 6 px. Para levantar sob o teto, o jogo desliza a 50 px/s em vez de teleportar. A velocidade contra uma parede pode ser guardada por até 0,06 s se a parede sair ([Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)). Tudo depende da resolução lógica de 320×180 px. Canabalt muda hitboxes para facilitar a chegada e a borda ([Saltsman, Tuning Canabalt, P](https://www.gamedeveloper.com/design/tuning-canabalt)). Monteiro também recomenda que o sprite possa superar a hitbox ([Monteiro, guia de platformers 2D, O técnica](http://higherorderfun.com/blog/2012/05/20/the-guide-to-implementing-2d-platformers/)). The Legend of Zelda (NES) alinha o personagem aos poucos a uma meia-grade de 8×8 px, segundo uma análise externa. O autor não lembra a velocidade exata da correção ([Gilbert, Deconstructing Zelda, M/S](http://troygilbert.com/deconstructing-zelda/movement-mechanics/)). Dead Cells ajuda o personagem a subir em bordas, mas a cobertura não dá limites ([80.lv sobre Dead Cells, S](https://80.lv/articles/dead-cells-hidden-tricks-that-make-the-game-feel-fair)).

```text
mover normalmente; só uma colisão elegível pede correção
validar intenção, estado, superfície, velocidade e lado
testar deslocamentos do menor ao maior, com caminho E destino livres
resolver empate por regra estável; se for ambíguo, não corrigir
aplicar uma vez, respeitar limite ACUMULADO por ação e recalcular contatos
```

Celeste checa só o destino ao corrigir o teto ([Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)). Em outra escala, um destino livre pode estar atrás de uma parede fina. **Faça sweep do caminho e teste o volume inteiro no fim** [I]. Limite separadamente altura, lateral e avanço. Quatro pixels por tick viram um trilho; use limite por tentativa e não apenas por tick. Dê suavização só à malha. Em perigos próximos, plataformas móveis, competição, rotas secretas e puzzles em que errar a quina é o desafio, marque exceções na geometria. Uma correção de chão pode recriar coyote sem querer; uma de dash pode aumentar a distância; um step-up pode cancelar o pulo. Teste cada lado, posição fora do limite, parede fina, teto, plataforma, velocidade, input contrário e FPS irregular. O debug precisa mostrar também as tentativas rejeitadas [I].

### Magnetismo precisa dizer o que muda e deixar o jogador recusar

Use nomes distintos. **Aquisição** escolhe um alvo. **Aceitação ampliada** aumenta alcance ou janela. **Snap** muda posição ou orientação de uma vez. **Atração ou warping** move durante um intervalo. **Fricção da mira** reduz sensibilidade. **Desvio do tiro** muda o projétil. Páginas e comunidades usam “magnetism” tanto para desviar tiros quanto para mover a mira ([Liu, Xu e Claypool, taxonomia de assistência, E](https://web.cs.wpi.edu/~claypool/papers/lag-taxonomy/ControlAssistance.html); [Halopedia, aim assist, S](https://www.halopedia.org/Aim_assist)). O resumo não aberto de um estudo da CHI 2014 indica técnicas que foram bem no estande de tiro e pioraram em jogo com elementos reais ([Estudo CHI 2014 sobre aim assist, registro, NA](https://www.springermedizin.de/doi/10.1145/2556288.2557308)). Isso é pista, sem magnitudes.

Psychonauts 2 busca postes e bordas, escolhe uma parábola e desliga o controle aéreo por pouco tempo. A área depende também da câmera, o que ajuda quem percebe mal a distância. Parado na borda, com stick totalmente inclinado, o jogador recebe **cerca de 80%** da velocidade máxima de corrida, sem ser puxado ao alvo ([Double Fine, Designing Raz's Jump, P](https://www.doublefine.com/news/devin-article-raz-jump)). Em Celeste, uma parede pode aceitar um salto com folga de até 2 px. Thorson lembra 5 px para o super wall jump, mas o código publicado usa uma sonda de 3 px para os dois ([Thorson, Celeste and Forgiveness, P](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html); [Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)). Essa divergência continua aberta.

Elimine alvos bloqueados, inalcançáveis, perigosos ou contrários ao input **antes** de pontuar distância, intenção, prioridade e continuidade. Use histerese, mas permita um input forte para outro alvo. Verifique caminho e espaço de chegada, não só linha de visão. Limite deslocamento, rotação, velocidade, aceleração e duração. Reduza a força quando o jogador resiste; pare na distância correta, não no centro do alvo. Um lunge não pode somar alcance escondido do movimento e da hitbox ao balanceamento. Desative ou reduza em grupos densos, aliados, perigo, PvP, recuo e jogos cujo desafio é medir distância. Mostre e teste outra forma de escolher o alvo [I].

Para **aim assist**, valide o stick ou toque sem ajuda antes de introduzir fricção, movimento da mira ou desvio. Meça acerto, erro de seleção, rotação adicionada, tempo sem controle e ação **contrária** ao input, com alvos cruzados, cobertos, móveis, pequenos e dentro do grupo. Separe configuração por dispositivo e ofereça força e desligamento. No PvP, informe a regra; a autoridade valida alvo e linha de visão, nunca a posição corrigida do cliente [I].

### Perdoe a causa do erro e teste as interações

Uma assistência pode converter uma ação, guardar velocidade, reduzir a hitbox ou melhorar o feedback. Em Celeste, a velocidade de um wall jump pode substituir um climb jump dentro de **0,2 s**, com devolução da stamina gasta ([Thorson, Celeste and Forgiveness, P](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html); [Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)). Uma revisão diz que Disc Room só ativa hitboxes letais depois de um atraso de até 50 ms, um dado secundário ([Pichlmair e Johansen, survey 2020, E](https://arxiv.org/pdf/2011.09201)). A escolha começa na causa: para **cedo**, buffer ou conversão; **tarde**, coyote ou contexto guardado; **quase certo no espaço**, hitbox, janela ou correção; **direção ambígua**, captura da intenção; **não vi**, câmera ou sinal. Contato, frame ou autoridade errados precisam ser corrigidos, não escondidos [I]. A revisão chama de **streamlining** o apoio que faz a ação acompanhar a intenção, separado de tuning e juicing ([Pichlmair e Johansen, survey 2020, E](https://arxiv.org/pdf/2011.09201)).

| Par perigoso [I] | Falha típica | Regra a testar |
|---|---|---|
| Buffer + coyote | Um press pula no pouso e outra vez no grace | Mesmo ID gera uma ação; direitos conflitantes acabam na decolagem |
| Coyote + pulo duplo | Pulo tardio gasta carga aérea | Dentro da janela, use chão; fora dela, ar |
| Buffer + pulo duplo | Pulo aéreo impede guardar para o pouso | Aéreo imediato, pouso previsto ou hold: regra explícita |
| Buffer + altura variável | Um tap vira pulo cheio | Guardar release ou escolher altura mínima |
| Coyote + wall jump | Ação vem da superfície errada | Contato, intenção e recência definem prioridade |
| Coyote + drop-down/plataforma | Queda intencional vira pulo ou velocidade dobra | Guardar o motivo da saída; aplicar a velocidade guardada uma vez |
| Canto + coyote/dash | Recria o direito ou estende o dash | Só uma transição válida e limite acumulado |
| Snap + correção | Dois sistemas puxam o corpo | Um dono por tick e limite total |
| Magnetismo + buffer | Muda de alvo na execução | Travar alvo no press ou revalidar, com feedback |
| Ground snap + pulo/rampa | O jogo prende a decolagem | Suspender snap até separação segura |
| Hit stop + buffer/coyote | Janela fica infinita ou evapora | Relógio e limite explícitos |
| Direção guardada + cancel | A esquiva sai para o lado errado | Capturar ou revalidar a direção por ação |
| Conversão + troca de estado | Reembolsa ou dispara duas vezes | Transação única e idempotente |
| Assistência + rede | Cliente e servidor gastam direitos diferentes | IDs, ticks e mesma prioridade, com perda e jitter |

Ligue as assistências sozinhas, em pares e juntas. Sempre cubra estes trios: **buffer × coyote × pulo aéreo**, **dash × coyote × rampa** e **correção × snap × plataforma móvel**. Registre também os falsos positivos: ações executadas sem intenção. Uma dissertação de 2026 comparou jogos sem ajuda, com ajuda invisível e com ajuda visível. A habilidade percebida foi, em média, 5,5, 5,5 e 5,63. A versão invisível mudava **também** gravidade e queda, e a amostra final não foi localizada ([Dissertação de 2026, Staffordshire, E fraco](https://gradex.staffs.ac.uk/wp-content/uploads/2026/04/5594_Assistance-in-Games-Emphasis-Games-Development-Project-Dissertation-Ryan-Lusty.pdf)). Portanto, não prova que assistência invisível aumenta habilidade nem isola coyote time. Antes de explicar a ajuda, pergunte o que a pessoa tentou, esperava e percebeu.

## Núcleo 5.5: feedback explica causa e resultado antes de impressionar

### A evidência favorece hierarquia, não amplificação

Não existe definição única de **game feel** ou **juice**. Um survey com mais de 200 fontes separa *physicality* (ajustada por tuning), *amplification* (por juicing) e *support* (por streamlining) ([Pichlmair e Johansen, survey 2020, E](https://arxiv.org/pdf/2011.09201)). Este relatório adota um vocabulário operacional [I]. **Feedback** informa causa, estado ou resultado. **Juice** amplifica esse sinal. **Polish** torna a execução coerente, sem precisar amplificar. **Hit stop, knockback e recoil de mira deixam de ser só juice quando mudam tempo, posição ou regras**: viram mecânica e precisam de balanceamento. *Lushness*, o enfeite visual não interativo, é outra coisa ([Meiners et al., FDG 2025, E](https://publikationen.bibliothek.kit.edu/1000180225/158028424)).

| Estudo | Resultado | Limite |
|---|---|---|
| Kao 2024; action RPG; n=678 e n=1.699 | Amplificação uniforme: competência −0,43 e effectance (sensação de causar efeitos) −0,19. Feedback dependente de sucesso: competência +0,45, effectance +0,26 e curiosidade +0,29 (coeficientes não padronizados, escala de 7). Nenhum efeito direto em prazer ou tempo voluntário | Um jogo. **A oclusão é uma explicação proposta, não testada isoladamente** ([Kao et al. 2024, E](https://publikationen.bibliothek.kit.edu/1000171104/152952099)) |
| Kao 2020; action RPG; N=3.018 | None e Extreme ficaram abaixo de Medium e High | Só resumo; os níveis não formam uma escala universal ([Kao 2020, E-resumo](https://doi.org/10.1016/j.entcom.2020.100359)) |
| Juul e Begy; match-3; n=46 | Nada foi significativo (qualidade: p=0,20; pontuação: p=0,12) | Não prova que juice ajude nem que atrapalhe ([Juul e Begy 2016, E](https://www.jesperjuul.net/text/juiciness.pdf)) |
| Hicks 2019; n=40 e n=32 | Apelo visual subiu; competência só mudou em certas condições | Só resumo ([Hicks et al. 2019, E-resumo](https://doi.org/10.1145/3311350.3347171)) |
| Singhal e Schneider; Breakout no celular; n=38 | **Ter** háptica ajudou; mais háptica quase não superou menos | Página do laboratório, via resumo; um jogo ([Singhal e Schneider 2021, E via resumo](https://uwaterloo.ca/haptic-experience-lab/projects/juicy-haptic-design-vibrotactile-embellishments-can-improve)) |
| Meiners 2025; platformer; n=31 | Apelo subiu; sem diferença detectada em imersão, competência e carga cognitiva | Mede lushness, **não** juice ([Meiners et al., FDG 2025, E](https://publikationen.bibliothek.kit.edu/1000180225/158028424)) |
| Lin 2022; comentários da Steam | Hit stop, coerência sonora e câmera apareceram como possíveis influências | Observacional, em chinês, com poucos jogos. O resumo fala em 19 features; a tabela final, em 15 ([Lin et al. 2022, E observacional](https://arxiv.org/pdf/2208.06155)) |

Os dois estudos de Kao não se contradizem necessariamente: um varia níveis gerais e o outro testa amplificação uniforme que cobria outros efeitos. **O texto de 2024 parece ter um erro.** Ele usa 6,17–10,18 min como tempos voluntários, mas a Tabela 2 mostra esses números como desvios-padrão. As médias são 13,31 (controle), 14,76 (maior condição) e 13,86 min (geral) ([Kao et al. 2024, E](https://publikationen.bibliothek.kit.edu/1000171104/152952099)). Não reutilize essa faixa nem o ganho de 10,8% calculado a partir dela [I]. A ideia de que um jogo mais juicy é mais divertido aparece como opinião, citada por Hicks ([Hicks et al., DiGRA 2018, E](https://dl.digra.org/index.php/dl/article/view/936)); os estudos acima não a sustentam como regra.

Antes de criar efeitos, classifique cada evento [I] por **importância, urgência, frequência, autoria, certeza, valência e necessidade para a decisão**. Esses eixos não são sinônimos: um level up é importante e pode esperar; um passo atrás do jogador pode ser baixo e urgente. A Riot pede atenção proporcional à importância e VFX fiel à hitbox, no contexto de um MOBA competitivo ([Riot, Clarity in League, P via resumo](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/)). Em Returnal, a háptica mais forte ficou para ameaças e armas maiores, o que preserva espaço para picos ([Housemarque sobre Returnal, P](https://blog.playstation.com/2021/05/13/how-housemarque-created-returnals-immersive-dualsense-controller-effects/)). O Android recomenda háptica muito sutil em eventos frequentes ([Android, princípios de háptica, D](https://developer.android.com/develop/ui/views/haptics/haptics-principles)). **Reserve dinâmica:** se o ataque comum já usa o teto, o chefe não tem para onde crescer. Diferencie primeiro por forma, direção, ritmo e timbre, e só depois por força. Quando um evento se repete, reduza brilho, cauda e shake, não a confirmação [I].

### Um evento, um t0 e várias camadas

`t0` é o contato que o jogador entende, não o instante em que o código criou um efeito. Crie **um evento** com `id`, instante, posição, normal, direção, material, força, autor, alvo e resultado. Cada camada assina esse evento, porque efeitos que disparam outros em cadeia somam atrasos. Os inícios se juntam em t0, mas os **picos não precisam coincidir**: o transient sonoro é imediato, a câmera pode chegar ao pico depois e a poeira continua [I].

| Fase [I] | Corpo e mundo | VFX | Câmera e UI | Som e háptica | Erro comum |
|---|---|---|---|---|---|
| **Anticipation** | Pose, direção, peso | Trail ou carga discreta | Enquadramento, se preciso | Whoosh, carga ou queda | Atrasar o controle para “dar peso” |
| **Contact** (t0) | Pose mais legível | Spark ou flash curto | Kick ou confirmação | Transient e pulso | Camadas em eventos diferentes |
| **Reaction** | Alvo cede, resiste ou bloqueia | Direção e material | Shake decai | Body e textura | Mesma reação para hit e bloqueio |
| **Aftermath** | Recuperação e marcas | Cauda de baixa prioridade | Volta à base | Tail ou silêncio | Cauda esconde a próxima decisão |

Num contato **previsível** (marcador de animação, ritmo), envie cada canal antes, descontando sua latência: `t_envio = t0 − L_canal`. Num contato **imprevisível**, dispare tudo no mesmo tick e reduza as latências. Atrasar o canal rápido para alinhá-lo ao lento piora a resposta. Separe **“ataquei” de “acertei”**: o input aceito pode responder já, mas a confirmação depende do contato. Se ambos soarem iguais, o jogador não distingue o resultado [I].

Há vários caminhos para comunicar peso. Wohlwend descreve a combinação de câmera próxima, shake e vibração em The Last of Us Part II. Na análise externa dele, God of War (2018) **reduz** o shake para manter os alvos legíveis e compensa com áudio, arcos, reações e hit stop ([PlayStation Blog, impacto em combate, P/O](https://blog.playstation.com/?p=370399)). Tokuda, de Monster Hunter, diz que a demora das armas pesadas precisa virar satisfação ao acertar, com movimento que permita se posicionar ([PlayStation Blog, impacto em combate, P/O](https://blog.playstation.com/?p=370399)). **Parte do impacto vem da decisão antes do golpe.** Song acrescenta que efeitos não salvam uma animação fraca e que o alvo precisa reagir ([Song 2005, P/O](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games)). Contenção também funciona. Em Limbo, os passos perdem volume durante o movimento contínuo e o recuperam quando o menino para, com variação total de cerca de 15 dB ([Entrevista com Andersen, Limbo, P via resumo](https://designingsound.org/2011/08/01/limbo-exclusive-interview-with-martin-stig-andersen/)). Em Florence, montar balões de fala fica mais fácil conforme a intimidade cresce, então o próprio gesto carrega o significado ([Wong sobre Florence, P via resumo](https://www.milanote.com/the-work/lead-designer-of-monument-valley-deconstructs-his-latest-game-florence)).

| Contexto [I] | Priorize | Onde o exagero quebra |
|---|---|---|
| Ação e brawler | Contato, alvo, peso e pausas por corpo | Multidão, multi-hit e golpes básicos |
| Shooter e competitivo | Direção, confirmação, ameaça e mira estável | Shake, flash, sons iguais e vantagem cosmética |
| Platformer de precisão | Resposta, bordas e estado do movimento | Câmera instável; deformação confundida com colisão |
| Puzzle | Causa, cadeia e erro | A cascata atrasa ou esconde a próxima jogada |
| Horror, narrativa e jogo calmo | Silêncio, contraste, gesto e tom | Recompensa festiva; aviso constante elimina a tensão |
| Simulação realista | Material, massa e reações coerentes | Squash, flash e pausas chamam atenção para o truque |
| Ritmo | Relógio de áudio, julgamento e calibração | Hit stop global tira o jogo da música |
| VR | Câmera estável, som, háptica e reação no mundo | Qualquer movimento imposto à cabeça |

### Hit stop muda o relógio do combate

**Hit stop** costuma pausar objetos específicos; **freeze frame** para a tela ou o jogo ([Pichlmair e Johansen, survey 2020, E](https://arxiv.org/pdf/2011.09201)). Daniels separa pausa de slowdown ([Daniels 2007, O de dev](http://lowfierce.blogspot.com/2007/03/why-some-games-feel-better-than-others.html)). Song acha que a pausa funciona melhor na pose de impacto mais legível. Em Kingdom Under Fire, lâminas leves pausavam o atacante, enquanto armas pesadas atravessavam o alvo **sem travar** ([Song 2005, P/O](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games)). Segundo a coluna de Sakurai em tradução de fãs, em Smash atacante e vítima param pelo mesmo tempo, com modificadores e teto. O teto importa em partidas com vários jogadores, porque um terceiro pode atacar quem está parado. **A hurtbox não vibra com o visual** ([Sakurai, coluna traduzida por fãs, P traduzido, via resumo](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/)). Os valores abaixo mostram variedade; não são padrões.

| Caso | Valor | Cuidado |
|---|---|---|
| Nuclear Throne; 30 fps, 320×240 | 10–20 ms | Entrevista citada por terceiro. É menos que um frame de 33,3 ms, e a implementação não é explicada ([Infovore, entrevista com Nijman, P citado por S](https://infovore.org/tag/feel/)) |
| Celeste, início do dash | `Freeze(.05)` | Não vem de um hit; a função não está no arquivo lido ([Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) |
| Jogos de luta analisados pelo autor, 60 fps | Leve ≈9, médio ≈11 e forte ≈13 frames (150/183/217 ms); nos SF2 antigos, ≈14 para qualquer força (233 ms) | Medição da comunidade, com amostra não definida ([Sonic Hurricane, O/S via resumo](https://sonichurricane.com/?p=1043)) |
| Smash Ultimate, fórmula básica | `floor(dano×0,65+6)` frames antes dos modificadores; tetos na série: 20 frames em Melee e 30 de Brawl em diante (≈333 e 500 ms a 60 fps), com exceções | Wiki comunitária, via resumo; a fórmula completa não foi reconstruída ([SmashWiki, Hitlag, S via resumo](https://www.ssbwiki.com/Hitlag)) |
| Rivals of Aether | Pausa base, crescimento com o dano do alvo e pausa extra só no alvo, que pode ser negativa | Documentação do Workshop; mostra uma **estrutura**, não números ([Rivals of Aether, Workshop, D](https://rivalsofaether.com/hitbox-grid-indexes/)) |

O único teste de duração encontrado usou 0–0,7 s, em 8 níveis, com 15–16 pessoas por cena; a amostra da segunda fase não foi informada. Em duas cenas, as respostas agradáveis tiveram médias de 0,37 e 0,39 s ([Tomizawa e Ishikawa, SCITEPRESS 2024, E via resumo](https://www.scitepress.org/publishedPapers/2024/124614/pdf/index.html)). **Não use cerca de 0,4 s como ideal.** A amostra era jovem e pequena, uma figura indica 24 fps, e o contexto não era de combate rápido.

| Tipo de pausa [I] | Bom para | Custo |
|---|---|---|
| Freeze global | Single-player, evento raro e curto | Para ameaças e ritmo; pode parecer queda de frame |
| Slowdown global | Finalização e leitura de uma ação grande | Altera física, áudio e controle por mais tempo |
| Por entidade | Melee, coop e luta | Relógios relativos e colisões mais complexos |
| Assimétrica | Arma presa, vítima resistente ou alvo leve | Muda vantagem e punição |
| Só visual | Online, competitivo e eventos frequentes | O visual se separa da hitbox e precisa recuperar o atraso |
| Nenhuma | Projétil, horda, corte limpo ou jogo fluido | Outras camadas precisam confirmar o contato |

Defina se param atacante, vítima, projétil, outros inimigos, câmera, VFX e timers de regra. Áudio, háptica e menus normalmente ficam em relógio próprio. **Pausas simultâneas usam o maior valor, não a soma.** A 60 fps, cinco alvos com 6 frames cada dão 500 ms somados ou 100 ms pelo máximo. Oito hits de 4 frames em sequência somam cerca de 533 ms, mesmo que cada um pareça leve [C]. Nesse caso, pause só no primeiro ou no último hit, faça uma pausa por **ataque** ou limite o tempo parado por janela. Calcule também a vantagem: se o atacante para por `dA` e a vítima por `dV`, a dele muda em `dV − dA` [C]. Revise DPS, hitstun, i-frames e punições [I].

```text
ao confirmar contato c:
    se c.id já foi processado: sair
    d = limitar(base + ganho·força_normalizada, mínimo, máximo)
    autor.pausa  = max(autor.pausa,  d·escala_autor)
    vítima.pausa = max(vítima.pausa, d·escala_vítima)
    publicar feedback(c)                // relógio próprio

por tick: amostrar input sempre         // a pausa não bloqueia a leitura
    consumido = min(entidade.pausa, dt); entidade.pausa −= consumido
    simular(entidade, dt − consumido)   // se só houver ticks inteiros, arredonde ao criar
```

Durante a pausa, continue lendo press, release e direção. Se o buffer contar tempo real, a pausa pode consumir a janela; em tempo local, pode executar uma intenção antiga; um modelo híbrido precisa de limite. Dano bruto costuma ser uma entrada ruim em RPG, porque cresce com o nível: considere dano relativo, classe do golpe, massa e resultado. **Nunca pause o mundo autoritativo por um hit comum.** Em multiplayer, escolha entre pausa só visual, pausa por entidade igual para todos e pose mantida sem parar o movimento. Com pausa visual `d` recuperada em `c`, a animação roda a `1 + d/c`: 50 ms recuperados em 100 ms exigem **1,5×** [C]. Limite o desvio da hitbox e evite essa opção se a pose orienta uma defesa precisa. Deixe morte e recompensa para a confirmação e use IDs para não repetir efeitos após correções [I]. Um resumo de palestra da NetherRealm, não aberta, descreve a recriação de efeitos em rollback; essa tolerância só vale para VFX e áudio, nunca para regras ([Edgegap sobre rollback da NetherRealm, S](https://edgegap.com/blog/game-backend-deep-dive-mortal-kombat-x-injustice-2-rollback)).

### Shake pertence à pose final, nunca à base

Eiserloh sugere trauma de 0 a 1, queda linear e intensidade igual a `trauma²` ou `trauma³`. Recomenda ruído contínuo, preservação da câmera base, translação com rotação em 2D e só rotação em 3D. Pede muito cuidado em VR. São preferências do autor, sem teste com usuários ([Eiserloh, Juicing Your Cameras, GDC 2016, P/O](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Eiserloh_Squirrel_JuicingYourCameras.pdf)). A escolha da potência **muda a duração percebida**. Para traumas de 0,3/0,6/0,9, o quadrado dá 9/36/81% e o cubo, 3/22/73%. Com queda linear, a amplitude chega à metade em 50%, 29,3% e 20,6% do tempo para potências 1, 2 e 3 [C]. Ao mudar a potência, reajuste a queda.

```text
trauma[cat] = min(teto[cat], 1 − (1 − trauma[cat])·(1 − entrada))   // satura sem depender da ordem
por frame: trauma[cat] = max(0, trauma[cat] − queda·dt_câmera)
           offset = soma de amplitude·trauma^p·ruído(semente_por_eixo, tempo·frequência)
           pose_final = combinar(pose_base, limitar(offset)·ajuste_do_usuário)
```

Valores aleatórios por frame mudam de aspecto com o FPS: a 120 FPS, há o dobro de posições por segundo em relação a 60. Use ruído no tempo e mantenha sua frequência bem abaixo de metade do FPS mínimo. Para um visual de glitch, use sample-and-hold em Hz. **O ruído Perlin comum vale zero em coordenadas inteiras**, portanto comece em pontos fracionários e confira a saída. Em 3D, translação move mais os objetos próximos e pode atravessar paredes; rotação em pitch e yaw desloca a mira; roll preserva o centro, mas inclina o horizonte. Nenhuma opção garante conforto [I].

Um **kick direcional** comunica melhor a origem do golpe que ruído puro. Em uma mola crítica partindo do repouso, `J = e·ω·pico` define o tamanho do impulso, e o pico chega em `1/ω` [C]. A atualização exata é `c = v + ωx`, `x₁ = (x + c·dt)e^(−ω·dt)` e `v₁ = (v − ωc·dt)e^(−ω·dt)`. As notas registram resultado igual nos mesmos instantes com 30, 60, 144 e 1.000 passos/s. A 30 e 60 FPS, porém, um pico contínuo de 6,0 apareceu como 5,907, porque caiu **entre dois frames**. Escolha se o kick representa força recebida, recuo ou reforço do golpe, sem misturar sentidos em eventos parecidos [I]. Em Nuclear Throne (30 fps e 320×240), o disparo da pistola move a câmera 6 px para o lado oposto da mira e acrescenta 4 ao shake, segundo a entrevista citada ([Infovore, entrevista com Nijman, P citado por S](https://infovore.org/tag/feel/)). São valores daquele jogo.

Separe **mira real, recoil de gameplay e shake visual**. Com shake em yaw, retículo fixo no centro e tiro calculado sem shake, o erro é `erro_px = (largura/2)·tan(shake)/tan(FOVh/2)`. Em 1920 px, 0,5° dá cerca de **8,4 px com FOVh de 90° e 31,3 px com 30°** [C]. Reduza ou zere o shake no zoom, ou projete o retículo na mira real. Para evitar drift, some o offset uma vez por frame. Se a engine obrigar você a gravar a pose, retire-o **antes** de qualquer sistema ler a câmera e garanta a limpeza em morte, pausa, troca de câmera e erro [I].

### Deformação, recoil e flash precisam respeitar a colisão

Lasseter trata **volume constante** como base de squash and stretch. A deformação acompanha o movimento, e o timing comunica massa ([Lasseter, SIGGRAPH 1987, P](https://www.ics.uci.edu/~fowlkes/class/ics162/exercises/lasseter.pdf)). Para escala `s` em um eixo, use `1/s` no outro em 2D ou `1/√s` nos outros dois em 3D. Com `s=0,7`, as compensações são ≈1,429 e ≈1,195 [C]. É uma regra para materiais incompressíveis, não para todo estilo. Deforme um **pivô visual separado do collider**: nos pés para pousos, no ponto de contato para golpes. Confira sockets, sombras e efeitos presos a ele. Animar `u` em `s=e^u` impede escala negativa [I].

Curvas com duração fixa servem quando o fim é conhecido. Molas servem quando o alvo muda e a velocidade precisa ser preservada. Partindo do repouso e com alvo fixo, uma mola subamortecida (`0<ζ<1`) ultrapassa o alvo em `exp(−ζπ/√(1−ζ²))`: 37,2%, 16,3% e 4,6% para `ζ=0,3`, `0,5` e `0,7` [C]. Isso pode funcionar em algo elástico e parecer erro em UI precisa, mira ou metal. Ease-in logo após o input pode parecer lag. Ao interromper uma curva, parta do valor **e da velocidade** atuais [I].

| Recurso [I] | O que pode mudar | Regra |
|---|---|---|
| Recoil visual | Arma, mãos, pose ou câmera | Não altera o tiro nem a colisão |
| Recoil de mira | Direção real do próximo tiro | Previsível, controlável e balanceado |
| Reação no lugar | Pose ou osso, com a raiz parada | Útil quando a posição é crítica |
| Knockback | Posição e velocidade reais | É mecânica: trate bordas, massa, combo e rede |
| Knockback visual | A malha sai e volta ao corpo | Limite o desvio; não mostre um alvo ou defesa falsos |
| Scale pop | Destaque, não causa nem direção | Mantenha fixos a área clicável e o texto legível |
| Flash e cor | Resultado ou estado | Flash local e curto; junte forma, ícone, som ou texto |
| Trail | Trajetória **real** da parte certa | Sem ligar teleportes nem sugerir que a hitbox continua ativa |

Um alvo pesado não precisa voar. Ele pode mostrar o contato com pose pequena, som, poeira ou marca, e um chefe pode **registrar** o hit sem ser interrompido. Direção, contato e reação devem contar a mesma história. Não empurre o jogador só por efeito: isso muda precisão e risco [I].

### Partículas mostram contato e resultado antes do material

A primeira camada mostra **onde, para onde e o que aconteceu**. A segunda mostra o material e a terceira, as consequências, que saem primeiro sob carga. Veja a camada essencial isolada, em um frame e em escala de cinza. Se acerto e bloqueio parecem iguais, mais partículas não resolvem [I]. A hipótese de oclusão em Kao 2024 sustenta o cuidado, sem provar uma densidade ideal ([Kao et al. 2024, E](https://publikationen.bibliothek.kit.edu/1000171104/152952099)). Em BlazBlue Centralfiction, segundo Lin, golpes de impacto usam um spot e armas cortantes acrescentam um efeito direcional ([Lin et al. 2022, E observacional](https://arxiv.org/pdf/2208.06155)). É um exemplo de linguagem visual, não regra de gênero.

Use silhueta para o resultado, direção para força, normal ou saída, e duração compatível com o intervalo entre eventos. Teste contraste sobre o fundo real e soft particles no contato, porque começar com alpha zero parece atraso. Para ricochete, use `r = v − 2(v·n)n`, com `n` unitário; isso não descreve sangue ou penetração. Se faltar uma normal confiável, use um efeito sem direção em vez de inventar uma. Com `r` emissões/s e vida média `L`, espere `N ≈ r·L` partículas. Vinte hits/s, com 12 partículas por hit e vida de 0,5 s, dão **cerca de 120** [C]. **Esse número não mede overdraw.**

Poucas partículas grandes com alpha também podem gerar muito overdraw. A Imagination recomenda reduzir a quantidade e aproximar as malhas da parte opaca em GPUs PowerVR ([Imagination, partículas em PowerVR, D via resumo](https://docs.imgtec.com/performance-guides/graphics-recommendations/html/topics/optimal-particle-rendering-on-powervr.html)). Estime `área desenhada com sobreposições / área da tela` e meça a GPU. Pooling evita custos de criação, mas **não reduz overdraw, shader ou simulação**. Reinicie todo o estado ao reutilizar o objeto. Se o pool encher, Nystrom sugere ignorar uma partícula nova, mas talvez interromper o som mais baixo ([Nystrom, Object Pool, O técnica](https://gameprogrammingpatterns.com/object-pool.html)). Reserve espaço para avisos essenciais e corte primeiro aftermath, depois detalhe, número e tamanho e, por fim, efeitos distantes. Não corte um perigo distante que ainda pode atingir o jogador. Ao agrupar hits, preserve o resultado por alvo [I].

### Som confirma o contato em camadas com funções diferentes

O **transient** marca o contato; o **body** sugere massa e material; a **tail** mostra espaço e consequência [I]. Retire o silêncio inicial do arquivo. Teste em alto-falante pequeno, porque ele pode não reproduzir os graves. Varie mais o body e a textura que a assinatura do evento e evite repetir a última amostra. Doze audio designers entrevistados pedem variação, coerência e cuidado com fadiga. Um descreve o golpe pesado como whoosh, breve queda sonora e impacto ([Hicks, Rogers et al. 2024, Juicy Audio, E qualitativo](https://eprints.staffs.ac.uk/8527/1/3677084.pdf)). **A queda só cabe se não atrasar a resposta.** Pitch crescente precisa de regra, teto e fim comunicados; `2^(n/12)` converte semitons em razão [C]. Se a velocidade de reprodução controla o pitch, subir o tom também encurta a amostra. Em Peggle Blast, o recurso criou variação sem arquivos novos ([Equipe de áudio de Peggle Blast, P via resumo](https://www.audiogang.org/realtime-synthesis-for-sound-creation-in-peggle-blast/)). Em Candy Crush, um autor externo ouviu um semitom a mais por linha extra ([Belcher sobre Candy Crush, O via resumo](https://www.gamedeveloper.com/audio/why-candy-crush-saga-is-so-engaging---an-audio-breakdown)). São exemplos, não ganho comprovado de impacto.

A prioridade sonora deve considerar perigo, autoria, urgência e se a informação é essencial antes de volume e distância. A equipe de Overwatch achou HDR audio insuficiente, porque favorece o som mais alto. O jogo estima ameaças por atenção, tiros e distância, destaca as maiores e reduz as outras ([PC Gamer sobre o áudio de Overwatch, P em matéria S](https://www.pcgamer.com/how-overwatch-uses-sound-to-pinpoint-threats-you-cant-see/)). Defina limites por tipo, agrupe hits simultâneos, reserve vozes e corte tails antigas antes do ataque essencial. Ducking não deve pulsar em todo tiro nem esconder voz ou ameaça. Silêncio funciona como contraste se outra camada mantiver a confirmação [I].

Os efeitos de som sobre peso dependem do contexto. Em Takashima 2018, sons agudos fizeram objetos parecerem mais leves que sons graves, e volume não mudou o peso percebido ([Takashima 2018, E-resumo](https://doi.org/10.1177/0301006618808937)). Só o resumo foi lido. Um trecho não aberto de revisão da ICAD parece incluir volume; **a divergência não foi resolvida**. Com retorno de força, sons mais agudos ou com decay curto tenderam a parecer mais rígidos, mas a presença do toque mudou alguns resultados. O primeiro experimento teve **8** pessoas ([Liu et al. 2016, E](https://pmc.ncbi.nlm.nih.gov/articles/PMC5130246/)). Trate “grave = pesado” como hipótese para testar.

| Sincronia | Faixa no contexto | O que ela não define |
|---|---|---|
| ITU-R BT.1359-1; TV | Detecção: som 45 ms adiantado ou 125 ms atrasado. Aceitação: 90 ms adiantado ou 185 ms atrasado | Resposta de um jogo ([ITU-R BT.1359-1, D](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf)) |
| Love 2013; 28 pessoas | Pontos de simultaneidade com vídeo primeiro, entre 20 e 87 ms; a ordem temporal deu resultados diferentes e muitas exclusões | Atraso sonoro ideal ([Love et al. 2013, E](https://pmc.ncbi.nlm.nih.gov/articles/PMC3549984/)) |
| Kaaresoja 2014; botões virtuais de celular | Picos após o toque: tato 5 ms, som 19 ms e imagem 32 ms. A qualidade caiu em 70–100 ms para tato e som e em 100–150 ms para imagem | Limite para golpes ou controles comuns; só resumo ([Kaaresoja et al. 2014, E-resumo](https://doi.org/10.1145/2611387)) |

A norma da ITU usa sinais opostos à convenção comum nos estudos. Por isso, a tabela diz “adiantado” e “atrasado”. **Não acrescente 38 ou 70 ms porque um estudo encontrou um ponto médio.** Meça da imagem no display ao som do alto-falante ou fone, com média e jitter, porque uma chamada de API não mede a saída [I].

### Háptica expressa uma intenção, não dois números de motor

Defina clique, pancada, recuo, textura ou aviso e adapte a intenção ao aparelho. No XInput, o motor esquerdo é de baixa frequência, o direito é de alta, e cada valor vai de 0 a 65.535 ([Microsoft, XINPUT_VIBRATION, D](https://learn.microsoft.com/en-us/gaming/gdk/docs/reference/input/xinputongameinput/structs/xinput_vibration)). Isso **não** forma um equalizador, e valores iguais não causam sensações iguais. As notas da TI também divergem:

| Nota da TI | Início ou resposta | Parada ou cuidado |
|---|---|---|
| 2012 | ERM 50–100 ms; LRA 40–60; piezo normalmente menos de 15 | Promove piezo. O dado do ERM vai até 90% da aceleração nominal ([TI 2012, D de fabricante](https://www.ti.com/lit/pdf/slyt483)) |
| 2016 | LRA cerca de 10 ms; ERM 20–50 até a intensidade desejada, mesmo com overdrive | LRA pode levar até 300 ms para parar, ou cerca de 10 com frenagem ativa ([TI 2016, D de fabricante](https://ti.com/lit/pdf/ssztap9)) |

Métodos e motores diferem, então **meça o aparelho real**. Pulsos menores que o tempo de resposta podem falhar, mas alongá-los pode transformar clique em zumbido. No Android, o clique de tecla sugerido tem 10–20 ms, e o atuador ainda pode vibrar 20–50 ms depois de um sinal de 20 ms. A plataforma prefere **nenhuma** háptica ao zumbido para resposta ao toque, com possível exceção para alertas que precisam chamar atenção ([Android, princípios de háptica, D](https://developer.android.com/develop/ui/views/haptics/haptics-principles)). Esses valores não servem para todo impacto. A Apple pede coerência, teste e opção de desligar, e avisa que vibração pode interferir em câmera, giroscópio e microfone ([Apple HIG, haptics, D](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)). No Core Haptics, verifique o suporte e trate paradas e reinícios do motor ([Apple, preparar Core Haptics, D](https://developer.apple.com/documentation/corehaptics/preparing-your-app-to-play-haptics)).

Use envelopes próprios, prioridades e mistura com limite. Zere a saída ao pausar, morrer, perder foco e trocar de controle; se desconectar, limpe os eventos e descarte as novas saídas. Dê **ritmos diferentes**, não só forças, e teste confusões durante o jogo. Háptica e áudio devem compartilhar evento e começo, mas não precisam durar o mesmo. Não converta música ou fala diretamente em vibração [I]. Returnal orienta o dash para um lado do controle e varia o pouso conforme a força. O alt-fire pronto recebe pulso, imagem **e** som. O meio curso do gatilho foca a mira, e o curso completo ativa o alt-fire ([Housemarque sobre Returnal, P](https://blog.playstation.com/2021/05/13/how-housemarque-created-returnals-immersive-dualsense-controller-effects/)). Resistência, vibração no gatilho e rumble são recursos diferentes. Se a resistência separa comandos, ofereça outro mapeamento e remova-a ao trocar de estado [I]. Não foi encontrada documentação técnica pública do DualSense.

Meça o movimento físico com acelerômetro e separe início, pico e parada. Compare em sessões longas o tempo ativo por minuto e a bateria no aparelho; soma de `intensidade × tempo` compara builds, mas não mede energia. O fallback vai de efeito rico a claro, rumble ajustado ou **nenhum**. Sem háptica, imagem e som ainda precisam transmitir toda a informação essencial [I].

### Conforto e fotossensibilidade exigem teste da imagem final

WCAG e XAG não são a mesma regra, e nenhuma garante segurança médica. Na WCAG 2.2, o conteúdo passa pelos limites de flash geral e vermelho quando há **no máximo três flashes de cada tipo em qualquer intervalo de 1 s** **ou** quando a área combinada dos flashes simultâneos ocupa no máximo **0,006 esterradiano** em qualquer campo visual de 10°. Isso equivale a 25% desse campo ([WCAG 2.2, definição de limites, D](https://www.w3.org/TR/WCAG22/#dfn-general-flash-and-red-flash-thresholds)).

| Regra da WCAG 2.2 | Limite resumido |
|---|---|
| Flash geral | Par de mudanças opostas de luminância relativa, cada uma de 10% ou mais do máximo, com a imagem mais escura abaixo de 0,80 ([WCAG 2.2, definição de limites, D](https://www.w3.org/TR/WCAG22/#dfn-general-flash-and-red-flash-thresholds)) |
| Flash vermelho | Par de mudanças opostas com vermelho saturado. A definição de trabalho usa R/(R+G+B) ≥ 0,8 em um estado e diferença acima de 0,2 no CIE 1976 UCS ([WCAG 2.2, definição de limites, D](https://www.w3.org/TR/WCAG22/#dfn-general-flash-and-red-flash-thresholds); [WCAG 2.3.1, Understanding, D](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)) |
| SC 2.3.2, AAA | No máximo três flashes em qualquer segundo, **sem exceção por tamanho ou brilho** ([WCAG 2.3.2, D](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes.html)) |
| SDR e HDR, orientação informativa | Mudança ≥ 20 cd/m² com estado escuro abaixo de 160 cd/m²; se o estado escuro do HDR for ≥ 160, contraste Michelson ≥ 1/17 ([WCAG 2.3.1, Understanding, D](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)) |

**As páginas do W3C divergem sobre a área em pixels.** A técnica G176 usa 21.824 px², 25% de 341×256, numa tela de 1024×768 ([WCAG, técnica G176, D](https://www.w3.org/WAI/WCAG22/Techniques/general/G176)). O texto explicativo da SC 2.3.1 usa 87.296 px², a área inteira ([WCAG 2.3.1, Understanding, D](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)). Como referência conservadora **nessa condição**, use 21.824 [I]. Não multiplique pela resolução: recalcule o ângulo visual pelo tamanho da tela e pela distância. A XAG 118 descreve limites diferentes: cerca de mais de três flashes por segundo e 20% da tela, com outra fórmula para vermelho. Ela também inclui padrões espaciais e alerta que flashes mais fracos e prolongados podem falhar. Cita cerca de 1 em 4.000 pessoas (fonte epidemiológica não verificada), prefere remover o risco a avisar sobre ele e indica testar todos os jogos ([XAG 118, D](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118)). **Não misture os limites nem declare o jogo “epilepsy-safe”.**

Analise o **vídeo final**, não cada sistema separado. Golpe, UI, raio e bloom podem somar flashes, e pequenas áreas simultâneas formam uma grande. Teste HDR, loops, chefes, menus e configurações diferentes com ferramenta especializada; se houver risco, peça análise profissional. **Nunca procure o limite com pessoas sensíveis.** Não use a exceção de área para justificar flashes rápidos em tela cheia, e evite vermelho saturado piscando [I].

A XAG 117 pede evitar ou permitir desligar shake, bob e blur ([XAG 117, D](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117)). A XAG 110 pede desligar e ajustar a háptica e nunca usá-la como único sinal, porque pode causar dor ou não ser percebida com algumas próteses e dispositivos ([XAG 110, D](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/110)). A SC 2.3.3 (AAA, criada para web) permite desligar movimento não essencial causado por interação ([WCAG 2.3.3, D](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)). A GAG pede alternativas para informação essencial que dependa só de cor ou som ([GAG, lista completa, D](https://gameaccessibilityguidelines.com/full-list/)). No jogo, ofereça controles **antes** da primeira cena intensa, por categoria e com efeito imediato. **Zero significa zero**, inclusive em cutscenes. Sinais essenciais precisam de **pelo menos dois canais independentes e disponíveis**; cor e brilho contam como um só canal visual. Reduzir movimento não pode aumentar flashes ou vibração, remover aviso nem alterar regras em silêncio [I].

## Simulação, diagnóstico e testes valem para todas as camadas

### Fixe a simulação e prove independência de frame rate

Um timestep fixo desacopla simulação e render; use acumulador, interpolação entre estados e limite de catch-up para evitar a *spiral of death* ([Fiedler, Fix Your Timestep!, O técnica](https://gafferongames.com/post/fix_your_timestep/)). Interpolação mostra um estado passado, e extrapolação pode errar em colisões. Registre esse custo nos testes de latência [I]. Mesmo um tick fixo **muda o arco** conforme o integrador.

| Integração; h=3, t_up=0,4 s, v0=15 e g=37,5 | 30 Hz | 60 Hz | 120 Hz |
|---|---:|---:|---:|
| Euler semi-implícito | 2,750 | 2,875 | 2,938 |
| Euler explícito | 3,250 | 3,125 | 3,063 |
| Exata (`x += v·dt − ½g·dt²`) | 3,000 | 3,000 | 3,000 |

São ápices amostrados [C] com `t_up` múltiplo de cada passo. Em outros instantes, até a forma exata pode pular o ápice **entre amostras**. Se forças ou gravidade mudam no meio do passo, subdivida nas transições ou integre cada trecho. Evite `dt` variável no movimento, lerp fixo por frame, contadores de frames renderizados, input perdido em frames sem tick e `dt` aplicado duas vezes. Quake III divide comandos longos em blocos de até 66 ms para depender menos do FPS, mas ainda arredonda a velocidade ao fim de cada comando. O modo fixo opcional (8 ms por padrão) vem desligado ([Quake III, bg_pmove.c, P](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_pmove.c); [Quake III, g_main.c, P](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/g_main.c)). **A física fixa não apaga picos de frame.** Em um platformer com 31 pessoas, picos nominais de 75 ms (91,5 ms medidos) não reduziram significativamente o sucesso agregado. Picos de 150 ms ou mais reduziram, e a suavidade percebida caiu com o tamanho ([Tokey et al., FDG 2026, E](https://web.cs.wpi.edu/~claypool/papers/spikes-fdg-26/paper.pdf)). Isso não torna 75 ms aceitável em outro jogo.

### Instrumente a cadeia antes de perguntar se “ficou bom”

Use uma telemetria pequena, sem dados pessoais, com a mesma chave do input até o feedback. Compare com a instrumentação desligada, porque ela também custa frame time [I].

```text
input_id, dispositivo, t_evento, t_recebido, tick_consumido, ação, motivo_de_recusa
pedido, direito, consumido_por, assistência, deslocamento_corrigido, candidato_rejeitado
pos/vel/estado antes e depois do tick, contato, normal, plataforma, dono_do_movimento
câmera: modo, dono, pose_base, pose_final, colisão, plano_b, alvo_lock e motivo
evento_id, previsto|confirmado|rejeitado, t_pedido[canal], descarte[canal], pausa[entidade]
frame_cpu, frame_gpu, tick_cpu, RTT e versão da build
```

O debug visual mostra **histórico**, não só o estado atual: arco previsto e real, pontos de press e release, chão e última perda de contato, janelas de coyote e buffer, alvos rejeitados, volumes de câmera, pose base e final e eventos descartados. Sem esse histórico, o jogador diz “não pulou” e a equipe ajusta gravidade às cegas [I].

### A matriz de diagnóstico separa causas parecidas

Faça primeiro o teste que **diferencia** as causas. A coluna final indica a primeira correção, não a única. Toda a matriz é síntese [I] das seções anteriores e dos limites citados.

| Sintoma | Causas a separar | Teste discriminante | Primeira correção |
|---|---|---|---|
| Pulo some às vezes | Press perdido, buffer expirado, direito ausente ou consumido | Rastrear o mesmo `input_id` até a recusa | Corrigir a borda perdida; só depois mudar janelas |
| Pulo aciona duas vezes | Evento repetido, coyote não consumido, ressimulação | Um press com todos os direitos ativos | Transação única por ID |
| Personagem “pesado” | Input lag, aceleração, startup, câmera ou cancel ruim | Mesmo press com flash e deslocamento gravados | Atacar o primeiro atraso, não somar gravidade |
| Pouso escorregadio | Parada longa, atrito baixo, plataforma móvel, câmera | Medir distância até zero no mundo e na tela | Ajustar parada ou fricção; manter regra da plataforma |
| Pulo flutua | Ápice lento, hang, g baixa, pouso sem peso | Sobrepor arco ao vídeo e zerar o hang | Alterar só a fase longa |
| Altura muda com FPS | Integrador, força em duplicidade, hold por frame | Mesmo replay em 30, 60, 120 Hz e com picos | Integrar corretamente e consumir hold por tempo |
| Pés deslizam | Velocidade do clipe, root motion, rotação ou correção | Velocidade do pé apoiado contra raiz | Corrigir sincronização antes de frear o controle |
| Giro demora | Turn rate, câmera, root motion ou latência | Virar 45°, 90° e 180° com câmera livre | Corrigir o dono ou limite de rotação |
| Pulo falha na quina | Colisão, step-up, sweep inicial ou assistência | Percorrer o canto por pixel ou subunidade | Corrigir contato e sobreposição |
| Personagem puxa para a borda | Magnetismo, quina ou ground snap conflitantes | Desligar cada regra e somar deslocamentos | Um dono e limite por ação |
| Plataforma arremessa no salto | Velocidade contada duas vezes ou no centro | Plataforma linear e rotativa com velocidade conhecida | Somar a velocidade do contato uma vez |
| Câmera treme | Instantes misturados, lerp por frame, colisão alternada | Marcador em velocidade constante, sem colisão | Alinhar estado visual e câmera |
| Câmera atravessa parede | Cast pequeno, sobreposição inicial, blend ou shake | Mostrar volume e near plane da pose final | Validar a pose final e usar plano B |
| Câmera puxa e solta | Whiskers oscilantes ou retorno sem histerese | Congelar o input e registrar o lado escolhido | Aproximar já, voltar com espera e histerese |
| Lock-on gira perto do alvo | Alvo próximo, pivot errado, proximidade sem limite | Alvo lateral a várias distâncias | Limitar yaw automático perto, sem tirar o manual |
| Lock troca sozinho | Pontuação instável, duplicidade, sem margem | Dois alvos parados e flicks gravados | Histerese, novo neutro e cooldown curto testado |
| Retículo acerta outra coisa | Parallax, cano bloqueado, shake ou estado antigo | Exibir raio da câmera, do cano e acerto | Separar mira e obstrução |
| Virar depende do FPS | `dt` no mouse, `dt` ausente no stick, câmera dupla | Mesmo deslocamento em 30 e 120 FPS | Usar a unidade correta uma vez |
| Stick anda sozinho | Centro, desgaste, driver, deadzone dupla | Soltar várias vezes e gravar valor bruto | Calibrar o centro; não aumentar tudo às cegas |
| Stick demora a reagir | Deadzone dupla, curva, aceleração ou aim assist | Desligar etapas e plotar entrada/saída | Remover a etapa que cria zona morta |
| Gyro deriva | Bias, gravidade, `dt` ou sensor | Aparelho parado por vários minutos | Recalibrar em repouso e corrigir integração |
| Toque dispara outro botão | Dono de pointer, safe area, hitbox ou gesto | Dois dedos, troca de zona e cancel do sistema | Posse por ID e cancel sem tap |
| Botão fica preso | Release perdido em foco, pausa ou desconexão | Segurar durante cada transição | Reset único sem criar pulso |
| Latência parece pior online | Render, servidor, predição ou espera pela rede | Flash local, ação prevista e confirmação na mesma filmagem | Remover a espera local antes do efeito |
| Buffer faz a ação errada | Pedido velho, prioridade ou alvo alterado | Trocar de estado entre press e execução | Expirar, substituir ou revalidar a intenção |
| Hit parece fraco | Evento, pose, reação, áudio ou hierarquia | Remover tudo, juntar uma camada por vez | Confirmar evento e pose antes da intensidade |
| Hit stop parece queda de FPS | Pausa global, pico real ou relógio comum | Comparar frame time com linha de pausa | Separar relógio e diminuir pausa |
| Efeito esconde resultado | Cobertura, contraste, excesso ou dono errado | Camada essencial em um frame, fundo e multidão | Reduzir cauda e proteger a leitura |
| Som ou háptica chega tarde | Evento errado, arquivo, hardware, Bluetooth ou motor | Contato sintético com microfone e acelerômetro | Corrigir a latência do canal |
| Câmera ou vibração não volta | Pose final virou base, cleanup falhou | Pausar, morrer, trocar e desconectar em cada fase | Restaurar a base e zerar o canal |
| Pico de frame em combate | Spawn, shader, física, áudio, overdraw ou rede | Repetir a cena sem cada camada | Corrigir o gargalo medido |
| Enjoo, dor ou fadiga | Movimento, flashes, controle, câmera, frame pacing | **Parar**; usar opções conservadoras sem induzir sintomas | Reduzir ou remover o efeito e buscar ajuda adequada |

### Teste regras, pessoas e hardware com critérios diferentes

**Testes automatizados** devem provar invariantes: no máximo uma ação por ID; nenhum direito usado duas vezes; nenhum tap após cancel; correções com caminho e destino livres; arco dentro da tolerância escolhida; câmera final sem sobreposição ou com plano B; shake retornando à base; pausa visual sem mudar o estado oficial; limpeza total após morte e troca de contexto. Gere combinações de bordas (−1, 0, +1 tick), FPS irregular, superfícies, plataformas e assistências em pares e trios [I]. **Um replay prova regressões, mas não a sensação da resposta ao controle.**

O **playtest** começa com uma pergunta e a menor diferença útil. Fixe mapa, tarefa, dispositivo, câmera e build. Mude uma variável, balanceie a ordem ou use grupos separados e inclua pessoas novas e experientes. Antes de explicar, pergunte separadamente: “O que tentou fazer?”, “O que esperava?”, “O que ocorreu?”, “Foi imediato?”, “Foi justo?”, “O que você viu?” e “Algo incomodou?”. Meça acerto e erro, tempo, acionamentos involuntários, uso de assistência, direção errada e perda de controle. **Uma versão preferida ainda pode piorar desempenho ou conforto.** Iguale volume e brilho quando intensidade não for a pergunta. Informe amostra, incerteza e falhas; “sem diferença significativa” não quer dizer “igual”. Pare imediatamente se houver desconforto [I].

Para juice, teste a base mais **cada** camada, depois a versão completa menos **uma** camada e, por fim, uma interação 2×2 suspeita. Isso separa o efeito isolado do efeito no conjunto. Filme também no modo mudo, sem háptica, sem cor e com tudo em 0%. Use vinte alvos e uma sessão longa; dez minutos localizam algumas falhas, mas não medem fadiga de semanas [I].

| Gate | Evidência mínima | Reprova quando |
|---|---|---|
| Simulação | Replays em vários FPS, transições e picos | Regra muda fora da tolerância definida pela equipe |
| Input | Rastro por ID, foco, desconexão e latência filmada | Ação some, duplica ou fica presa |
| Câmera | Pior mapa, alvo, canto, aspecto e combinação de opções | Há clipping sem plano B, inversão inesperada ou alvo necessário invisível |
| Assistência | Ligada, desligada, pares, trios e abuso | Ação não pedida ou level só possível com ajuda |
| Feedback | Evento cru, camadas, multidão e canais desligados | O resultado fica ambíguo ou um sinal essencial some |
| Conforto | Opções zeradas, vídeo de flashes, uso longo e acessibilidade | 0% ainda move, háptica ou flash é obrigatório ou alguém relata dano |
| Plataforma | Aparelhos e entradas reais, pior rede e cenário de carga | O resultado só funciona em debug ou no hardware da equipe |

Passar nesses gates mostra que a build atende aos **critérios declarados** nas condições testadas. Não prova que ela será boa para todos [I].

## Camada Roblox: o que existe, o que é beta e o que exige código próprio

### Estado da plataforma em dezembro de 2026

**Corte: 30/11/2026**, com as últimas consultas em 01/12/2026 (UTC). A documentação vem do commit `47ec857d`, de 25/11 (data do repositório, não de cada página). O API dump é o 0.748.0.7481526, de 17/11, e o espelho é o v0.749. **DOC** é documentação oficial. **ANÚNCIO** é post de equipe ou nota semanal. **STAFF** é resposta de conta do grupo `Roblox_Staff`. **DUMP** mostra nomes e defaults de **classe**, não o comportamento nem os valores de templates. **ESPELHO** é uma cópia comunitária de scripts internos: fonte secundária, sujeita a FFlags (chaves remotas da Roblox) com valor ao vivo desconhecido. **COMUNIDADE** é relato sem confirmação. As notas semanais de 23/11 e 30/11 deram 404 nos endereços testados.

| Recurso | Estado no corte | Consequência |
|---|---|---|
| Server Authority (SA) | **Released em 09/07, opt-in** ([Server Authority, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993)) | Exige Next Generation Replication (NGR), ainda em beta/early preview, sem garantia de ordem entre propriedades e remotes ([Server Authority, DOC](https://create.roblox.com/docs/projects/server-authority)) |
| Character Controller Library (CCL) base | **Released em 08/04, opt-in** ([CCL, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267)) | Teste de novo os problemas listados no lançamento |
| Custom abilities, Sprint e Crouch da CCL (“CCL2” neste texto) | **Studio Beta** ([CCL, Studio Beta de abilities, ANÚNCIO](https://devforum.roblox.com/t/studio-beta-expanding-the-character-controller-library-new-default-abilities-custom-abilities-api/4863739)) | Não dependa dela em produção |
| Input Action System (IAS) | **Released em 11/06** ([IAS, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416)) | Base para input novo. PlayerScripts sobre IAS estão na fase 1 (opt-in); as fases 2 e 3 têm previsão para início e meados de 2027 |
| Input Action Manager | **Released em 29/10** ([Input Action Manager, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-input-action-manager/4965021)) | A doc de 25/11 ainda o chama de beta ([Input Action System, DOC](https://create.roblox.com/docs/input/input-action-system)) |
| InputActionLabel | **Beta, segundo a doc** ([Input Action System, DOC](https://create.roblox.com/docs/input/input-action-system)) | O post do beta não foi aberto; tenha glyphs próprios |
| Avatar Joint Upgrade (AJU) | **Fase 2 em rollout**; fase 3, obrigatória, tem meta para o fim de 2026 ([AJU fase 2, ANÚNCIO](https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414)) | Confirme a fase no lançamento |
| Câmera ortográfica | **Studio Beta; não funciona em jogos publicados** ([Câmera ortográfica, Studio Beta, ANÚNCIO](https://devforum.roblox.com/t/studio-beta-build-2d-isometric-and-top-down-games-with-orthographic-camera/4966772)) | Publique com perspectiva |
| Margin e SizeGradient em shapecasts | **Released em 28/10** ([Shapecasts com Margin e SizeGradient, ANÚNCIO](https://devforum.roblox.com/t/upgrading-shapecasts-margins-size-gradients-optimizations-and-more/4963119)) | Refaça os testes de offsets antigos |
| Collision Summaries | **Disponível** (anúncio sem rótulo de beta) ([Collision Summaries, ANÚNCIO](https://devforum.roblox.com/t/collision-summaries-api-detailed-collision-data-from-the-engine/4918568)) | Só no network owner; não replica |
| Frustum Streaming | **Disponível, opt-in** ([Frustum Streaming, ANÚNCIO](https://devforum.roblox.com/t/frustum-streaming-stream-what-your-players-see/4904553)) | Meça memória e CPU |
| State machines em Animation Graphs | **Released em jogos publicados** ([State machines em Animation Graphs, ANÚNCIO](https://devforum.roblox.com/t/full-release-state-machines-and-luau-expressions-in-animation-graphs/4997058)) | Suporte completo com SA não confirmado |
| Device e Network Simulator | **Conflito parcial** | O título do anúncio diz full release. O update de 16/10 tira só o Device Simulator do beta; o corpo do post e a doc mantêm o Network Simulator em beta ([Device e Network Simulator, ANÚNCIO](https://devforum.roblox.com/t/full-release-new-device-simulator-toolbar-and-network-simulator/4861695); [Network Simulator, DOC](https://create.roblox.com/docs/studio/network-simulator)) |
| Correção de colisão de wedges | **Em rollout** ([Correções de wedges, ANÚNCIO](https://devforum.roblox.com/t/upcoming-fixes-for-wedge-part-collisions/4984595)) | Não baseie mecânica em wedge glide ou fling |
| Improved Physics Replication | **Rollout; estado atual não confirmado** ([Improved Physics Replication, ANÚNCIO](https://devforum.roblox.com/t/heads-up-upcoming-rollout-of-improved-physics-replication/4618365)) | O primeiro foi revertido em 05/05; outro foi anunciado em 09/06 |

A escolha de base muda toda a arquitetura [I]. Comece por **Humanoid com `AuthorityMode.Automatic`** se a resposta padrão atende e valide resultados no servidor. Teste **CCL base ou ControllerManager** se precisar de aceleração, fricção e controle aéreo. Use um controller próprio só se aceitar cuidar de rampas, degraus, plataformas, água, escadas, assentos, streaming, animação e rede. Considere **SA** em ação competitiva, depois de um protótipo publicado, cheio e com ping real. Staff afirmou que o modo continuará opcional e não serve para todo jogo ([Server Authority, respostas de staff, STAFF](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993)).

### Unidades, frame e autoridade vêm antes do tuning

Um stud equivale a **28 cm**, e a gravidade padrão é **196,2 studs/s²** (54,936 m/s²). A gravidade terrestre convertida seria de cerca de 35 studs/s² ([Unidades, DOC](https://create.roblox.com/docs/physics/units)). Em VR, `Camera.HeadScale` usa **0,3 m / HeadScale** por stud ([Camera, DOC](https://create.roblox.com/docs/reference/engine/classes/Camera)). Trate as duas como escalas separadas [I].

| Default de classe (DUMP) ([Full API Dump 0.748.0.7481526, DUMP](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json)) | Valor | Cuidado |
|---|---:|---|
| `Humanoid.WalkSpeed` | 16 studs/s | O personagem no jogo pode usar outro valor |
| `JumpHeight` / `JumpPower` | 7,2 studs / 50 | `UseJumpPower=true` no default de classe; registre qual modo está ativo |
| `MaxSlopeAngle` | 89° | Limite permissivo; defina o do seu level |
| `HipHeight` | 0 | É da classe vazia, não de um avatar R15 |
| `GroundController.AccelerationTime` / `DecelerationTime` | **0 / 0** | A fricção ainda limita a aceleração |
| `AirController.MoveMaxForce` | 1.000 | O efeito depende da massa |
| `ControllerPartSensor.SearchDistance` | **0** | Configure antes de usar o sensor |

**Default de classe não é valor de template.** A doc também diz que `CharacterUseJumpPower` é `true` por padrão ([StarterPlayer, DOC](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer)). Um tutorial, porém, manda ligá-lo e avisa que, sem isso, JumpPower é ignorado ([Tutorial do botão de upgrade, DOC](https://create.roblox.com/docs/tutorials/curriculums/core/scripting/script-an-upgrade-button)). Isso sugere outro ponto de partida naquele tutorial, sem provar o valor de todos os templates. Mudanças em StarterPlayer só afetam personagens criados depois ([StarterPlayer, DOC](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer)). Grave no teste as propriedades **do personagem em execução**. Avatar Settings também altera escala, colisão e hits, e **Consistent Gameplay** padroniza altura e collider ([Avatar Settings, DOC](https://create.roblox.com/docs/studio/avatar-settings)).

O frame segue esta ordem geral: `PreRender`/`BindToRenderStep` → `PreAnimation` e Animator → `PreSimulation` e física → `PostSimulation` → `Heartbeat` ([RunService, DOC](https://create.roblox.com/docs/reference/engine/classes/RunService); [Task Scheduler, DOC](https://create.roblox.com/docs/performance-optimization/microprofiler/task-scheduler)). Com fixed simulation, pode haver zero ou vários passos por frame renderizado [I]. Em `RenderPriority`, Input é 100, Camera 200 e Character 300, sem ordem garantida entre prioridades iguais ([Enum RenderPriority, DOC](https://create.roblox.com/docs/reference/engine/enums/RenderPriority)). Com `SignalBehavior=Deferred`, handlers rodam em pontos de retomada, não dentro da atribuição que os disparou ([Deferred events, DOC](https://create.roblox.com/docs/scripting/events/deferred)). O cliente tem limite padrão de 60 FPS, configurável até 240 no Windows; o servidor tem limite de 60 ([Identify performance issues, DOC](https://create.roblox.com/docs/performance-optimization/identify)). O solver usa 240, 120 ou 60 Hz. **A doc se contradiz:** o enum diz que o default equivale a Adaptive, e o guia diz 240 Hz ([Enum PhysicsSteppingMethod, DOC](https://create.roblox.com/docs/reference/engine/enums/PhysicsSteppingMethod); [Adaptive timestepping, DOC](https://create.roblox.com/docs/physics/adaptive-timestepping)). Defina Fixed ou Adaptive e registre a escolha [I].

| Trabalho [I] | Onde rodar | Regra |
|---|---|---|
| Input contínuo da câmera | `BindToRenderStep` em Input | Consultar `GetState()` a cada frame |
| Câmera própria | `BindToRenderStep` em Camera | Atualizar `CFrame` **e** `Focus` |
| Shake sobre a câmera padrão | Restaurar em Input−1 e aplicar em Camera+1 | Leitores de mira usam a pose estável |
| Locomoção e forças próprias | `PreSimulation`; em SA, `BindToSimulation` a 60 Hz | Um dono por força |
| Pose procedural | `PreSimulation`, depois do Animator; em SA, simulação | Respeitar `EvaluationThrottled` |
| Ler o resultado da física | `PostSimulation` | Não presumir replicação |
| VFX, som e háptica | Cliente, fora da simulação | Não repetir na resimulação |

No modelo Automatic, partes desancoradas podem passar ao cliente, e só o servidor altera ownership. O dono pode forjar física e `Touched`, portanto o servidor precisa validar ([Network ownership, DOC](https://create.roblox.com/docs/physics/network-ownership)). Em SA, o cliente prevê, recebe o estado autoritativo, faz rollback e resimula ([Server Authority, DOC](https://create.roblox.com/docs/projects/server-authority)). **`BindToSimulation` usa Hz30 por padrão; defina `Hz60` para locomoção.** Números de prioridade menores rodam primeiro, e o callback pode ser repetido na resimulação. `IsResimulating()` evita, por exemplo, som duplicado ([RunService, DOC](https://create.roblox.com/docs/reference/engine/classes/RunService)). Use `time()` em vez de `os.clock()` e guarde estado reversível em atributos escritos na simulação. Só os primeiros **64** por instância replicam ([Server Authority, DOC](https://create.roblox.com/docs/projects/server-authority); [Server Authority, técnicas, DOC](https://create.roblox.com/docs/projects/server-authority/techniques)).

O input que altera a simulação vem de InputActions em um InputContext descendente do Player, não do UserInputService (UIS). Inputs dos outros jogadores não são encaminhados, por isso eles aparecem um pouco no passado. A doc também limita cada Animator a **8 tracks ativas** e desaconselha guardar AnimationTrack entre frames ([Server Authority, DOC](https://create.roblox.com/docs/projects/server-authority)). Remotes ficam cerca de **40–50 ms fora da timeline sincronizada**, segundo staff ([Server Authority, respostas de staff, STAFF](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993)). **Isso não é a latência do botão até a tela.** Staff ainda investigava jitter em agosto, quando a transição para ragdoll não era prevista ([Server Authority, respostas de staff, STAFF](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993)). Um relato diz que, com ping de 100 ms ou mais, o atraso de input cresce com o número de jogadores. Staff respondeu no mesmo dia que investigava, mas nenhuma correção foi encontrada ([Relato de atraso no SA, COMUNIDADE + STAFF](https://devforum.roblox.com/t/server-authority-input-delay-scales-with-player-count-at-high-ping/4763481)). Servidor abaixo de **59 FPS** indica que a simulação não acompanha ([Server Authority, DOC](https://create.roblox.com/docs/projects/server-authority)).

### Roblox 5.1: o Humanoid entrega pulo e estados, não uma curva de aceleração

`WalkSpeed` é a velocidade máxima, e `MoveDirection` é direção, **não velocidade**. Para sincronizar passos, `GetRelativeVelocityAtFloor()` informa a velocidade real em relação ao piso e já desconta plataformas móveis. `FloorMaterial` vira Air fora do chão, e **`FreeFalling(false)` não prova pouso**; prefira `StateChanged` e `Landed` ([Humanoid, DOC](https://create.roblox.com/docs/reference/engine/classes/Humanoid)). O DUMP não expõe aceleração nem controle aéreo no Humanoid ([Full API Dump 0.748.0.7481526, DUMP](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json)). `ChangeState` precisa rodar no network owner, e `EvaluateStateMachine=false` desliga forças, sensores e transições para um controller próprio ([Humanoid, DOC](https://create.roblox.com/docs/reference/engine/classes/Humanoid)).

No **GroundController**, os tempos de aceleração e frenagem são lineares e limitados pela fricção ([GroundController, DOC](https://create.roblox.com/docs/reference/engine/classes/GroundController)). Se a fricção é o gargalo, reduzir o tempo não acelera o personagem. No ar, uma estimativa é `a_max ≈ MoveMaxForce / AssemblyMass`, nas unidades da Roblox [I]. Acessórios, Tools e peças soldadas podem mudar a massa, então **meça os avatares extremos ou padronize-os**. A CCL conserva momentum no ar e usa a fricção do material. Seu anúncio também diz que a conservação trata plataformas móveis, embora um relato comunitário, citando resposta antiga de staff, dissesse que ControllerManager não as suportava ([CCL, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267)). Prefira o anúncio para a CCL e teste subida, rotação, aceleração e saída [I]. Para ficar mais próximo do comportamento antigo, o anúncio sugere desligar as duas opções de momentum do AirController, usar Friction 2 e FrictionWeight 100 no GroundController e ligar `BreakJointsOnDeath` ([CCL, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267)). O DUMP chama essa propriedade de `CharacterBreakJointsOnDeath` ([Full API Dump 0.748.0.7481526, DUMP](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json)).

**A altura do pulo depende da hipótese que você medir.** Com `g=196,2` e sem outras forças, `v=√(2gH)`, `t_up=v/g` e tempo total de `2v/g` [C].

| Modo ideal | Velocidade | Ápice | Subida / total |
|---|---:|---:|---:|
| JumpHeight = 7,2 | ≈53,15 studs/s | 7,2 studs | ≈0,271 / 0,542 s |
| JumpPower = 50, **se** for a velocidade inicial | 50 studs/s | ≈6,37 studs | ≈0,255 / 0,510 s |

A doc chama JumpPower de força para cima, então a segunda linha é condicional [I]. Para projetar por altura e tempo, inverta a conta. No exemplo aritmético `H=7,2` e `T=0,35 s`, resultam `g≈117,55 studs/s²` e `v≈41,14 studs/s` [C]. Pulo variável, gravidade por fase, hang e velocidade terminal exigem lógica própria. **Um dono por eixo** deve controlar a velocidade: LinearVelocity no plano pode preservar a vertical, mas disputa com Humanoid, CCL e outros movers [I]. Ela começa com ForceLimitsEnabled e ReactionForceEnabled ativos ([Full API Dump 0.748.0.7481526, DUMP](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json)), então defina os dois explicitamente. A doc prefere VectorForce para força contínua e ApplyImpulse para mudança instantânea, em vez de escrever sempre em AssemblyLinearVelocity ([BasePart, DOC](https://create.roblox.com/docs/reference/engine/classes/BasePart)).

O script abaixo muda a gravidade só no pulo e na queda e corta a subida **uma vez** quando o botão é solto. Coloque-o como LocalScript em `StarterCharacterScripts`. Ele espera a ação Bool `ReplicatedStorage.Inputs.Gameplay.Jump`.

```lua
-- Não executado no Studio. Automatic, com ownership local; não usar em SA.
-- Números: pontos de partida para playtest, não recomendações da Roblox.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local humanoid = script.Parent:WaitForChild("Humanoid") :: Humanoid
local root = script.Parent:WaitForChild("HumanoidRootPart") :: BasePart
local jump = ReplicatedStorage:WaitForChild("Inputs"):WaitForChild("Gameplay")
	:WaitForChild("Jump") :: InputAction

local RISE_GRAVITY, FALL_GRAVITY = 150, 210 -- studs/s²
local CUT_SPEED = 20 -- studs/s
local PRESS_GRACE = 0.15 -- segundos
local pressedAt = -math.huge
local cutArmed = false

local attachment = Instance.new("Attachment")
attachment.Parent = root
local force = Instance.new("VectorForce")
force.Attachment0 = attachment
force.RelativeTo = Enum.ActuatorRelativeTo.World
force.ApplyAtCenterOfMass = true
force.Force = Vector3.zero
force.Parent = root

jump.Pressed:Connect(function()
	pressedAt = os.clock()
end)

humanoid.StateChanged:Connect(function(_, new)
	if new == Enum.HumanoidStateType.Jumping then
		-- Só arma se ESTA ação causou o pulo; o botão touch padrão não é coberto.
		cutArmed = jump:GetState() or os.clock() - pressedAt <= PRESS_GRACE
	elseif new ~= Enum.HumanoidStateType.Freefall then
		cutArmed = false
	end
end)

RunService.PreSimulation:Connect(function()
	local state = humanoid:GetState()
	local airborne = state == Enum.HumanoidStateType.Jumping
		or state == Enum.HumanoidStateType.Freefall
	if not airborne then
		force.Force = Vector3.zero -- nada em assento, água, escada ou ragdoll
		return
	end

	local mass, vy = root.AssemblyMass, root.AssemblyLinearVelocity.Y
	local desired = if vy > 0 then RISE_GRAVITY else FALL_GRAVITY
	force.Force = Vector3.yAxis * mass * (workspace.Gravity - desired)

	if cutArmed and vy > CUT_SPEED and not jump:GetState() then
		cutArmed = false -- um corte por pulo
		root:ApplyImpulse(Vector3.yAxis * mass * (CUT_SPEED - vy))
	end
end)
```

Se JumpHeight ainda calcular a velocidade com `Workspace.Gravity` e a subida usar 150, o ápice iria a **cerca de 9,42 studs**, não 7,2 [C, hipótese não confirmada]. Um corte a 20 studs/s sobe mais 1,02 stud com gravidade de 196,2, ou 1,33 stud com 150 [C]. O código compara velocidades no mundo. Em um elevador, use a velocidade relativa à plataforma na decolagem. Se a ação for solta antes de o estado Jumping ser processado, o corte ocorre no passo seguinte; decida se isso significa pulo mínimo. A ordem do impulso em relação ao Humanoid não foi confirmada. Meça a velocidade em PostSimulation e a trajetória completa. O cliente controla essa física, portanto **isto não é segurança**. Teste knockback e pads separadamente: eles também podem entrar em Freefall e receber a gravidade do script.

Para **rampas**, comece com `MaxSlopeAngle` e teste a CCL. Para **degraus**, use uma rampa de colisão quando possível, porque a altura máxima do Humanoid não foi confirmada. Para **plataformas móveis**, compare a velocidade relativa do Humanoid com `floor:GetVelocityAtPosition(contato)` em um controller próprio e some a velocidade de saída **uma vez**. Uma plataforma animada apenas por CFrame pode não fornecer velocidade física. Em um controller cinemático, resolva a sobreposição inicial, faça sweep, deslize pela superfície e teste altura, avanço e descida. Um personagem ancorado pertence ao servidor e não terá a predição padrão do dono, portanto a resposta local sem SA precisa de reconciliação [I]. `PivotTo` e CFrame são teleportes: reinicie springs, solo, coyote, buffer e trail [I]. Collision Summaries fornecem dados anteriores à resolução da colisão, **uma vez por frame, só no network owner**, sem replicar ([Collision Summaries, ANÚNCIO](https://devforum.roblox.com/t/collision-summaries-api-detailed-collision-data-from-the-engine/4918568)). Servem ao feedback, não como autoridade do hit [I].

O **peso** precisa de pose, parada, gravidade por fase, pouso, câmera e som, não só massa. No AJU, não escreva `C0`, `C1` ou `RigAttachment`. Multiplique `Transform` em `PreSimulation` e não some de novo quando `Animator.EvaluationThrottled` estiver ativo ([AnimationConstraint, DOC](https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint); [Animator, DOC](https://create.roblox.com/docs/reference/engine/classes/Animator); [AJU fase 2, ANÚNCIO](https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414)). Em SA, staff orienta usar `BindToSimulation` para esses constraints ([Server Authority, respostas de staff, STAFF](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993)). `IsKinematic` continua `true` por padrão; staff informou que R6 não é afetado ([AJU fase 2, ANÚNCIO](https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414); [AJU fase 2, respostas de staff, STAFF](https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414)). Marcadores sincronizam a apresentação, **não autorizam dano** ([AnimationTrack, DOC](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack)). Com root motion e locomoção, documente um dono por fase e teste interrupções, deslize dos pés e saída de velocidade [I].

### Roblox 5.2: a câmera padrão resolve o básico; Scriptable transfere a responsabilidade

A câmera Custom padrão traz toque, gamepad, preferências, oclusão e VR. Uma câmera Scriptable obriga você a recriar esses recursos [I]. **O `FieldOfView` é vertical**, começa em 70° e aceita 1–120°; `FieldOfViewMode` define qual eixo permanece constante. Scriptable precisa atualizar `CFrame` e `Focus` a cada frame. `Camera:Interpolate` é deprecated, e TweenService é a opção indicada para cutscenes ([Camera, DOC](https://create.roblox.com/docs/reference/engine/classes/Camera); [Customizing the camera, DOC](https://create.roblox.com/docs/workspace/camera)). `SmoothDamp` devolve valor e velocidade; passe essa velocidade para a próxima chamada, sem alterá-la ([TweenService, DOC](https://create.roblox.com/docs/reference/engine/classes/TweenService)), e reinicie-a em cortes e teleportes [I]. Com FOV vertical de 70°, o horizontal dá **102,4° em 16:9, 86,1° em 4:3, 117,1° em proporção 2,333 e 43,0° em retrato 9:16** [C]. No retrato, reposicionar a câmera pode funcionar melhor que abrir o FOV [I].

| Câmera [I] | Base Roblox | Falha que precisa de teste |
|---|---|---|
| 1ª pessoa | Custom + `LockFirstPerson`, com braços locais | Transparência, clipping, VR e visão dos outros jogadores |
| 3ª pessoa | Custom; Scriptable se a composição exigir | Atualizações internas, touch, colisão e mira |
| Ombro | `CameraOffset` em casos simples; Scriptable para troca de ombro e mira | O offset segue o HumanoidRootPart, não a câmera |
| Lateral | Scriptable, eixo fixo, look-ahead e limites | Profundidade, proporção e streaming |
| Top-down ou isométrica | Scriptable com perspectiva e FOV moderado | Tamanho e sombra ainda mudam com a distância |
| Ortográfica | **Só protótipo no Studio Beta** | Sem publicação nem VR; há falhas de sombra, reflexos e near plane |
| Grupo | Scriptable com posição, raio e peso dos alvos | Nenhuma solução pronta de grupo ou split foi pesquisada |
| Lock-on | Seleção, câmera e validação próprias | Oclusão, streaming e troca de alvo |
| Cinematográfica | Scriptable + TweenService, com skip e retorno | Referência do input, streaming, morte e Reduced Motion |

Os modos padrão de oclusão são **Zoom**, que aproxima a câmera, e **Invisicam**, que deixa obstáculos transparentes ([Customizing the camera, DOC](https://create.roblox.com/docs/workspace/camera)). O espelho mostra que o Popper considera near plane e FOV, respeita `CanCollide` e ignora água e personagens, mas o algoritmo não foi lido por inteiro ([PlayerModule no espelho v0.749, ESPELHO](https://github.com/MaximumADHD/Roblox-Client-Tracker/tree/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule)). `GetPartsObscuringTarget` não garante ordem nem informa a posição do hit, então não mede uma distância segura ([Camera, DOC](https://create.roblox.com/docs/reference/engine/classes/Camera)). Para fade próprio, `LocalTransparencyModifier` vale só no cliente ([BasePart, DOC](https://create.roblox.com/docs/reference/engine/classes/BasePart)). Segundo o espelho, scripts padrão também escrevem nessa propriedade, o que pode causar disputa ([PlayerModule no espelho v0.749, ESPELHO](https://github.com/MaximumADHD/Roblox-Client-Tracker/tree/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule)). Sombras e contornos precisam de teste separado [I].

Raycasts alcançam até 15.000 studs. Em spherecasts, os limites são raio ≤ 256 e distância ≤ 1.024. Em blockcasts, tamanho ≤ 512 e distância ≤ 1.024. Em shapecasts, distância ≤ 1.024. **Casts de forma não detectam a sobreposição inicial** ([WorldRoot, DOC](https://create.roblox.com/docs/reference/engine/classes/WorldRoot)). `Margin` aumenta a forma e conta no limite de tamanho. `SizeGradient` muda a forma ao longo do cast ([RaycastParams, DOC](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams)). A implementação de outubro usa a geometria exata dos MeshParts, então reteste offsets antigos ([Shapecasts com Margin e SizeGradient, ANÚNCIO](https://devforum.roblox.com/t/upgrading-shapecasts-margins-size-gradients-optimizations-and-more/4963119)). **Queries no cliente só veem conteúdo recebido pelo streaming** ([Streaming techniques, DOC](https://create.roblox.com/docs/workspace/streaming/techniques)). Uma parede ausente no cliente não prova caminho livre no servidor [I].

O módulo abaixo testa a câmera contra peças colidíveis. Ele devolve `false` quando o pivot não tem espaço, para que o chamador use **uma pose segura própria, revalidada**. Não use a última pose sem testar.

```lua
-- Não executado no Studio. ModuleScript de cliente para câmera Scriptable.
-- RETURN_RATE e MARGIN são pontos de partida para playtest.
local CameraCollision = {}
CameraCollision.__index = CameraCollision

local MARGIN, RETURN_RATE, RETURN_DELAY = 0.15, 6, 0.12 -- studs, 1/s, s
local castParams = RaycastParams.new()
castParams.RespectCanCollide = true
castParams.IgnoreWater = true
local overlapParams = OverlapParams.new()
overlapParams.FilterType = Enum.RaycastFilterType.Exclude
overlapParams.RespectCanCollide = true

local function nearRadius(camera: Camera): number
	local size = camera.ViewportSize
	local aspect = size.X / math.max(size.Y, 1)
	local t = math.tan(math.rad(camera.FieldOfView) / 2)
	return math.abs(camera.NearPlaneZ) * math.sqrt(1 + t * t * (1 + aspect * aspect)) + MARGIN
end

function CameraCollision.new()
	return setmetatable({distance = 0, clearFor = 0}, CameraCollision)
end

-- direction: vetor unitário do pivot para a câmera. Devolve distância e validade.
function CameraCollision:step(camera: Camera, character: Model, pivot: Vector3,
	direction: Vector3, wanted: number, dt: number): (number, boolean)
	local radius = nearRadius(camera)
	castParams.ExcludeInstances = {character}
	overlapParams.FilterDescendantsInstances = {character}
	if #workspace:GetPartBoundsInRadius(pivot, radius, overlapParams) > 0 then
		self.distance, self.clearFor = 0, 0
		return 0, false -- pivot inseguro: use o plano B
	end

	local hit = workspace:Spherecast(pivot, radius, direction * wanted, castParams)
	local safe = if hit then math.max(hit.Distance, 0) else wanted
	if safe <= self.distance then
		self.distance, self.clearFor = safe, 0 -- segurança imediata
	else
		self.clearFor += dt
		if self.clearFor >= RETURN_DELAY then
			self.distance += (safe - self.distance) * (1 - math.exp(-RETURN_RATE * dt))
		end
	end
	return self.distance, true
end

return CameraCollision
```

Com FOV vertical de 70° e tela 16:9, o raio até o canto é **1,744 × a distância do near plane**, mais margem [C]. Confira no playtest se `hit.Distance` mede o deslocamento do centro da esfera. Bounding boxes podem reprovar pivots livres; Terrain precisa de um teste próprio, pois seu comportamento nessa overlap query não foi confirmado. O FOV cobre a área do notch ([Camera, DOC](https://create.roblox.com/docs/reference/engine/classes/Camera)), enquanto `ViewportSize` pode não representar a mesma área [I]. Teste celulares com recorte e ajuste a margem. O objeto começa em distância zero para evitar clipping; em cortes e respawns, crie outro objeto. Exclua também braços locais. Se aplicar ombro, shake, offset ou FOV **depois** desta chamada, valide novamente a pose final. Um caminho livre não garante visão da cabeça, do chão ou do alvo.

O **espelho** indica que a câmera padrão pode ler o CFrame anterior; deixar shake nele pode realimentar o yaw ([BaseCamera.lua no espelho, ESPELHO](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/BaseCamera.lua)). Não foi encontrada API pública para estender CameraModule, e o pacote público lido no espelho expõe `ControlModule.Enabled` ([PlayerModule no espelho v0.749, ESPELHO](https://github.com/MaximumADHD/Roblox-Client-Tracker/tree/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule)). Para usar um fork, siga o anúncio de PlayerScripts e evite endpoints internos como `GetControls()` ([IAS, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416)). Para **braços em primeira pessoa**, use modelo local sem query, colisão nem sombra quando não forem necessários, e mostre outro modelo aos demais jogadores. Nenhuma API de FOV separado para view models foi encontrada. ViewportFrame não é equivalente, porque iluminação e profundidade podem divergir. Antes do tiro, use a câmera **sem shake** e teste o caminho mão/cano → alvo [I].

Para **look-ahead e dead zone**, projete uma âncora estável, corrija só o excesso e filtre a velocidade. Depois teste colisão e redimensionamento. Para **lock-on**, filtre vida, distância, visibilidade, streaming e time antes de pontuar a tela e a intenção. Entre com critérios mais rígidos e saia com histerese. Use flick por borda, guarde o motivo de perda e limite o yaw automático perto do alvo. Para voo e bosses, use pontos funcionais. O servidor valida alvo e acerto, **não a câmera** [I]. No modo SA, obtenha CFrame, FOV e viewport com `Player:GetCameraState()` ([Player, DOC](https://create.roblox.com/docs/reference/engine/classes/Player); [Server Authority, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993)).

Em uma **cinematográfica**, proteja o jogador ou pause a ameaça conforme a regra, mostre o ponto importante e permita skip. Prepare regiões distantes com AddReplicationFocus e RequestStreamAroundAsync, usando-os com moderação ([Streaming techniques, DOC](https://create.roblox.com/docs/workspace/streaming/techniques)). Com Reduced Motion, use corte ou fade curto. No fim, revalide a câmera, restaure Custom e CameraSubject e conserve a referência do input até o stick ser solto ou redirecionado [I]. Frustum Streaming pode ajudar em câmera distante, FOV estreito ou movimento rápido, mas consome mais memória e CPU ([Frustum Streaming, guia, DOC](https://create.roblox.com/docs/workspace/streaming/frustum)). Em **VR**, mantenha HeadLocked ligado e preserve as opções oficiais de vinheta, rotação em passos e terceira pessoa fixa. Uma câmera própria deixa de receber atualizações dos scripts padrão ([VR guidelines, DOC](https://create.roblox.com/docs/production/publishing/vr-guidelines)). **Não some shake, roll ou FOV animado** [I].

### Roblox 5.3: IAS simplifica as ações, mas as unidades ainda podem enganar

Use **IAS** em projetos novos [I]. Contextos começam ativos, com prioridade 1.000 e `Sink=false`. O guia usa 2.000 com Sink para agir antes dos contextos padrão ([InputContext, DOC](https://create.roblox.com/docs/reference/engine/classes/InputContext); [Input Action System, DOC](https://create.roblox.com/docs/input/input-action-system)). O sink de UI (`GuiObject.InputSink`) é outro controle ([GuiObject, DOC](https://create.roblox.com/docs/reference/engine/classes/GuiObject)). Para pulo, tap e buffer, use a borda `Pressed`; para movimento, mira e hold, consulte `GetState()`. **`StateChanged` não repete enquanto o stick fica parado fora do centro**, e desativar uma ação limpa seu estado ([InputAction, DOC](https://create.roblox.com/docs/reference/engine/classes/InputAction)). UIS continua atual. ContextActionService (CAS) **não está deprecated**, mas a doc não recomenda `BindAction` em projetos novos e cita planos de deprecation ([ContextActionService, DOC](https://create.roblox.com/docs/reference/engine/classes/ContextActionService)). Se `gameProcessedEvent` vier `true` no início, não comece a ação, mas processe o release de uma ação já iniciada [I].

Um `InputBinding` começa com `PressedThreshold=0,5`, `ReleasedThreshold=0,2`, `ResponseCurve=1` e `ClampMagnitudeToOne=true`. A curva quadrática aceita 1–10 e vale **só para thumbsticks em Direction2D** ([InputBinding, DOC](https://create.roblox.com/docs/reference/engine/classes/InputBinding); [Full API Dump 0.748.0.7481526, DUMP](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json)). A distância entre os dois thresholds funciona como histerese para entradas analógicas usadas como botão [I]. `Deadzone` aparece no DUMP como `NumberRange` **0,1–1**, mas não na doc lida. **Fórmula, forma e significado do segundo valor não foram confirmados** ([Full API Dump 0.748.0.7481526, DUMP](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json)). Staff disse em agosto de 2025 que o IAS já aplicava dead zones ([Resposta de staff sobre dead zones, STAFF](https://devforum.roblox.com/t/client-beta-input-action-system-is-now-available-to-publish-in-experiences/3890979/79)). O espelho usa 0,2–1 no movimento sob uma FFlag ([PlayerModule no espelho v0.749, ESPELHO](https://github.com/MaximumADHD/Roblox-Client-Tracker/tree/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule)), o que não prova o valor da câmera nem o do UIS. Compare `GetState()` no centro, nos eixos, nas diagonais e no máximo. **Não aplique uma segunda dead zone sem medir.** Só em um stick próprio lido por UIS, depois de medir o valor bruto, use a fórmula radial do núcleo [I].

**`MouseDelta` e `TouchDelta` do IAS são px/s** segundo o enum, e o anúncio também descreve velocidade. O guia diz “pixels”, mas o espelho multiplica o estado por `dt` ([Enum KeyCode, DOC](https://create.roblox.com/docs/reference/engine/enums/KeyCode); [IAS, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416); [Input Action System, DOC](https://create.roblox.com/docs/input/input-action-system); [CameraInput.lua no espelho, ESPELHO](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/CameraInput.lua)). Aplique `dt` **uma vez**. Já `UIS:GetMouseDelta()` devolve **deslocamento**, exige o mouse travado e inclui a sensibilidade do jogador ([UserInputService, DOC](https://create.roblox.com/docs/reference/engine/classes/UserInputService)). Não multiplique esse valor por `dt` [I]. Este módulo espera a ação Direction2D `ReplicatedStorage.Inputs.CameraContext.Look`, cujo `Scale` converte cada binding para rad/s:

```lua
-- Não executado no Studio. ModuleScript de cliente; chame step uma vez por frame,
-- em RenderPriority.Camera. Limites de pitch são exemplos.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local look = ReplicatedStorage:WaitForChild("Inputs"):WaitForChild("CameraContext")
	:WaitForChild("Look") :: InputAction
local yaw, pitch = 0, 0
local CameraLook = {}

function CameraLook.reset(newYaw: number, newPitch: number)
	yaw, pitch = newYaw, newPitch -- spawn, corte ou fim de cinematográfica
end

function CameraLook.step(dt: number, sensitivity: number, invertY: boolean): CFrame
	local rate = look:GetState() :: Vector2 -- rad/s depois de Scale
	local signY = if invertY then -1 else 1
	yaw -= rate.X * sensitivity * dt
	pitch = math.clamp(pitch - rate.Y * sensitivity * signY * dt,
		math.rad(-70), math.rad(75))
	return CFrame.fromOrientation(pitch, yaw, 0)
end

return CameraLook
```

Confira os sinais de mouse, stick e toque **separadamente**, porque eles podem diferir. Teste o mesmo gesto em 30, 60 e 120 FPS. Como o IAS representa o mouse como taxa, um frame longo exige conferir o ângulo acumulado, não só a sensação. Mostre a sensibilidade em °/s para o stick. Para mouse, exiba a escala própria do jogo: sem uma leitura confiável de counts, não prometa cm/360. Com zoom, recalcule a razão no mesmo eixo do `FieldOfView` **vertical**. Não faça `GetState` e UIS acumularem o mesmo gesto [I].

Não há UI oficial de remapping para jogadores, mas os bindings podem mudar em runtime ([Input Action Manager, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-input-action-manager/4965021); [InputBinding, DOC](https://create.roblox.com/docs/reference/engine/classes/InputBinding)). Crie ações por intenção, com conjuntos por dispositivo, conflito por contexto e opção de restaurar. Salve KeyCodes validados, **nunca referências a instâncias**. KeyCode segue a posição física da tecla; `GetStringForKeyCode` e `GetImageForKeyCode` dão o rótulo ou a imagem ([UserInputService, DOC](https://create.roblox.com/docs/reference/engine/classes/UserInputService)). `PreferredInput` pode alternar entre KeyboardAndMouse, Gamepad, Touch e **MicroGamepad** durante a sessão ([UserInputService, DOC](https://create.roblox.com/docs/reference/engine/classes/UserInputService)). Aceite todas as entradas, mas use histerese para trocar os prompts. Limpe holds e buffers ao abrir menu, perder foco, morrer ou trocar de contexto; não descarte o release de uma ação já iniciada. Para direções opostas (SOCD) em um controller próprio, teste a regra escolhida em cada dispositivo [I].

No **toque**, o modo pode ser UserChoice, DynamicThumbstick, ClickToMove ou Scriptable. Thumbstick, DPad e Thumbpad são deprecated ([Enum DevTouchMovementMode, DOC](https://create.roblox.com/docs/reference/engine/enums/DevTouchMovementMode)). `InputBinding.UIButton` liga botões próprios ([InputBinding, DOC](https://create.roblox.com/docs/reference/engine/classes/InputBinding)). Pan, pinch, long press e swipe existem no UIS, mas limiares públicos não foram encontrados ([UserInputService, DOC](https://create.roblox.com/docs/reference/engine/classes/UserInputService)). Dê posse ao dedo do início ao fim, conforme o protótipo, e trate perda de foco. Defina se arrastar cancela o tap e ofereça um botão equivalente a cada gesto. Use `ScreenInsets=CoreUISafeInsets` para UI interativa ([Enum ScreenInsets, DOC](https://create.roblox.com/docs/reference/engine/enums/ScreenInsets)). **Não foi encontrada API pública de tamanho físico ou DPI.** `ViewportDisplaySize` traz só categorias, e `ViewportSizeInMM` é restrito ([GuiService, DOC](https://create.roblox.com/docs/reference/engine/classes/GuiService); [Full API Dump 0.748.0.7481526, DUMP](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json)). Permita ajustar tamanho, posição e opacidade. Teste retrato, landscape, teclado virtual, notch e mãos diferentes em aparelhos reais. Os cerca de 60 px citados no layout padrão de abril ([CCL, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267)) **não são uma medida física nem um layout universal** [I].

UIS informa rotação do aparelho e presença de giroscópio, e `DeviceRotationChanged` exige janela em foco ([UserInputService, DOC](https://create.roblox.com/docs/reference/engine/classes/UserInputService)). A lista lida de KeyCode não tem gyro, e o suporte a gyro de gamepad **não foi confirmado**. Para mira por gyro no celular, a pessoa deve ativá-lo, calibrá-lo, pausá-lo e poder usar outro controle. Os eixos mudam com a orientação; se o evento só fornecer rotação, derive a diferença relativa com cuidado e teste saltos de orientação. Não prometa uma taxa fixa de amostragem [I].

`Player:GetNetworkPing()` mede RTT (ida e volta da rede) em **segundos**, sem desserialização nem processamento, e **não mede input até a tela** ([Player, DOC](https://create.roblox.com/docs/reference/engine/classes/Player)). Nenhuma API para isso foi encontrada. Responda no frame do input com pose e som locais e marque como pendente o que depende do servidor. Não use remote, `task.wait` ou carregamento no caminho da primeira resposta. Filme **botão e tela** com câmera rápida, repetindo por aparelho, FPS, controle, tela e rede. Compare um flash local com a ação real para separar cadeia e gameplay. Depois meça áudio e háptica. Registre mediana, p95, N e falhas. Um post de 2023 descreveu mudanças no processamento de input ([Update to Input Processing, 2023, ANÚNCIO, autor não confirmado como staff](https://devforum.roblox.com/t/update-to-input-processing/2232983)), mas o autor não aparecia no grupo `Roblox_Staff` no JSON consultado e o comportamento atual não foi confirmado. **Não deduza latência da ordem dos eventos** [I].

### Roblox 5.4: coyote, buffer e correções exigem posse e autoridade

Não foi encontrado coyote time ou buffering pronto e documentado no Humanoid. `UserInputService.JumpRequest` pode disparar **várias vezes** para um pedido ([UserInputService, DOC](https://create.roblox.com/docs/reference/engine/classes/UserInputService)). O espelho mostra que o controle padrão atualiza `Humanoid.Jump` por frame, portanto segurar pode pedir novos pulos ([ControlModule no espelho, ESPELHO](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/ControlModule/init.lua)). Use uma borda `Pressed` para cada pedido e, no Humanoid, combine estado e `FloorMaterial` para detectar apoio [I].

O script abaixo cobre **coyote** e o tap solto **antes** do pouso; o controle padrão mantém o pulo normal e o botão segurado. A ação Bool `Gameplay.Jump` precisa dos mesmos bindings padrão de teclado e gamepad, em um contexto sem Sink. **O botão touch padrão não é coberto.** Um botão próprio pode usar `UIButton`, mas precisa ser testado junto com o pulo nativo. Antes de knockback, pad, drop-down, saída intencional de escada ou teleporte, o sistema local responsável deve definir o atributo `BlockCoyote=true` no personagem. Ele só o limpa quando a saída termina.

```lua
-- Não executado no Studio. LocalScript em StarterCharacterScripts.
-- Automatic, com ownership local; NÃO usar em SA. Janelas e limite são
-- pontos de partida para playtest, não defaults da Roblox.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local character = script.Parent :: Model
local humanoid = character:WaitForChild("Humanoid") :: Humanoid
local root = character:WaitForChild("HumanoidRootPart") :: BasePart
local jump = ReplicatedStorage:WaitForChild("Inputs"):WaitForChild("Gameplay")
	:WaitForChild("Jump") :: InputAction

local COYOTE, BUFFER, MAX_RISE = 0.10, 0.12, 2 -- s, s, studs/s
local supportedAt, pressedAt = -math.huge, -math.huge
local jumpConsumed = false

local function isSupported(state: Enum.HumanoidStateType): boolean
	return (state == Enum.HumanoidStateType.Running
		or state == Enum.HumanoidStateType.Landed)
		and humanoid.FloorMaterial ~= Enum.Material.Air
end

jump.Pressed:Connect(function()
	pressedAt = os.clock() -- chegada do evento, não o instante físico do botão
end)

humanoid.StateChanged:Connect(function(_, new)
	if new == Enum.HumanoidStateType.Jumping then
		jumpConsumed = true
		supportedAt, pressedAt = -math.huge, -math.huge
	end
end)

RunService.PreSimulation:Connect(function()
	local now = os.clock()
	local state = humanoid:GetState()
	local supported = isSupported(state)
	if supported then
		supportedAt, jumpConsumed = now, false
	end

	-- Saída bloqueada ou impulso para cima apaga o direito, não só o suspende.
	local rising = state == Enum.HumanoidStateType.Freefall
		and root.AssemblyLinearVelocity.Y > MAX_RISE
	if character:GetAttribute("BlockCoyote") == true or rising then
		supportedAt = -math.huge
	end

	local buffered = now - pressedAt <= BUFFER
	local coyote = state == Enum.HumanoidStateType.Freefall
		and now - supportedAt <= COYOTE and not jumpConsumed
	local releasedBuffer = supported and not jump:GetState()
	if buffered and (coyote or releasedBuffer) and humanoid.Health > 0
		and humanoid:GetStateEnabled(Enum.HumanoidStateType.Jumping) then
		jumpConsumed = true -- consome pedido e direito antes do evento Deferred
		supportedAt, pressedAt = -math.huge, -math.huge
		humanoid:ChangeState(Enum.HumanoidStateType.Jumping)
	end
end)
```

**Não foi confirmado se `ChangeState(Jumping)` substitui ou soma a velocidade vertical da queda**, nem a ordem em relação a um pulo nativo no mesmo passo. Estas contas mostram por que medir o ápice é obrigatório. Elas usam `g=196,2`, JumpHeight ideal de 7,2 studs e 16 studs/s [C].

| Janela | Alcance extra | Queda e `vy` na ativação | Ápice se substituir `vy` | Ápice se somar o impulso |
|---|---:|---:|---:|---:|
| 0,10 s | 1,6 stud | −0,981 stud; −19,62 studs/s | ≈6,22 studs acima da borda | ≈1,88 |
| 0,20 s | 3,2 studs | −3,924 studs; −39,24 studs/s | ≈3,28 studs | **≈3,43 studs abaixo da borda** |

Teste taps no chão com press e release no mesmo frame, hold, dois taps, −1/0/+1 passo em cada borda da janela e velocidades altas. Inclua escada, água, assento, drop-down, pad, knockback, respawn e plataformas móveis. Um elevador rápido pode ultrapassar `MAX_RISE` e perder o coyote: use a velocidade relativa se isso for importante. A carga aérea não existe neste exemplo; se houver pulo duplo, adicione um único consumidor para chão, coyote e ar. **Este script e o da seção 5.1 armazenam estados separados; teste a ordem ou una os dois antes de usá-los juntos.** Um pulo guardado já solto pode sofrer o corte na hora e virar o pulo mínimo. Isso precisa ser uma decisão [I].

No SA, não porte `os.clock()` e eventos de render. Processe a InputAction do Player em `BindToSimulation` a 60 Hz e guarde em atributos simulados `SupportedAt`, `PressedAt` e o número da borda consumida. Use `time()` e deixe VFX fora da resimulação ([Server Authority, DOC](https://create.roblox.com/docs/projects/server-authority); [Server Authority, técnicas, DOC](https://create.roblox.com/docs/projects/server-authority/techniques)). **Uma borda e um direito devem produzir no máximo um pulo previsto, mesmo após rollback.** A ordem dos estados nativos também precisa ser medida [I]. A CCL2 tem `TimedLabels`, que podem ser definidos em OnStart ou OnStop e consumidos. Seus callbacks precisam ser determinísticos, sem yield ([CCL, custom abilities, DOC](https://create.roblox.com/docs/characters/character-controller-library/custom-abilities)). Um label ao sair do chão serve para coyote; outro estado, na borda do input, pode servir para buffer. **A doc e o changelog divergem sobre a API:** prefira o changelog de 05/11 e confira o pacote instalado. A habilidade Jumping padrão também reage ao input, então coordene a exclusão. Sem suporte released, não publique dependendo dessa versão [I].

Para **cantos e bordas**, meça sobreposição, teste pequenos deslocamentos em ordem e confirme **caminho e volume final**. No SA, isso ocorre na simulação; no Automatic, no network owner. Faça sweep e overlap query, porque um cast não vê a sobreposição inicial. Se `Margin` indicar o contato cedo ([Shapecasts com Margin e SizeGradient, ANÚNCIO](https://devforum.roblox.com/t/upgrading-shapecasts-margins-size-gradients-optimizations-and-more/4963119)), descubra quanto vem da margem. Limite a correção por ação e trate degrau, quina, ledge, mantle e dash como eventos separados. Um snap vertical curto corrige um quase pouso; **um mantle é uma ação com estado, animação e cancelamento** [I]. Teste rampa, elevador, beirada móvel, streaming ausente e avatar extremo.

Em **magnetismo e aim assist**, comece com menor sensibilidade perto do alvo e permita resistência do jogador. Separe isso de mover a câmera, o corpo ou o hit. Limite distância, ângulo e velocidade e rejeite alvos atrás da parede antes da pontuação. Use histerese, mas permita trocar por input claro. Não aplique automaticamente a todos os dispositivos e ofereça ajuste e desligamento. Em PvP, informe a regra. O cliente pode ajudar a apontar, mas o **servidor verifica estado, time, alcance, obstrução, cooldown e posição plausível**. Ele não aceita dano nem “fui ajudado” como prova [I].

### Roblox 5.5: feedback local precisa voltar ao estado original

`AnimationTrack:AdjustSpeed(0)` pausa uma track. A página lida não garante como essa mudança replica ([AnimationTrack, DOC](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack)). `ParticleEmitter.TimeScale` aceita 0–1, e zero congela as partículas ([ParticleEmitter, DOC](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter)). O código abaixo pausa **só a apresentação no cliente**, usa o maior fim previsto e limita cada cadeia a 0,20 s. Ele ainda precisa de um limite de frequência, porque outra cadeia pode começar logo depois. Em horda, agrupe hits.

```lua
-- Não executado no Studio. Apresentação local; não usar como regra nem em SA.
-- Tetos são exemplos para playtest.
local MAX_PAUSE, MAX_TOTAL = 0.12, 0.20 -- segundos
type Pause = {
	startedAt: number,
	finish: number,
	speeds: {[AnimationTrack]: number},
}
local active: {[Animator]: Pause} = {} -- cada chave sai em até MAX_TOTAL, salvo atrasos do scheduler

local function release(animator: Animator, pause: Pause)
	local remaining = pause.finish - os.clock()
	if remaining > 0 then
		task.delay(remaining, release, animator, pause)
		return
	end
	active[animator] = nil
	for track, speed in pause.speeds do
		-- Não desfaz velocidade que outro sistema já alterou.
		if track.IsPlaying and track.Speed == 0 then
			track:AdjustSpeed(speed)
		end
	end
end

local function hitStop(animator: Animator, seconds: number)
	if not (seconds > 0) then return end -- também rejeita NaN
	local now = os.clock()
	local existing: Pause? = active[animator]
	local pause: Pause = existing or {startedAt = now, finish = now, speeds = {}}
	active[animator] = pause
	pause.finish = math.min(
		math.max(pause.finish, now + math.min(seconds, MAX_PAUSE)),
		pause.startedAt + MAX_TOTAL
	)
	for _, track in animator:GetPlayingAnimationTracks() do
		if pause.speeds[track] == nil and track.Speed ~= 0 then
			pause.speeds[track] = track.Speed
			track:AdjustSpeed(0)
		end
	end
	if not existing then
		task.delay(pause.finish - now, release, animator, pause)
	end
end
```

O chamador filtra IDs repetidos. Uma track iniciada durante a pausa pode continuar até o próximo hit, e outro sistema que pause a mesma track em zero precisa ser coordenado. Teste morte, interrupção, AJU e se o próprio personagem replica a pausa aos demais. No SA, **defina se a pausa é regra ou apenas visual**. Se for regra, ela precisa ser prevista e reversível em todos os peers. Se for visual, limite o desvio da hitbox. Com Reduced Motion, o hit stop decorativo também precisa de opção; não altere uma pausa que faça parte do equilíbrio sem avisar [I].

O shake restaura a câmera **antes** dos leitores em Input, conforme a ordem de prioridades. Essa escolha é inferência e a compatibilidade com cada CameraType ainda precisa de teste. Coloque o código em um ModuleScript exigido uma vez por um LocalScript em `StarterPlayerScripts`.

```lua
-- Não executado no Studio. Rotação local sobre a câmera padrão.
-- Frequência, ângulo e queda são pontos de partida para playtest.
local GuiService = game:GetService("GuiService")
local RunService = game:GetService("RunService")
local VRService = game:GetService("VRService")

local Shake = {}
local MAX_ANGLE, DECAY, NOISE_RATE = math.rad(1.2), 1.8, 8 -- rad, 1/s, células/s
local REFERENCE_TAN = math.tan(math.rad(70) / 2)
local trauma, phase, userScale = 0, 0, 1
local shakenCamera: Camera? = nil
local base: CFrame? = nil
local written: CFrame? = nil

function Shake.add(amount: number)
	if not (amount > 0) then return end -- ignora zero, negativo e NaN
	trauma = math.min(trauma + amount, 1)
end

function Shake.setScale(scale: number)
	userScale = if scale == scale then math.clamp(scale, 0, 1) else 0
end

-- Mira, hits e queries usam esta pose, inclusive em PreSimulation e Heartbeat.
function Shake.getStableCFrame(): CFrame?
	local camera = workspace.CurrentCamera
	if not camera then return nil end
	if camera == shakenCamera and base and written
		and camera.CFrame:FuzzyEq(written, 1e-4) then
		return base
	end
	return camera.CFrame
end

RunService:BindToRenderStep("ShakeRestore", Enum.RenderPriority.Input.Value - 1, function()
	if shakenCamera and base and written
		and shakenCamera.CFrame:FuzzyEq(written, 1e-4) then
		shakenCamera.CFrame = base -- não apaga uma câmera mudada por outro sistema
	end
	shakenCamera, base, written = nil, nil, nil
end)

RunService:BindToRenderStep("ShakeApply", Enum.RenderPriority.Camera.Value + 1, function(dt)
	trauma = math.max(0, trauma - DECAY * dt)
	local camera = workspace.CurrentCamera
	if not camera or trauma == 0 or userScale == 0
		or GuiService.ReducedMotionEnabled or VRService.VREnabled then
		return
	end

	phase += dt * NOISE_RATE
	local power = trauma * trauma * userScale
	local zoom = math.min(1, math.tan(math.rad(camera.FieldOfView) / 2) / REFERENCE_TAN)
	local amplitude = MAX_ANGLE * power * zoom
	-- Sementes fracionárias: coordenadas inteiras fixas podem reduzir ou zerar o ruído.
	local x = math.clamp(math.noise(1.37, phase, 0.71), -1, 1) * amplitude
	local y = math.clamp(math.noise(5.83, phase, 2.29), -1, 1) * amplitude

	shakenCamera, base = camera, camera.CFrame
	camera.CFrame = camera.CFrame * CFrame.Angles(x, y, 0)
	written = camera.CFrame
end)

return Shake
```

Com FOV vertical de 70°, 1,2° de pitch desloca a mira em cerca de **16,2 px** numa imagem com 1.080 px de altura [C]. O módulo não mantém a retícula na mira estável, então projete-a ou zere o shake em ADS. Scripts em Camera+1 ou depois podem ler a câmera com shake ou substituí-la; **reúna todos os efeitos em um compositor**. Depois de atualizar o PlayerModule, teste shake contínuo por um minuto com câmera parada, gamepad, toque e câmera seguindo o personagem. Confira também troca de câmera, corte, baixo FPS e `ReducedMotionEnabled`. O código não adiciona shake em VR. O zoom só reduz o ângulo e não garante conforto [I].

`Model:ScaleTo` e `BasePart.Size` alteram física ou massa, portanto **não são squash visual neutro** ([Model, DOC](https://create.roblox.com/docs/reference/engine/classes/Model); [BasePart, DOC](https://create.roblox.com/docs/reference/engine/classes/BasePart)). Para squash, use um clone visual sem colisão nem query e a escala `sx=sz=1/√sy`. Em rigs, bones e `Transform` aceitam CFrame, não escala não uniforme [I]. `Bone.Transform` e `Motor6D.Transform` não replicam ([Bone, DOC](https://create.roblox.com/docs/reference/engine/classes/Bone); [Motor6D, DOC](https://create.roblox.com/docs/reference/engine/classes/Motor6D)). Em AJU, respeite `Transform` e `EvaluationThrottled`, como na seção 5.1. Não altere HipHeight, collider, hurtbox ou RootPart. SpecialMesh e EditableMesh precisam de testes próprios de aparência, custo e permissões [I].

Um pedido `ParticleEmitter:Emit()` emite **16** partículas por padrão. O guia limita `Rate` a 400/s por emissor, **100/s no mobile**, e `Lifetime` a 20 s ([ParticleEmitter, DOC](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter); [Particle emitters, DOC](https://create.roblox.com/docs/effects/particle-emitters)). A Roblox ainda trabalhava, em 05/11, para reduzir menos o Rate em qualidade baixa; **isso não garante o que acontece com Emit** ([Qualidade automática e draw distance, ANÚNCIO](https://devforum.roblox.com/t/increasing-the-minimum-draw-distance-to-500-studs-and-other-auto-quality-level-improvements/4977292)). Use poucos bursts, controle overdraw e mantenha a forma principal sem depender da quantidade. Em Trail, limpe os segmentos no teleporte. Beam é uma curva cúbica entre Attachments ([Beam, DOC](https://create.roblox.com/docs/reference/engine/classes/Beam)). Até **255 Highlights** aparecem por cliente, e os desativados também ocupam vagas. O primeiro pode custar até 1 ms de GPU no mobile ([Highlight, DOC](https://create.roblox.com/docs/reference/engine/classes/Highlight)). Destrua Highlights sem uso, em vez de deixá-los desativados num pool, e prefira outra marca para hits frequentes [I].

`Sound` é chamado de legado, mas **não está deprecated**. O novo grafo liga AudioPlayer a emissores e saídas com Wires ([Sound, DOC](https://create.roblox.com/docs/sound); [Audio, DOC](https://create.roblox.com/docs/audio)). `Sound.Volume` vai de 0 a 10, com default 0,5. `AudioPlayer.Volume` e `AudioFader.Volume` também vão de 0 a 10, com default 1 ([Sound, DOC](https://create.roblox.com/docs/reference/engine/classes/Sound); [AudioPlayer, DOC](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer); [AudioFader, DOC](https://create.roblox.com/docs/reference/engine/classes/AudioFader); [Full API Dump 0.748.0.7481526, DUMP](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json)). Trocar de API exige nova mixagem. `AudioPlayer:Play(atTime)` usa `SoundService:GetMixerTime()` em segundos. **O relógio muda entre máquinas e não mede a latência de saída** ([AudioPlayer, DOC](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer); [SoundService, DOC](https://create.roblox.com/docs/reference/engine/classes/SoundService)). Pré-carregue os sons curtos e trate falhas. Use pools com limite, não some sons iguais e preserve os sinais essenciais. Som preso a um objeto 3D para quando o objeto sai do streaming ([Streaming techniques, DOC](https://create.roblox.com/docs/workspace/streaming/techniques)). Para ritmo, agende em **cada cliente** e ofereça calibração; isso não sincroniza clientes nem o Bluetooth [I].

`HapticEffect` cobre vários celulares, gamepads e Quest Touch, com motores que variam. Suas curvas usam **milissegundos** e intensidade de 0 a 1, e gamepad large left/right não é compatível com PC ([HapticEffect, DOC](https://create.roblox.com/docs/reference/engine/classes/HapticEffect)). `HapticService` está **deprecated**; não presuma que o novo efeito segue a mesma preferência global ([HapticService, DOC](https://create.roblox.com/docs/reference/engine/classes/HapticService)). Nenhum método para detectar a saída foi encontrado.

```lua
-- Não executado no Studio. Cliente. Curva de exemplo; testar em cada motor.
local effect = Instance.new("HapticEffect")
effect.Type = Enum.HapticEffectType.Custom
effect:SetWaveformKeys({
	FloatCurveKey.new(0, 0.9, Enum.KeyInterpolationMode.Linear),
	FloatCurveKey.new(55, 0.35, Enum.KeyInterpolationMode.Linear),
	FloatCurveKey.new(110, 0, Enum.KeyInterpolationMode.Linear),
}) -- tempos em milissegundos
effect.Parent = workspace

local function stopHaptics()
	effect:Stop() -- chame em pausa, morte, perda de foco e troca de dispositivo
end

local function impact(showVisual: () -> (), playSound: () -> (), hapticsEnabled: boolean)
	showVisual() -- use uma versão sem flash quando necessário
	playSound() -- som e imagem não dependem da háptica
	if hapticsEnabled then
		effect:Stop()
		effect:Play()
	end
end
```

Use uma opção própria, porque `HapticEffect` não garante saída. Limite a frequência e pare efeitos em loop. `Ended` não dispara em loops nem depois de `Stop` ([HapticEffect, DOC](https://create.roblox.com/docs/reference/engine/classes/HapticEffect)). Uma vibração não pode ser o único sinal. Teste motores, curva, posição, raio e bateria no hardware [I].

### A rede separa resposta prevista de resultado confirmado

No modelo Automatic, mostre no cliente movimento e whoosh neutro quando a ação local for aceita. Deixe **dano, morte, cooldown, munição e placar para o servidor**. Quando a confirmação chegar, acrescente o resultado sem repetir a pausa e o efeito neutro. Se for recusada, remova só o que era provisório. Para outros jogadores, interpole visuais e trate correções; não extrapole muito personagens que mudam de direção [I]. RemoteEvent e UnreliableRemoteEvent permitem cada um **cerca de 500 requests/s por cliente no envio ao servidor**. A cota é compartilhada pelos eventos **do mesmo tipo**, não por instância ([RemoteEvent, DOC](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent); [UnreliableRemoteEvent, DOC](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent)). Payload acima de **1.000 bytes** em UnreliableRemoteEvent é descartado; entrega e ordem não são garantidas ([UnreliableRemoteEvent, DOC](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent)). Use-o só para o dado descartável mais recente, com número de sequência. Envie ataques e confirmações por RemoteEvent. Valide e limite também o que será retransmitido, inclusive VFX ([Client-server boundary, DOC](https://create.roblox.com/docs/scripting/security/client-server-boundary)).

Este exemplo valida um alvo em **melee curto**. Não serve para shooter rápido, não compensa latência e confia em posições que podem vir do cliente dono. Adicione arma, time, estado e checagem de movimento antes de usar em produção.

```lua
-- Não executado no Studio. Script em ServerScriptService; modelo Automatic.
-- Alcance, cooldown, dano e limite de pedidos são apenas exemplos.
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local requestHit = ReplicatedStorage:WaitForChild("HitRequest") :: RemoteEvent
local confirmed = ReplicatedStorage:WaitForChild("HitConfirmed") :: RemoteEvent

local RANGE, COOLDOWN, DAMAGE, REQUEST_GAP = 9, 0.45, 12, 0.05
local nextRequest: {[Player]: number} = {}
local nextAttack: {[Player]: number} = {}

local function getBody(player: Player): (Model?, BasePart?, Humanoid?)
	local character = player.Character
	if not character then return nil, nil, nil end
	local root = character:FindFirstChild("HumanoidRootPart")
	local humanoid = character:FindFirstChildOfClass("Humanoid")
	if not (root and root:IsA("BasePart") and humanoid) then return nil, nil, nil end
	return character, root, humanoid
end

requestHit.OnServerEvent:Connect(function(player: Player, target: unknown, attackId: unknown)
	local now = os.clock()
	if now < (nextRequest[player] or 0) then return end
	nextRequest[player] = now + REQUEST_GAP -- também limita payloads inválidos
	if now < (nextAttack[player] or 0) then return end
	if typeof(target) ~= "Instance" or not target:IsA("Player") or target == player then return end
	if typeof(attackId) ~= "string" or #attackId == 0 or #attackId > 36 then return end

	local attackerModel, attackerRoot, attackerHumanoid = getBody(player)
	local targetModel, targetRoot, targetHumanoid = getBody(target)
	if not (attackerModel and attackerRoot and attackerHumanoid
		and targetModel and targetRoot and targetHumanoid) then return end
	if attackerHumanoid.Health <= 0 or targetHumanoid.Health <= 0 then return end
	-- Adicione aqui: arma, time, estado, direção do ataque e posição plausível.

	nextAttack[player] = now + COOLDOWN -- um erro de alcance também gasta o cooldown
	local delta = targetRoot.Position - attackerRoot.Position
	if not (delta.Magnitude <= RANGE) then return end -- rejeita NaN e distância inválida

	local params = RaycastParams.new()
	params.ExcludeInstances = {attackerModel, targetModel}
	params.RespectCanCollide = true -- prefira um grupo próprio para linha de visão
	if workspace:Raycast(attackerRoot.Position, delta, params) then return end

	targetHumanoid:TakeDamage(DAMAGE)
	confirmed:FireClient(player, attackId, target)
end)

Players.PlayerRemoving:Connect(function(player)
	nextRequest[player], nextAttack[player] = nil, nil
end)
```

O cliente guarda IDs pendentes, define timeout e confirma cada ID **uma vez**. Se o protocolo puder reenviar pedidos, o servidor também precisa guardar resultados por ID. O raio entre raízes ignora a hitbox real, a direção do golpe e as coberturas parciais. Em grupos, faça uma query limitada e decida se um terceiro personagem bloqueia. **Não use um timestamp escolhido pelo cliente para rewind.** No SA, calcule hits críticos na simulação. Efeitos presos ao estado verificam `IsResimulating` **e** ID, porque uma correção pode criar um evento novo e válido. Remotes não ordenam o mesmo passo da simulação. Rewind pronto no SA não foi confirmado: staff disse em julho que estava em estudo ([Server Authority, respostas de staff, STAFF](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993)). Para Tools, o anúncio fala em suporte completo, mas a doc posterior diz que **não é completo** e proíbe EquipTool e UnequipTools na simulação ([Server Authority, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993); [Server Authority, DOC](https://create.roblox.com/docs/projects/server-authority)). Prefira a doc mais recente e teste respawn, rejeição e servidor lotado [I].

### Acessibilidade e aparelhos modestos entram no protótipo

`GuiService.ReducedMotionEnabled` informa que o jogador quer efeitos de movimento reduzidos **ou removidos** ([GuiService, DOC](https://create.roblox.com/docs/reference/engine/classes/GuiService)). A propriedade não aplica sozinha as mudanças ao código do jogo [I]. Zere shake, roll, FOV kick, parallax e hit stop decorativo; use corte ou fade curto em câmeras autorais e mantenha informação sem movimento. Ofereça opções separadas para shake, FOV, flashes, vibração, inversões, aim assist, hold/toggle e tamanho de botões. **Reduced Motion não detecta fotossensibilidade.** Este trecho só publica um atributo; ele não altera o módulo de shake, que já lê a preferência.

```lua
-- Não executado no Studio. LocalScript; outros sistemas devem ler o atributo.
local GuiService = game:GetService("GuiService")

local function applyMotionPreference()
	local reduced = GuiService.ReducedMotionEnabled
	script:SetAttribute("MotionScale", if reduced then 0 else 1)
	-- Aplique também a FOV kick, parallax, hit stop decorativo e transições.
end

GuiService:GetPropertyChangedSignal("ReducedMotionEnabled"):Connect(applyMotionPreference)
applyMotionPreference()
```

Na fonte de 25/11, nenhuma regra Roblox específica sobre frequência, área ou brilho de flashes foi encontrada, e o guia de ratings não traz essa categoria ([Repositório Creator Docs, commit 47ec857d, DOC](https://github.com/Roblox/creator-docs/tree/47ec857d6a0805124d089d3a2f68d970ccbf70d0/content/en-us); [Content ratings, DOC](https://create.roblox.com/docs/production/promotion/content-ratings)). **Isso não significa que flashes sejam permitidos ou seguros.** As Community Standards completas e as regras de cada loja não foram lidas. Revise as [políticas atuais](https://about.roblox.com/community-standards), use o modo seguro por padrão e analise o vídeo final com ferramenta especializada. O guia de console também desaconselha vibração constante ou háptica em excesso ([Console guidelines, DOC](https://create.roblox.com/docs/production/publishing/console-guidelines)). Em VR, confira conforto e taxa de frames no headset.

A doc descreve Android como cerca de **65% da base de jogadores de um jogo típico**. Cerca de 60% desse grupo tem 2–4 GB de RAM, e mais de 50% da base da Roblox está entre 10.000 e 20.000 no PassMark ([Test on hardware, DOC](https://create.roblox.com/docs/performance-optimization/test-on-hardware)). São dados gerais: consulte o Performance Dashboard do **seu** jogo. O Performance Simulator limita a qualidade gráfica típica e a RAM, **sem simular CPU, GPU ou calor**. A RAM só afeta o streaming no cliente em playtests com StreamingEnabled ([Performance Simulator, ANÚNCIO](https://devforum.roblox.com/t/test-graphics-and-memory-on-lower-end-devices-with-the-performance-simulator/4979313)). Faça sessões de **10–15 minutos** em celular modesto para testar calor ([Test on hardware, DOC](https://create.roblox.com/docs/performance-optimization/test-on-hardware)). A distância mínima de renderização no nível gráfico 1 mudou de **200 para 500 studs**, e o valor ainda pode mudar ([Qualidade automática e draw distance, ANÚNCIO](https://devforum.roblox.com/t/increasing-the-minimum-draw-distance-to-500-studs-and-other-auto-quality-level-improvements/4977292)). Reteste a legibilidade.

A 60 FPS, **tudo** divide 16,67 ms; a 30, 33,33 ms [C]. Separe a CPU do cliente, a GPU, o streaming e a CPU do servidor, e não aceite só a média. Registre p50, p95 e p99 com amostra suficiente. Limite queries por frame e reutilize params, mas **não reduza a cadência do input, a regra de colisão ou a janela do buffer para economizar**. Corte primeiro overdraw e decoração. Collision Summaries custam mais conforme cresce o número de partes **assinadas** ([Collision Summaries, ANÚNCIO](https://devforum.roblox.com/t/collision-summaries-api-detailed-collision-data-from-the-engine/4918568)), e SA exige mais CPU do servidor ([Server Authority, DOC](https://create.roblox.com/docs/projects/server-authority)). Use MicroProfiler e Developer Console também no jogo publicado ([Test on hardware, DOC](https://create.roblox.com/docs/performance-optimization/test-on-hardware)). Frustum Streaming, partículas e Highlights precisam de medição no conteúdo real [I].

### O diagnóstico Roblox distingue engine, posse e apresentação

A matriz geral ainda vale. A tabela abaixo acrescenta verificações próprias da Roblox. Os testes e as primeiras correções são inferências baseadas nos fatos das seções anteriores.

| Sintoma | Verifique primeiro | Teste que separa as causas | Primeira ação |
|---|---|---|---|
| Aceleração não muda | GroundController ativo e fricção | Mesmo avatar em pisos com fricções diferentes | Ajustar o limitador |
| Controle aéreo varia por avatar | `AssemblyMass`, peças e Tools | Registrar massa e aceleração em dois avatares | Padronizar ou compensar dentro de limites |
| Pulo errado | `UseJumpPower`, template e gravidade | Medir `vy` inicial e ápice com cada modo | Usar um modo e recalibrar |
| Gravidade própria age na água | Estado e `AssemblyMass` | Entrar em água, assento, escada e ragdoll | Zerar a força fora dos estados aceitos |
| Sensor de chão sempre vazio | `SearchDistance=0` ou UpDirection | Cast visual junto ao sensor | Configurar o sensor e a direção |
| Pulo acontece duas vezes | `JumpRequest`, pulo nativo, script ou Deferred | Comparar um ID ao longo de cada passo | Um consumidor por pedido |
| Coyote perde altura | `ChangeState`, `vy` e plataforma | Filmar e registrar ápice parado, caindo e subindo | Medir se substitui ou soma; ajustar a regra |
| Touch não usa coyote | Botão padrão fora da ação | Comparar botão próprio, teclado e controle | Ligar um botão próprio e testar com o nativo |
| Câmera deriva após shake | Offset não restaurado ou outro compositor | Comparar `base`, `written` e CFrame antes do Input | Um dono e restauração verificada |
| Câmera atravessa após zoom | FOV, near plane, streaming ou pose final | Desenhar o volume nos limites e na pose final | Recalcular e revalidar |
| Mouse muda com FPS | Delta tratado na unidade errada | Mesmo gesto em 30/60/120 FPS | IAS × `dt`; UIS sem `dt` |
| Stick tem zona morta grande | IAS + filtro próprio | Plotar o `GetState()` sem curva | Remover a etapa repetida |
| Câmera do stick para | `StateChanged` usado em vez de estado | Segurar o stick sem mexer | Consultar `GetState()` |
| Botão fica preso | Sink, foco, contexto ou release descartado | Segurar em cada transição | Reset e release mesmo com UI ativa |
| UI tocável fica sob o sistema | `ScreenInsets` ou notch | Rodar device real em cada orientação | `CoreUISafeInsets` e layout ajustável |
| Movimento SA parece 30 Hz | Frequência do callback ou carga | Comparar Hz30, Hz60 e FPS do servidor | Definir Hz60 e corrigir carga |
| Efeito SA aparece duas vezes | Resimulação ou evento corrigido | Forçar rollback e contar IDs | `IsResimulating` e deduplicação |
| Atraso piora com mais gente no SA | Servidor, predição ou problema relatado | Mesma build com ping e número de jogadores controlados | Reduzir carga; reavaliar SA se persistir |
| Junta ou pose volta ao normal | AJU, Animator ou escrita em C0 | Desligar a pose e testar `Transform` por fase | Escrever no momento correto |
| Animação congela depois do hit | Pausas sobrepostas, interrupção ou troca de track | Dois hits longos e curtos, morte e respawn | Um dono, maior fim e teto |
| Som some à distância | Streaming, limite de vozes ou RollOff | Comparar PlayLocalSound e som 3D na mesma build | Separar o aviso essencial do som mundial |
| Highlight não aparece | Limite de 255, inclusive desativados | Contar todas as instâncias | Destruir as ociosas |
| Háptica não aparece | Motor, posição, opção ou suporte | Outro aparelho, sempre com som e imagem | Manter fallback e mostrar uma opção honesta |
| Hit válido é recusado | Posições, cooldown, streaming ou linha de visão | Registrar motivo e posição **do servidor** | Corrigir a checagem; não confiar no cliente |
| Studio parece bom e celular trava | CPU/GPU, calor, memória ou conteúdo | Mesma cena publicada, com perfil longo | Corrigir o gargalo medido |

### Studio encontra bugs; aparelho e servidor real validam a resposta

O Device Simulator testa layout e troca de aparelho ([Device e Network Simulator, ANÚNCIO](https://devforum.roblox.com/t/full-release-new-device-simulator-toolbar-and-network-simulator/4861695)). O Controller Emulator testa tipos de gamepad e conexão ([Controller Emulator, DOC](https://create.roblox.com/docs/studio/controller-emulator)). Não há base nas fontes para aprovar drift, háptica, latência ou ergonomia com eles [I]. O Network Simulator soma atraso, jitter e perda à conexão real. Clique em **Apply** após cada mudança. **O perfil padrão já soma 8 ms em cada direção; use zero como linha de base** ([Network Simulator, DOC](https://create.roblox.com/docs/studio/network-simulator)).

| Perfil da documentação ([Network Simulator, DOC](https://create.roblox.com/docs/studio/network-simulator)) | Entrada: atraso / jitter / perda | Saída: atraso / jitter / perda |
|---|---:|---:|
| Ideal Fiber | 8 ms / 0 ms / 0% | 8 ms / 0 ms / 0% |
| Wired | 25 ms / 3 ms / 0% | 25 ms / 3 ms / 0% |
| Wi-Fi | 30 ms / 12 ms / 0,2% | 30 ms / 15 ms / 0,3% |
| 4G | 45 ms / 20 ms / 0,4% | 55 ms / 30 ms / 0,5% |
| 3G | 150 ms / 70 ms / 0,5% | 180 ms / 90 ms / 0,5% |

`StudioTestService` cria testes com até **oito clientes**. `CreateVirtualInput()` simula teclado, mouse e ponteiro só no Studio e pode devolver `nil` ([Testing modes, DOC](https://create.roblox.com/docs/studio/testing-modes); [UserInputService, DOC](https://create.roblox.com/docs/reference/engine/classes/UserInputService)). Automatize pulo, parada, janela, rampa, câmera, cleanup e mensagens repetidas. Rode 30, 60 e 120 FPS quando possível. No SA, compare Hz30 e Hz60 e force resimulação. Use os visualizadores de shapecast, ownership, timestep e SA ([Shapecasts com Margin e SizeGradient, ANÚNCIO](https://devforum.roblox.com/t/upgrading-shapecasts-margins-size-gradients-optimizations-and-more/4963119); [Network ownership, DOC](https://create.roblox.com/docs/physics/network-ownership); [Adaptive timestepping, DOC](https://create.roblox.com/docs/physics/adaptive-timestepping); [Server Authority, DOC](https://create.roblox.com/docs/projects/server-authority)). Depois teste perfis de rede zero, Wi-Fi e 3G com vários clientes. **Feche a validação em build publicada, servidor cheio, ping real e aparelhos modestos** [I].

| Item [I] | No Studio | Em aparelho, servidor ou com pessoas |
|---|---|---|
| Personagem e assistência | Ápice, paradas, bordas, rampas, plataformas e replay | Peso percebido, justiça e atraso com ping real |
| Câmera | Cantos, streaming, proporções, pose final, corte e VR simulado | Leitura, enjoo, notch e conforto em headset |
| Controles | Estados, bindings, curvas, foco e trocas | Drift, alcance, fadiga, latência e toque real |
| Juice | Duplicatas, cleanup, morte e níveis gráficos | Clareza, áudio, calor, motores e flash no vídeo final |
| Rede ou SA | Clientes locais, perda, ressimulação e rejeição | Servidor cheio, jitter, rota longa e carga real |
| Acessibilidade | Opções, 0% e troca em runtime | Pessoas e tecnologias diversas, sem provocar sintomas |

Um gate Roblox exige ações consumidas uma vez, ápice dentro da faixa e câmera final válida. Os efeitos precisam voltar ao estado original, cada hit precisa ser confirmado no servidor e cada meta precisa passar no pior aparelho escolhido. Registre place, commit, flags, template, avatar, AuthorityMode, device, FPS, ping, qualidade e versão do Roblox. **Não afirme que um exemplo Luau funciona antes de executá-lo na mesma build e no mesmo modo de autoridade** [I].

### A cobertura mostra onde a plataforma termina

**Suportado** indica que há API ou comportamento direto, não que o resultado foi testado. **Parcial** exige código próprio ou tem limite. **Não suportado** não funciona nas condições descritas. **Não confirmado** indica falta de evidência. A classificação sintetiza as fontes das seções anteriores [I].

| Item | Situação em 30/11/2026 | Alternativa ou cuidado |
|---|---|---|
| 5.1 Locomoção | **Suportado** por Humanoid ou CCL base | Meça no personagem real |
| 5.1 Aceleração e frenagem | **Parcial** | GroundController ou controller próprio; sem propriedade pública no Humanoid |
| 5.1 Controle aéreo | **Parcial** | AirController ou controller próprio; compare a massa |
| 5.1 Pulo | **Suportado** | Defina o modo e meça o ápice |
| 5.1 Pulo variável, gravidade por fase e peso | **Parcial** | VectorForce, impulso único, pose e feedback |
| 5.1 Rampas | **Suportado** por `MaxSlopeAngle` | Teste a CCL e superfícies extremas |
| 5.1 Degraus | **Parcial** | Rampa de colisão ou sweeps; altura máxima não confirmada |
| 5.1 Plataformas móveis | **Parcial** | Meça a velocidade relativa, rotação e saída |
| 5.1 Root motion e peso das juntas | **Parcial** | Um dono; respeite AJU e Animator |
| 5.2 Primeira pessoa | **Suportado** na câmera padrão | Braços locais são código próprio |
| 5.2 FOV separado para view model | **Não confirmado** | Modelo e distância; teste clipping |
| 5.2 Terceira pessoa | **Suportado** na câmera padrão | Mira de ombro e colisão em Scriptable são próprias |
| 5.2 Lateral, isométrica e top-down em perspectiva | **Parcial** | Scriptable com composição própria |
| 5.2 Ortográfica publicada ou em VR | **Não suportado** | Beta só no Studio e sem VR |
| 5.2 Colisão e oclusão | **Suportado** nos modos Zoom e Invisicam; **parcial** em Scriptable | Teste overlap, streaming e pose final |
| 5.2 FOV e enquadramento | **Suportado** para FOV; **parcial** para dead zone, look-ahead e grupo | Compositor próprio |
| 5.2 Lock-on e câmera cinematográfica | **Parcial** | Seleção, skip, streaming, conforto e retorno próprios |
| 5.2 Extensão estável de CameraModule | **Parcial** | Offset, fork ou Scriptable; API pública de extensão não encontrada |
| 5.2 Conforto em VR | **Suportado** na câmera padrão; **parcial** na própria | Mantenha HeadLocked e as opções |
| 5.3 Mapeamento e layout físico do teclado | **Suportado** por IAS e KeyCode | O remapping do jogador exige UI e persistência próprias |
| 5.3 Deadzone do IAS | **Parcial** | Está no DUMP; forma e fórmula ausentes da doc |
| 5.3 Deadzone do UIS | **Não confirmado** | Meça o valor bruto; filtro próprio se necessário |
| 5.3 Curva, sensibilidade e mouse | **Parcial** | Curva do IAS para sticks 2D; unidade e escala por entrada |
| 5.3 Gamepad e troca de dispositivo | **Suportado** | Use PreferredInput nos prompts e aceite outras entradas |
| 5.3 Gyro no celular | **Parcial** | UIS e mapeamento próprio |
| 5.3 Gyro no gamepad | **Não confirmado** | Mantenha outra forma de mirar |
| 5.3 Toque, gestos e safe areas | **Suportado** | Limiares não encontrados; posse e layout próprios |
| 5.3 DPI ou tamanho físico público | **Não suportado** nas APIs encontradas | Escala ajustável e teste real |
| 5.3 Latência botão → tela | **Não confirmado** como métrica da API | Filme botão e tela |
| 5.4 Coyote e buffering | **Parcial** | Script próprio; CCL2 ainda em beta |
| 5.4 Borda, canto, mantle e magnetismo | **Parcial** | Sweep, overlap, autoridade e limite por ação |
| 5.4 Aim assist e lock-on competitivo | **Parcial** | Nenhum pronto encontrado; regra própria e validação |
| 5.5 Hit stop | **Parcial** | Apresentação local ou regra prevista por todos |
| 5.5 Shake e flashes | **Parcial** | Compositor, opção e análise do vídeo final |
| 5.5 Partículas | **Suportado** | Limite por aparelho; `Emit` em baixa qualidade não confirmado |
| 5.5 Squash | **Parcial** | Objeto visual separado ou pose de bones; escala de rig exige visual próprio |
| 5.5 Som | **Suportado** por Sound ou pelo grafo novo | Latência total não confirmada |
| 5.5 Háptica | **Parcial** | Aparelhos compatíveis; detecção de saída não encontrada |
| Predição e rollback | **Suportado, opt-in** por SA | NGR em beta; rewind pronto **não confirmado** |
| Reduced Motion | **Suportado** | Ligue a preferência em **cada** efeito |
| Regra Roblox específica para flashes | **Não confirmado** | Isso não libera o efeito; analise o vídeo e as políticas |
| Aparelho fraco e rede | **Suportado** por perfis e simuladores | CPU, GPU, calor e lotação exigem teste real |

## As fontes discordam em pontos que mudam decisões

Nenhuma linha abaixo tem um vencedor geral. Quando as fontes diferem em unidade, versão ou método, **guarde os dois valores e explique a diferença**; uma média inventada não representa nenhum jogo [I].

| Tema | Posição A | Posição B | Leitura prática |
|---|---|---|---|
| Ar em SMB1 | Swink: resposta aérea bem menor ([Swink, Principles of Virtual Sensation, O](https://www.gamedeveloper.com/design/principles-of-virtual-sensation)) | DiGRA: mesmas acelerações no chão e no ar ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)) | Meça estado e método; não resolvido |
| Coyote em Celeste | Código: 0,1 s ([Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) | Wiki não aberta: 5 frames ([Wiki de Celeste, NA](https://celestegame.fandom.com/wiki/File:Wave_hyper.gif)) | Arredondamento de borda muda o resultado; build final não medida |
| Super wall jump em Celeste | Thorson lembra cerca de 5 px ([Thorson, Celeste and Forgiveness, P](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html)) | Código usa uma sonda de 3 px ([Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) | Versão ou memória; não resolvido |
| Duração do pulo | 0,70–0,80 s, cronometragem manual ([Daniels, Game Feel Part 2, O](https://derek-daniels.squarespace.com/blog/2013/2/23/game-feel-part-2)) | Máximos de 0,85–1,05 s em três jogos ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)) | Métodos diferentes; nenhum ideal |
| Gravidade de queda | Gravidade maior por fase em Psychonauts 2 ([Double Fine, Designing Raz's Jump, P](https://www.doublefine.com/news/devin-article-raz-jump)) | Mesma gravidade base, com hang, em Celeste ([Celeste, Player.cs, P](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs)) | As duas soluções foram lançadas |
| Gravidade de SMB | O survey repete 91,28 m/s² ([Pichlmair e Johansen, survey 2020, E](https://arxiv.org/pdf/2011.09201)) | DiGRA mede 75 u/s² ([Fasterholdt, Pichlmair e Holmgård, DiGRA 2016, M](https://dl.digra.org/index.php/dl/article/download/771/771)) | Unidades e métodos diferentes; não converta sem a altura de referência |
| Cancels | God of War II: muitos cancels, buffer substituível ([Williams, Combat Canceled, O de dev](https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design)) | Ninja Gaiden, na leitura do mesmo autor: compromisso antes do hit ([Williams, Combat Canceled, O de dev](https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design)) | Escolha de design |
| Buffer | O primeiro pedido costuma vencer em Brawl ([SmashWiki, Buffer, S](https://www.ssbwiki.com/Buffer)) | Novo comando substitui o guardado ([Williams, Combat Canceled, O de dev](https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design); [Margaris, demo de Lies of P, O](https://jmargaris.substack.com/p/dodging-in-the-lies-of-p-demo-kinda)) | Defina por ação e teste intenção errada |
| Horror | Dead Space afrouxou a restrição após testes ([Bagwell sobre Dead Space 2, P](https://www.gamedeveloper.com/design/-i-dead-space-2-i-s-bagwell-on-disempowerment-engineering-fear)) | Silent Hill 4: o combate desajeitado ajudaria ([Artigo sobre Silent Hill 4, O](https://www.gamedeveloper.com/design/the-scary-secrets-of-horror-design-from-silent-hill-4-the-room)) | Vulnerabilidade sem input ruim continua testável |
| FOV e enjoo | GAG: ~60° na TV e ~90° no monitor, eixo não informado ([GAG, FOV padrão, D](https://gameaccessibilityguidelines.com/if-the-game-uses-field-of-view-3d-engine-only-set-an-appropriate-default-for-the-expected-viewing-environment/)); XAG cita FOV menor ([XAG 117, D](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117)) | Nesky alerta contra FOV pequeno ([Nesky, GDC 2014, parte 2 (tradução), S](https://habr.com/en/articles/272825/)); VIMS 2007 contrariou a hipótese ([de Vries et al., VIMS 2007, E](https://www.ieda.ust.hk/dfaculty/so/pdf/Pages89-95-VIMS2007.pdf)) | Ofereça ajuste e informe o eixo |
| Câmera e cabeça | Separar da cabeça animada ([Haigh-Hutchinson, GDC 2005, P](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)) | Osso da cabeça dá realismo ([Martel, Game AI Pro, cap. 47, P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)) | Depende do bob tolerado |
| Colisão da câmera | Volume do near plane ([Haigh-Hutchinson, navegação e oclusão, P](https://www.gamedeveloper.com/design/real-time-cameras---navigation-and-occlusion)) | Near clip maior seria mais simples ([Martel, Game AI Pro, cap. 47, P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)) | Teste recorte de mãos e objetos |
| Oclusão causada pelo jogador | Permitir ([Martel, Game AI Pro, cap. 47, P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)) | Evitar ([Haigh-Hutchinson, GDC 2005, P](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)) | Depende da leitura exigida |
| Oclusão | Aproximar a câmera ([Nesky, GDC 2014, parte 1 (tradução), S](https://habr.com/en/articles/272401/)) | Distância fixa com contorno ou fade ([The Curse of the Camera, O de dev](https://gamedeveloper.com/design/the-curse-of-the-camera); [Vice, com Nesky e Kaerlev, S](https://www.vice.com/en/article/lights-camera-distraction-the-problem-with-virtual-camera-systems)) | Nenhum teste controlado |
| Shake em 3D | Só rotação ([Eiserloh, Juicing Your Cameras, GDC 2016, P/O](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Eiserloh_Squirrel_JuicingYourCameras.pdf)) | Translação pequena em câmera distante ou veículo [I] | Prefira a mira estável |
| Autocâmera em combate | Uncharted 3 não gira ([Gregory e McIntosh, câmeras de Uncharted 3, P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf)) | Resumo automático de God of War 2018 relata assistência ([Resumo automático da palestra de Sheth, 2019, S](https://videohighlight.com/v/hE5tWF-Ou2k)) | Depende da tarefa |
| Corte entre câmeras | Cortar acima de 90° ([Martel, Game AI Pro, cap. 47, P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)) | Evitar cortes menores que 30° ([Nesky, GDC 2014, parte 1 (tradução), S](https://habr.com/en/articles/272401/); [Nesky, GDC 2014, parte 2 (tradução), S](https://habr.com/en/articles/272825/)) | São problemas diferentes |
| Bordas no composer | A doc de Cinemachine usa duas escalas (±0,5 e ±1) ([Cinemachine 3.1, Rotation Composer, P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineRotationComposer.html); [Cinemachine 3.1, Position Composer, P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachinePositionComposer.html)) | — | Confirme a convenção da versão |
| Refresh e latência | Isolada a latência, refresh teve pouco efeito ([Spjut et al. 2019, E-resumo de fabricante](https://research.nvidia.com/labs/amri/publication/spjut2019latency)) | Piloto: 60 FPS melhor que 30 ([Janzen e Teather, piloto, E](https://www.csit.carleton.ca/~rteather/pdfs/Frame_Rate_Latency.pdf)) | Separe as variáveis |
| Latência local e de rede | CS:GO: a local pesou mais ([Liu et al. 2021, CS:GO, E](https://web.cs.wpi.edu/~claypool/papers/csgo-net-local-21/paper.pdf)) | Navegação: diferença não significativa ([Liu e Claypool 2022, navegação, E](https://web.cs.wpi.edu/~claypool/papers/nav-chi-22/paper.pdf)) | Depende da compensação e da tarefa |
| Atraso constante | Platformer tolerou até 300 ms, segundo um abstract ([Normoyle et al. 2014, E-resumo](https://repository.upenn.edu/handle/20.500.14332/36410)) | Piora quase linear em FPS desde 25 ms ([Liu e Claypool 2023, seleção, E](https://web.cs.wpi.edu/~claypool/papers/3d-selection-23/paper.pdf); [Liu e Claypool 2022, navegação, E](https://web.cs.wpi.edu/~claypool/papers/nav-chi-22/paper.pdf)) | Medida e tarefa diferem |
| Jitter | ±50 ms sem efeito principal em FPS ([Schmid et al. 2023, E](https://epub.uni-regensburg.de/55003/1/schmid_halbhuber_latency_variation_2023.pdf)) | Trocar o nível prejudicou flow e precisão ([Halbhuber et al. 2022, E](https://epub.uni-regensburg.de/53769/1/3549492.pdf)) | Média, amplitude e frequência importam |
| Ng 2012 (toque direto) | Jota cita cerca de 2,38 ms ([Jota et al. 2013, E](https://www.tactuallabs.com/papers/howFastIsFastEnoughCHI13.pdf)) | Deber cita 6,04 ms ([Deber et al. 2015, E](https://www.tactuallabs.com/papers/howMuchFasterIsFastEnoughCHI15.pdf)) | Podem ser medidas diferentes; original não aberto |
| Controles no Windows | Documento antigo recomenda XInput ([Microsoft, mouse de alta definição, D](https://learn.microsoft.com/en-us/windows/win32/dxtecharts/taking-advantage-of-high-dpi-mouse-movement)) | Doc atual recomenda GameInput ([Microsoft, GameInput, visão geral, D](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/input/overviews/input-overview)) | Use a atual em projeto novo |
| Kao | 2020: níveis intermediários melhores ([Kao 2020, E-resumo](https://doi.org/10.1016/j.entcom.2020.100359)) | 2024: amplificação uniforme piora ([Kao et al. 2024, E](https://publikationen.bibliothek.kit.edu/1000171104/152952099)) | Operacionalizações diferentes; 2024 tem provável erro de redação |
| Volume e peso | Takashima: volume sem efeito ([Takashima 2018, E-resumo](https://doi.org/10.1177/0301006618808937)) | Revisão da ICAD parece incluir volume (trecho de busca) | Não resolvido |
| Tempo de atuadores | TI 2012: LRA 40–60 ms ([TI 2012, D de fabricante](https://www.ti.com/lit/pdf/slyt483)) | TI 2016: LRA cerca de 10 ms ([TI 2016, D de fabricante](https://ti.com/lit/pdf/ssztap9)) | Meça o aparelho |
| Área de flash do W3C | G176: 21.824 px² ([WCAG, técnica G176, D](https://www.w3.org/WAI/WCAG22/Techniques/general/G176)) | Understanding: 87.296 px² ([WCAG 2.3.1, Understanding, D](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html)) | Use a menor naquela geometria |
| Flashes | WCAG: 3/s **ou** área ([WCAG 2.2, definição de limites, D](https://www.w3.org/TR/WCAG22/#dfn-general-flash-and-red-flash-thresholds)) | XAG: cerca de 3/s e 20% da tela ([XAG 118, D](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118)) | Não misture os limites |
| Roblox: pulo | Default de classe `CharacterUseJumpPower=true` ([StarterPlayer, DOC](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer); [Full API Dump 0.748.0.7481526, DUMP](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json)) | Tutorial liga a opção ([Tutorial do botão de upgrade, DOC](https://create.roblox.com/docs/tutorials/curriculums/core/scripting/script-an-upgrade-button)) | Registre o personagem real |
| Roblox: física | Enum: default = Adaptive ([Enum PhysicsSteppingMethod, DOC](https://create.roblox.com/docs/reference/engine/enums/PhysicsSteppingMethod)) | Guia: 240 Hz ([Adaptive timestepping, DOC](https://create.roblox.com/docs/physics/adaptive-timestepping)) | Defina explicitamente |
| Roblox: MouseDelta | Enum, anúncio e espelho: px/s ([Enum KeyCode, DOC](https://create.roblox.com/docs/reference/engine/enums/KeyCode); [IAS, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416); [CameraInput.lua no espelho, ESPELHO](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/CameraInput.lua)) | Guia: pixels ([Input Action System, DOC](https://create.roblox.com/docs/input/input-action-system)) | Use px/s e `dt` uma vez |
| Roblox: Tools no SA | Anúncio: suporte completo ([Server Authority, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993)) | Doc posterior: incompleto ([Server Authority, DOC](https://create.roblox.com/docs/projects/server-authority)) | Prefira a doc mais recente |
| Roblox: API da CCL2 | Changelog de 05/11 ([CCL, Studio Beta de abilities, ANÚNCIO](https://devforum.roblox.com/t/studio-beta-expanding-the-character-controller-library-new-default-abilities-custom-abilities-api/4863739)) | Doc de 25/11 ([CCL, custom abilities, DOC](https://create.roblox.com/docs/characters/character-controller-library/custom-abilities)) | Confirme o pacote instalado |
| Roblox: propriedade de morte | Anúncio: `BreakJointsOnDeath` ([CCL, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267)) | DUMP: `CharacterBreakJointsOnDeath` ([Full API Dump 0.748.0.7481526, DUMP](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json)) | Use o nome do DUMP e teste |
| Roblox: plataforma móvel na CCL | Anúncio diz que trata ([CCL, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267)) | Relato antigo diz que ControllerManager não tratava | Teste cada tipo |
| Roblox: estado de ferramentas | Input Action Manager released ([Input Action Manager, full release, ANÚNCIO](https://devforum.roblox.com/t/full-release-input-action-manager/4965021)); Device Simulator fora do beta ([Device e Network Simulator, ANÚNCIO](https://devforum.roblox.com/t/full-release-new-device-simulator-toolbar-and-network-simulator/4861695)) | Doc ainda fala em beta ([Input Action System, DOC](https://create.roblox.com/docs/input/input-action-system); [Network Simulator, DOC](https://create.roblox.com/docs/studio/network-simulator)) | Confirme no Studio |
| Roblox: escala | 1 stud = 28 cm ([Unidades, DOC](https://create.roblox.com/docs/physics/units)) | VR usa 0,3 m / HeadScale ([Camera, DOC](https://create.roblox.com/docs/reference/engine/classes/Camera)) | Escalas diferentes |

## Os limites desta síntese continuam relevantes

**A evidência favorece platformers 2D** com código ou textos públicos. Não foram encontrados valores universais para snappy, heavy, coyote time, buffer, correção, hit stop, shake, FOV, deadzone, latência ou densidade de efeitos. A falta de dados públicos em ação, shooter e corrida não significa ausência dessas técnicas. Muitas palestras não foram abertas, e vários estudos foram lidos só pelo resumo, como marcado no texto. **Esta pesquisa não fez playtests, medições físicas nem execuções em Roblox Studio.** Também não havia ferramentas Luau instaladas (`luau`, `luau-analyze`, `lune`, `selene` ou `stylua`), e instalá-las estava fora do escopo; nenhum trecho passou por análise de sintaxe ou tipos.

Faltam evidências fortes para: alcance de dois polegares em landscape; stick fixo contra floating e dynamic; latência atual de ponta a ponta em controles e celulares; fadiga de juice em semanas; parâmetros públicos do DualSense; regra atual da Capcom para SOCD; e rollover ou ghosting de teclados, que não foram pesquisados. Faltam também curvas completas de giro em jogos 3D, valores modernos de degraus, magnetismo primário em melee, questionários validados de movimento e estudos que isolem shake, partículas, transient sonoro, ducking ou pitch.

**Na Roblox, confira antes de lançar:** fase 3 do AJU, correção de wedges, Improved Physics Replication, NGR, CCL2, câmera ortográfica, documentação de `InputBinding.Deadzone`, PlayerScripts sobre IAS, status do Network Simulator e o relato de atraso do SA com muitos jogadores. Não foram confirmados: velocidade vertical após `ChangeState(Jumping)`, replicação de `AdjustSpeed`, detecção de `HapticEffect`, regra Roblox de flashes, giroscópio de gamepad, limiares de gesto, `Emit` em qualidade baixa e o algoritmo completo do Popper. As Community Standards completas não foram lidas. As patentes citadas não receberam análise jurídica.

## Conclusão

O ganho mais confiável não vem de copiar números, mas de tornar visível a cadeia de cada ação. **Um rastro único por input, com pedido, direito, tick, dono do movimento, pose da câmera e canais de feedback, permite separar um defeito de engine de uma escolha de design.** Sem ele, a equipe tende a compensar latência com gravidade, bugs de contato com coyote time e hits ambíguos com mais partículas, e cada camada esconde a anterior. A ordem evento → latência → envelope → câmera → assistência → juice é, portanto, uma regra de diagnóstico, não de estética.

Para um skill que oriente projetos, os números deste relatório devem entrar como **exemplos com contexto e como casos de teste**, nunca como defaults. O que vale codificar são as invariantes: uma ação por ID; `dt` aplicado uma vez e na unidade certa; segurança da câmera imediata e retorno lento; efeitos fora do estado autoritativo; zero que realmente desliga; e dois canais para o que é essencial. Na Roblox, essas mesmas invariantes esbarram em quatro fronteiras: dono da física, modo de autoridade, APIs em beta e ausência de métricas de hardware. Um projeto que registra essas quatro escolhas desde o primeiro protótipo pode adotar SA, CCL ou novos PlayerScripts depois sem reescrever o game feel do zero.

## Fontes citadas

As tabelas listam, na ordem da primeira citação, as 210 fontes do núcleo e as 90 da camada Roblox. A coluna de evidência repete o rótulo usado no texto. Fontes vistas nas notas, mas não citadas neste relatório, ficaram de fora.

### Núcleo

| Fonte | Evidência |
|---|---|
| [Fasterholdt, Pichlmair e Holmgård, DiGRA 2016](https://dl.digra.org/index.php/dl/article/download/771/771) | M |
| [Liu e Claypool 2023, seleção](https://web.cs.wpi.edu/~claypool/papers/3d-selection-23/paper.pdf) | E |
| [Liu e Claypool 2022, navegação](https://web.cs.wpi.edu/~claypool/papers/nav-chi-22/paper.pdf) | E |
| [Kao et al. 2024](https://publikationen.bibliothek.kit.edu/1000171104/152952099) | E |
| [Celeste, Player.cs](https://raw.githubusercontent.com/NoelFB/Celeste/master/Source/Player/Player.cs) | P |
| [Thorson, Celeste and Forgiveness](https://maddymakesgames.com/articles/celeste_and_forgiveness/index.html) | P |
| [Quake III, bg_pmove.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_pmove.c) | P |
| [Swink, Principles of Virtual Sensation](https://www.gamedeveloper.com/design/principles-of-virtual-sensation) | O |
| [Saltsman, Tuning Canabalt](https://www.gamedeveloper.com/design/tuning-canabalt) | P |
| [Swink, The Secret Ingredient](https://www.gamedeveloper.com/design/game-feel-the-secret-ingredient) | O |
| [Holden, Code vs Data Driven Displacement](https://theorangeduck.com/page/code-vs-data-driven-displacement) | O técnica |
| [Pittman, Building a Better Jump, GDC 2016](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Pittman_Kyle_BuildingABetterJump.pdf) | P |
| [Double Fine, Designing Raz's Jump](https://www.doublefine.com/news/devin-article-raz-jump) | P |
| [Daniels, Game Feel Part 2](https://derek-daniels.squarespace.com/blog/2013/2/23/game-feel-part-2) | O |
| [RageSquid, pulo de Action Henk](https://www.gamedeveloper.com/design/game-design-deep-dive-i-action-henk-s-i-jump-physics) | P |
| [Yacht Club Games, mobilidade de Plague of Shadows](https://www.gamedeveloper.com/design/shovel-knight-plague-of-shadows-mobility-design) | P |
| [Respawn sobre os controles de Titanfall](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right) | P |
| [Quake III, bg_local.h](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_local.h) | P |
| [Monteiro, guia de platformers 2D](http://higherorderfun.com/blog/2012/05/20/the-guide-to-implementing-2d-platformers/) | O técnica |
| [Quake III, bg_slidemove.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/bg_slidemove.c) | P |
| [Thorson, física de Celeste e TowerFall](https://maddymakesgames.com/articles/celeste_and_towerfall_physics/index.html) | P |
| [Cooper, 12 princípios de animação em jogos](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games) | O |
| [West, Programming Responsiveness](https://www.gamedeveloper.com/programming/programming-responsiveness) | P |
| [West, Measuring Responsiveness, 2008](https://www.gamedeveloper.com/design/measuring-responsiveness-in-video-games) | M |
| [Williams, Combat Canceled](https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design) | O de dev |
| [Signals and Light, motion warping](https://signalsandlight.substack.com/p/how-does-enemy-ranged-and-melee-combat) | O técnica |
| [Cobertura da palestra de TLOU2, GDC 2021](https://www.gamedeveloper.com/design/how-naughty-dog-defined-melee-attacks-and-behaviors-in-i-the-last-of-us-part-ii-i-) | S |
| [Normoyle e Jörg, registro](https://zendy.io/title/10.1002/cav.1731) | E-resumo |
| [Bagwell sobre Dead Space 2](https://www.gamedeveloper.com/design/-i-dead-space-2-i-s-bagwell-on-disempowerment-engineering-fear) | P |
| [Artigo sobre Silent Hill 4](https://www.gamedeveloper.com/design/the-scary-secrets-of-horror-design-from-silent-hill-4-the-room) | O |
| [Guia de jogos de corrida](https://www.gamedeveloper.com/design/implementing-racing-games-an-intro-to-different-approaches-and-their-game-design-trade-offs) | O técnica |
| [Criterion, Vehicle Feel Masterclass](https://gdcvault.com/play/1025383/Vehicle-Feel-Masterclass-Balancing-Arcade) | P, só resumo |
| [PlayStation Blog, Super Meat Boy 3D](https://blog.playstation.com/?p=417022) | P |
| [Haigh-Hutchinson, GDC 2005](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929) | P |
| [Nesky, GDC 2014, parte 1 (tradução)](https://habr.com/en/articles/272401/) | S |
| [The Curse of the Camera](https://gamedeveloper.com/design/the-curse-of-the-camera) | O de dev |
| [Denisova e Cairns, CHI 2015](https://www-users.york.ac.uk/~pc530/pubs/Denisova_CHI2015.pdf) | E |
| [GamesRadar, portas grandes](https://www.gamesradar.com/why-are-the-doors-so-big-in-video-games-some-developers-explain) | S |
| [80 Level, Hazelight](https://80.lv/articles/the-making-of-split-fiction-behind-the-scenes-of-character-design-animation) | P |
| [GAG, FOV padrão](https://gameaccessibilityguidelines.com/if-the-game-uses-field-of-view-3d-engine-only-set-an-appropriate-default-for-the-expected-viewing-environment/) | D |
| [GAG, FOV ajustável](https://gameaccessibilityguidelines.com/if-the-game-uses-field-of-view-3d-engine-only-allow-a-means-for-it-to-be-adjusted/) | D |
| [XAG 117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) | D |
| [Nesky, GDC 2014, parte 2 (tradução)](https://habr.com/en/articles/272825/) | S |
| [de Vries et al., VIMS 2007](https://www.ieda.ust.hk/dfaculty/so/pdf/Pages89-95-VIMS2007.pdf) | E |
| [Martel, Game AI Pro, cap. 47](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf) | P |
| [Epic, First Person Rendering](https://dev.epicgames.com/documentation/en-us/unreal-engine/first-person-rendering) | P |
| [GAG, comando e câmera](https://gameaccessibilityguidelines.com/avoid-or-provide-option-to-disable-any-difference-between-controller-movement-and-camera-movement/) | D |
| [Cinemachine 3.1, Third Person Follow](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineThirdPersonFollow.html) | P |
| [Cinemachine 3.1, Orbital Follow](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineOrbitalFollow.html) | P |
| [Gregory e McIntosh, câmeras de Uncharted 3](https://www.gameenginebook.com/resources/gameconn2011-final.pdf) | P |
| [Resumo automático da palestra de Sheth, 2019](https://videohighlight.com/v/hE5tWF-Ou2k) | S |
| [Cinemachine 3.1, Third Person Aim](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineThirdPersonAim.html) | P |
| [Forrest Smith, Monday Night Combat](https://www.forrestthewoods.com/blog/adventures_with_guns_in_a_third_person_shooter/) | P |
| [Keren, Scroll Back](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers) | P/S |
| [Cinemachine 3.1, Position Composer](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachinePositionComposer.html) | P |
| [Dragonloft, oclusão em Hellenica](https://thedragonloft.blogspot.com/2014/04/an-experiment-in-dealing-with-occlusion.html) | P |
| [Devlog Slippery time evades me](https://gamedeveloper.com/design/slippery-time-evades-me) | P |
| [Haigh-Hutchinson, navegação e oclusão](https://www.gamedeveloper.com/design/real-time-cameras---navigation-and-occlusion) | P |
| [Eiserloh, Juicing Your Cameras, GDC 2016](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Eiserloh_Squirrel_JuicingYourCameras.pdf) | P/O |
| [Daedalic, Six Ingredients](https://www.unrealengine.com/tech-blog/six-ingredients-for-a-dynamic-third-person-camera) | P |
| [Wilkins, câmera dinâmica de God of War](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970) | P |
| [Vice, com Nesky e Kaerlev](https://www.vice.com/en/article/lights-camera-distraction-the-problem-with-virtual-camera-systems) | S |
| [Cinemachine 3.1, Rotation Composer](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineRotationComposer.html) | P |
| [Lino, Toric Space](https://sites.google.com/site/christophelino/research/toric-space) | P, página do autor |
| [Entrevista sobre Armored Core VI](https://onemoregame.ph/armored-core-vi-interview-fromsoftware/) | P |
| [Double Fine, target search de Psychonauts 2](https://www.doublefine.com/news/devin-target-search) | P |
| [Ravenwhisp, seleção direcional](https://ravenwhisp.github.io/Ravenwhisp/blog/implementing-directional-target-selection-for-player-combat) | P |
| [Iwata Asks, Skyward Sword](https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-The-Legend-of-Zelda-Skyward-Sword/Vol-2-The-Dense-Forest/3-Making-Huge-Bosses-and-Stages/3-Making-Huge-Bosses-and-Stages-216733.html) | P |
| [Iwata Asks, Ocarina of Time 3D](https://www.nintendo.co.uk/Iwata-Asks/Iwata-Asks-The-Legend-of-Zelda-Ocarina-of-Time-3D/Vol-2-Original-Development-Staff-Part-1/3-Let-s-Go-to-Toei-Kyoto-Studio-Park-/3-Let-s-Go-to-Toei-Kyoto-Studio-Park--231680.html) | P |
| [US 8.834.245, Google Patents](https://patents.google.com/patent/US8834245B2/en) | P |
| [US 9.327.191, Google Patents](https://patents.google.com/patent/US9327191B2/en) | P |
| [Holden, Spring Roll Call](https://theorangeduck.com/page/spring-roll-call) | O técnica |
| [Driscoll, damping com lerp](https://www.rorydriscoll.com/2016/03/07/frame-rate-independent-damping-using-lerp/) | O técnica |
| [Jitternator](https://github.com/huwb/jitternator) | O técnica |
| [Cinemachine 3.1, Brain](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineBrain.html) | P |
| [Bos et al. 2010](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1016/j.apergo.2009.11.007&resultType=core&format=json) | E-resumo |
| [Diels e Howarth 2013](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1177/0018720812469046&resultType=core&format=json) | E-resumo |
| [Guo et al. 2013](https://www.ieda.ust.hk/dfaculty/so/pdf/Guo-et-al-2013-EHF2013.pdf) | E |
| [Sharan et al., MIG 2013](https://people.csail.mit.edu/lavanya/PDF/sharanetal13_MIG.pdf) | E |
| [Revisão de oscilações em VR, 2024](https://doi.org/10.1109/tvcg.2024.3436858) | S, só resumo |
| [Farmani e Teather 2018](https://www.csit.carleton.ca/~rteather/pdfs/GI_2018_viewpoint_snapping.pdf) | E |
| [Teather, Roth e MacKenzie 2017](https://www.csit.carleton.ca/~rteather/pdfs/ec2017.pdf) | E |
| [Venturelli, controles dual-stick](https://www.gamedeveloper.com/design/everything-i-learned-about-dual-stick-shooter-controls) | O |
| [Jibb Smart, 7 building blocks](https://www.gamedeveloper.com/game-platforms/7-building-blocks-for-better-controls) | O |
| [Apple HIG, Game Controls](https://developer.apple.com/design/human-interface-guidelines/game-controls) | D |
| [Meta, mapeamento no Quest](https://developers.meta.com/horizon/blog/button-action-mapping-user-inputs-controller-meta-quest-horizon-developers-vr-mr/) | S |
| [Bycer, comandos contextuais](https://gamedeveloper.com/design/implementing-context-sensitive-commands-in-ui-design) | O |
| [Android, práticas para controles](https://developer.android.com/games/sdk/game-controller/recommended-practices) | D |
| [Chrome, fim do atraso de 300 ms](https://developer.chrome.com/blog/300ms-tap-delay-gone-away) | NA para os números |
| [ZMK, hold-tap](https://zmk.dev/docs/keymaps/behaviors/hold-tap) | P de firmware |
| [XAG 107](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107) | D |
| [NVIDIA, Reflex, 2020](https://www.nvidia.com/en-gb/geforce/news/reflex-low-latency-platform) | P de fabricante |
| [Wimmer et al. 2019](https://epub.uni-regensburg.de/40182/1/On_the_Latency_of_USB-Connected_Input_Devices_author_version.pdf) | M |
| [Halbhuber et al. 2022](https://epub.uni-regensburg.de/53769/1/3549492.pdf) | E |
| [Ivkovic 2017](https://harvest.usask.ca/bitstream/10388/7707/1/IVKOVIC-THESIS-2017.pdf) | E |
| [Tom's Hardware, DLSS 4.5](https://www.tomshardware.com/pc-components/gpus/we-go-hands-on-with-nvidias-dlss-4-5-dynamic-multi-frame-generation-and-its-5x-and-6x-multipliers-more-generated-frames-now-tailor-made-for-your-monitors-refresh-rate) | M |
| [Deber et al. 2015](https://www.tactuallabs.com/papers/howMuchFasterIsFastEnoughCHI15.pdf) | E |
| [Jota et al. 2013](https://www.tactuallabs.com/papers/howFastIsFastEnoughCHI13.pdf) | E |
| [Raaen, Eg e Griwodz](https://web-backend.simula.no/sites/default/files/publications/files/paper_5.pdf) | E |
| [Liu et al. 2021, CS:GO](https://web.cs.wpi.edu/~claypool/papers/csgo-net-local-21/paper.pdf) | E |
| [Long e Gutwin 2019](https://doi.org/10.1145/3290605.3300438) | E-resumo |
| [Spjut et al. 2021](https://arxiv.org/pdf/2105.10498) | E de fabricante |
| [Normoyle et al. 2014](https://repository.upenn.edu/handle/20.500.14332/36410) | E-resumo |
| [Schmid et al. 2023](https://epub.uni-regensburg.de/55003/1/schmid_halbhuber_latency_variation_2023.pdf) | E |
| [Schmid et al. 2026](https://epub.uni-regensburg.de/78952/1/varying-latency-chi26.pdf) | E |
| [Eg, Raaen e Claypool 2018](https://www.uni-marburg.de/en/irtg1901/study-program/seminars/eg-et-al-2018-2.pdf) | E-resumo |
| [Spjut et al. 2019](https://research.nvidia.com/labs/amri/publication/spjut2019latency) | E-resumo de fabricante |
| [Janzen e Teather, piloto](https://www.csit.carleton.ca/~rteather/pdfs/Frame_Rate_Latency.pdf) | E |
| [Long, tese](https://harvest.usask.ca/handle/10388/12131) | E, trechos |
| [Sabet et al. 2020](https://arxiv.org/pdf/2004.05609) | E |
| [Kaaresoja 2016, tese](https://theses.gla.ac.uk/7075) | E-resumo |
| [Rhythm Quest, devlog 10](https://ddrkirby.com/rhythm-quest/devlog/10.html) | P |
| [Schmid e Wimmer, YALMD](https://epub.uni-regensburg.de/45570/1/yet-another-latency-measuring-device.pdf) | M |
| [NVIDIA Research, late warp 2020](https://research.nvidia.com/publication/2020-07_post-render-warp-late-input-sampling-improves-aiming-under-high-latency) | E de fabricante |
| [Microsoft, XInput](https://learn.microsoft.com/en-us/windows/win32/xinput/getting-started-with-xinput) | D |
| [Microsoft, GameInput, visão geral](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/input/overviews/input-overview) | D |
| [Microsoft, GameInput, leituras](https://learn.microsoft.com/en-us/gaming/gdk/docs/features/common/input/overviews/input-readings) | D |
| [Android, MotionEvent](https://developer.android.com/reference/android/view/MotionEvent) | D |
| [Evo, regras](https://evo.gg/rules) | D |
| [Valve, anúncio de CS2, 2024](https://steamstore-a.akamaihd.net/news/externalpost/steam_community_announcements/6909171012611544764) | P |
| [SDL, perda de foco](https://discourse.libsdl.org/t/sdl-events-raise-keyboard-keys-before-sending-the-focus-lost-message/65671) | P |
| [Android, multitouch](https://developer.android.com/develop/ui/views/touch-and-input/gestures/multi) | D |
| [Apple, touchesCancelled](https://developer.apple.com/documentation/uikit/uiresponder/touchescancelled%28_:with:%29) | D |
| [Steam Input para desenvolvedores](https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_devs) | D |
| [Recomendações para Steam Deck](https://partner.steamgames.com/doc/steamdeck/recommendations) | D |
| [Sutphin, dead zones](https://www.gamedeveloper.com/disciplines/doing-thumbstick-dead-zones-right) | O técnica |
| [Juckett, sticks em Inversus](https://gamedeveloper.com/design/interpreting-analog-sticks-in-inversus) | P |
| [Android, erros comuns com controles](https://developer.android.com/games/sdk/game-controller/common-pitfalls) | D |
| [Insomniac, mira de Resistance 3](https://gamedeveloper.com/design/gdc-2012-nailing-the-core-aiming-controls-of-i-resistance-3-i-) | S/P |
| [Steam Input, Source Modes](https://partner.steamgames.com/doc/features/steam_controller/input_source_modes) | D |
| [iFixit, joysticks Hall](https://ts.ifixit.com/Wiki/Hall-Effect_Joysticks) | S |
| [Microsoft, mouse de alta definição](https://learn.microsoft.com/en-us/windows/win32/dxtecharts/taking-advantage-of-high-dpi-mouse-movement) | D |
| [Microsoft, RAWMOUSE](https://learn.microsoft.com/en-us/windows/win32/api/winuser/ns-winuser-rawmouse) | D |
| [Boudaoud, Spjut e Kim 2022](https://arxiv.org/pdf/2203.12050) | E de fabricante |
| [Ubisoft, Rainbow Six Siege, 2019](https://www.ubisoft.com/en-us/game/rainbow-six/siege/news-updates/6kY6b5JByBY3P6vQWWinla) | P |
| [GyroWiki, parte 1](http://gyrowiki.jibbsmart.com/blog:good-gyro-controls-part-1:the-gyro-is-a-mouse) | O de especialista |
| [GyroWiki, Player Space](http://gyrowiki.jibbsmart.com/blog:player-space-gyro-and-alternatives-explained) | O de especialista |
| [GyroWiki, soft tiered smoothing](http://gyrowiki.jibbsmart.com/blog:tight-and-smooth:soft-tiered-smoothing) | O de especialista |
| [Jibb Smart, Absolute Basics](https://gamedeveloper.com/design/the-absolute-basics-of-good-gyro-controls) | O de especialista |
| [GyroWiki, parte 2 (flick stick)](http://gyrowiki.jibbsmart.com/blog:good-gyro-controls-part-2:the-flick-stick) | O de especialista |
| [Kang, Mikey Shorts](https://gamedeveloper.com/design/mikey-shorts-a-case-study-of-optimizing-controls-for-mobile-platformers) | P |
| [Google, acessibilidade Android](https://support.google.com/accessibility/android/answer/7101858?hl=en) | D |
| [Parhi et al. 2006](https://www.telerik.com/docs/default-source/blogs-docs/parhi-mobilehci06-pdf) | E |
| [Holz e Baudisch 2010](https://static.siplab.org/papers/chi2010-generalized_perceived_input_point_model.pdf) | E |
| [AOSP, ViewConfiguration](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/master/core/java/android/view/ViewConfiguration.java) | P (espelho) |
| [Zaman, Natapov e Teather 2010](https://www.csit.carleton.ca/~rteather/pdfs/fp2010.pdf) | E |
| [Baldauf et al. 2015](https://publications.ait.ac.at/en/publications/investigating-on-screen-gamepad-designs-for-smartphone-controlled/) | E |
| [HCII 2022](https://www.yorku.ca/mack/hcii2022a.pdf) | E |
| [Teather e MacKenzie 2014](https://www.csit.carleton.ca/~rteather/pdfs/IE2014.pdf) | E |
| [Estudo de EMG em celular](https://pmc.ncbi.nlm.nih.gov/articles/PMC7045664) | E |
| [80.lv sobre Dead Cells](https://80.lv/articles/dead-cells-hidden-tricks-that-make-the-game-feel-fair) | S |
| [Wiki de Celeste](https://celestegame.fandom.com/wiki/File:Wave_hyper.gif) | NA |
| [SmashWiki, Buffer](https://www.ssbwiki.com/Buffer) | S |
| [Margaris, demo de Lies of P](https://jmargaris.substack.com/p/dodging-in-the-lies-of-p-demo-kinda) | O |
| [Gilbert, Deconstructing Zelda](http://troygilbert.com/deconstructing-zelda/movement-mechanics/) | M/S |
| [Liu, Xu e Claypool, taxonomia de assistência](https://web.cs.wpi.edu/~claypool/papers/lag-taxonomy/ControlAssistance.html) | E |
| [Halopedia, aim assist](https://www.halopedia.org/Aim_assist) | S |
| [Estudo CHI 2014 sobre aim assist, registro](https://www.springermedizin.de/doi/10.1145/2556288.2557308) | NA |
| [Pichlmair e Johansen, survey 2020](https://arxiv.org/pdf/2011.09201) | E |
| [Dissertação de 2026, Staffordshire](https://gradex.staffs.ac.uk/wp-content/uploads/2026/04/5594_Assistance-in-Games-Emphasis-Games-Development-Project-Dissertation-Ryan-Lusty.pdf) | E fraco |
| [Meiners et al., FDG 2025](https://publikationen.bibliothek.kit.edu/1000180225/158028424) | E |
| [Kao 2020](https://doi.org/10.1016/j.entcom.2020.100359) | E-resumo |
| [Juul e Begy 2016](https://www.jesperjuul.net/text/juiciness.pdf) | E |
| [Hicks et al. 2019](https://doi.org/10.1145/3311350.3347171) | E-resumo |
| [Singhal e Schneider 2021](https://uwaterloo.ca/haptic-experience-lab/projects/juicy-haptic-design-vibrotactile-embellishments-can-improve) | E via resumo |
| [Lin et al. 2022](https://arxiv.org/pdf/2208.06155) | E observacional |
| [Hicks et al., DiGRA 2018](https://dl.digra.org/index.php/dl/article/view/936) | E |
| [Riot, Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) | P via resumo |
| [Housemarque sobre Returnal](https://blog.playstation.com/2021/05/13/how-housemarque-created-returnals-immersive-dualsense-controller-effects/) | P |
| [Android, princípios de háptica](https://developer.android.com/develop/ui/views/haptics/haptics-principles) | D |
| [PlayStation Blog, impacto em combate](https://blog.playstation.com/?p=370399) | P/O |
| [Song 2005](https://www.gamedeveloper.com/audio/improving-the-combat-impact-of-action-games) | P/O |
| [Entrevista com Andersen, Limbo](https://designingsound.org/2011/08/01/limbo-exclusive-interview-with-martin-stig-andersen/) | P via resumo |
| [Wong sobre Florence](https://www.milanote.com/the-work/lead-designer-of-monument-valley-deconstructs-his-latest-game-florence) | P via resumo |
| [Daniels 2007](http://lowfierce.blogspot.com/2007/03/why-some-games-feel-better-than-others.html) | O de dev |
| [Sakurai, coluna traduzida por fãs](https://sourcegaming.info/2015/11/11/thoughts-on-hitstop-sakurais-famitsu-column-vol-490-1/) | P traduzido, via resumo |
| [Infovore, entrevista com Nijman](https://infovore.org/tag/feel/) | P citado por S |
| [Sonic Hurricane](https://sonichurricane.com/?p=1043) | O/S via resumo |
| [SmashWiki, Hitlag](https://www.ssbwiki.com/Hitlag) | S via resumo |
| [Rivals of Aether, Workshop](https://rivalsofaether.com/hitbox-grid-indexes/) | D |
| [Tomizawa e Ishikawa, SCITEPRESS 2024](https://www.scitepress.org/publishedPapers/2024/124614/pdf/index.html) | E via resumo |
| [Edgegap sobre rollback da NetherRealm](https://edgegap.com/blog/game-backend-deep-dive-mortal-kombat-x-injustice-2-rollback) | S |
| [Lasseter, SIGGRAPH 1987](https://www.ics.uci.edu/~fowlkes/class/ics162/exercises/lasseter.pdf) | P |
| [Imagination, partículas em PowerVR](https://docs.imgtec.com/performance-guides/graphics-recommendations/html/topics/optimal-particle-rendering-on-powervr.html) | D via resumo |
| [Nystrom, Object Pool](https://gameprogrammingpatterns.com/object-pool.html) | O técnica |
| [Hicks, Rogers et al. 2024, Juicy Audio](https://eprints.staffs.ac.uk/8527/1/3677084.pdf) | E qualitativo |
| [Equipe de áudio de Peggle Blast](https://www.audiogang.org/realtime-synthesis-for-sound-creation-in-peggle-blast/) | P via resumo |
| [Belcher sobre Candy Crush](https://www.gamedeveloper.com/audio/why-candy-crush-saga-is-so-engaging---an-audio-breakdown) | O via resumo |
| [PC Gamer sobre o áudio de Overwatch](https://www.pcgamer.com/how-overwatch-uses-sound-to-pinpoint-threats-you-cant-see/) | P em matéria S |
| [Takashima 2018](https://doi.org/10.1177/0301006618808937) | E-resumo |
| [Liu et al. 2016](https://pmc.ncbi.nlm.nih.gov/articles/PMC5130246/) | E |
| [ITU-R BT.1359-1](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf) | D |
| [Love et al. 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3549984/) | E |
| [Kaaresoja et al. 2014](https://doi.org/10.1145/2611387) | E-resumo |
| [Microsoft, XINPUT_VIBRATION](https://learn.microsoft.com/en-us/gaming/gdk/docs/reference/input/xinputongameinput/structs/xinput_vibration) | D |
| [TI 2012](https://www.ti.com/lit/pdf/slyt483) | D de fabricante |
| [TI 2016](https://ti.com/lit/pdf/ssztap9) | D de fabricante |
| [Apple HIG, haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics) | D |
| [Apple, preparar Core Haptics](https://developer.apple.com/documentation/corehaptics/preparing-your-app-to-play-haptics) | D |
| [WCAG 2.2, definição de limites](https://www.w3.org/TR/WCAG22/#dfn-general-flash-and-red-flash-thresholds) | D |
| [WCAG 2.3.1, Understanding](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) | D |
| [WCAG 2.3.2](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes.html) | D |
| [WCAG, técnica G176](https://www.w3.org/WAI/WCAG22/Techniques/general/G176) | D |
| [XAG 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118) | D |
| [XAG 110](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/110) | D |
| [WCAG 2.3.3](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html) | D |
| [GAG, lista completa](https://gameaccessibilityguidelines.com/full-list/) | D |
| [Fiedler, Fix Your Timestep!](https://gafferongames.com/post/fix_your_timestep/) | O técnica |
| [Quake III, g_main.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/master/code/game/g_main.c) | P |
| [Tokey et al., FDG 2026](https://web.cs.wpi.edu/~claypool/papers/spikes-fdg-26/paper.pdf) | E |

### Camada Roblox

| Fonte | Evidência |
|---|---|
| [Server Authority, full release](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993) | ANÚNCIO |
| [Server Authority](https://create.roblox.com/docs/projects/server-authority) | DOC |
| [CCL, full release](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267) | ANÚNCIO |
| [CCL, Studio Beta de abilities](https://devforum.roblox.com/t/studio-beta-expanding-the-character-controller-library-new-default-abilities-custom-abilities-api/4863739) | ANÚNCIO |
| [IAS, full release](https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416) | ANÚNCIO |
| [Input Action Manager, full release](https://devforum.roblox.com/t/full-release-input-action-manager/4965021) | ANÚNCIO |
| [Input Action System](https://create.roblox.com/docs/input/input-action-system) | DOC |
| [AJU fase 2](https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414) | ANÚNCIO |
| [Câmera ortográfica, Studio Beta](https://devforum.roblox.com/t/studio-beta-build-2d-isometric-and-top-down-games-with-orthographic-camera/4966772) | ANÚNCIO |
| [Shapecasts com Margin e SizeGradient](https://devforum.roblox.com/t/upgrading-shapecasts-margins-size-gradients-optimizations-and-more/4963119) | ANÚNCIO |
| [Collision Summaries](https://devforum.roblox.com/t/collision-summaries-api-detailed-collision-data-from-the-engine/4918568) | ANÚNCIO |
| [Frustum Streaming](https://devforum.roblox.com/t/frustum-streaming-stream-what-your-players-see/4904553) | ANÚNCIO |
| [State machines em Animation Graphs](https://devforum.roblox.com/t/full-release-state-machines-and-luau-expressions-in-animation-graphs/4997058) | ANÚNCIO |
| [Device e Network Simulator](https://devforum.roblox.com/t/full-release-new-device-simulator-toolbar-and-network-simulator/4861695) | ANÚNCIO |
| [Network Simulator](https://create.roblox.com/docs/studio/network-simulator) | DOC |
| [Correções de wedges](https://devforum.roblox.com/t/upcoming-fixes-for-wedge-part-collisions/4984595) | ANÚNCIO |
| [Improved Physics Replication](https://devforum.roblox.com/t/heads-up-upcoming-rollout-of-improved-physics-replication/4618365) | ANÚNCIO |
| [Unidades](https://create.roblox.com/docs/physics/units) | DOC |
| [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera) | DOC |
| [Full API Dump 0.748.0.7481526](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json) | DUMP |
| [StarterPlayer](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer) | DOC |
| [Tutorial do botão de upgrade](https://create.roblox.com/docs/tutorials/curriculums/core/scripting/script-an-upgrade-button) | DOC |
| [Avatar Settings](https://create.roblox.com/docs/studio/avatar-settings) | DOC |
| [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService) | DOC |
| [Task Scheduler](https://create.roblox.com/docs/performance-optimization/microprofiler/task-scheduler) | DOC |
| [Enum RenderPriority](https://create.roblox.com/docs/reference/engine/enums/RenderPriority) | DOC |
| [Deferred events](https://create.roblox.com/docs/scripting/events/deferred) | DOC |
| [Identify performance issues](https://create.roblox.com/docs/performance-optimization/identify) | DOC |
| [Enum PhysicsSteppingMethod](https://create.roblox.com/docs/reference/engine/enums/PhysicsSteppingMethod) | DOC |
| [Adaptive timestepping](https://create.roblox.com/docs/physics/adaptive-timestepping) | DOC |
| [Network ownership](https://create.roblox.com/docs/physics/network-ownership) | DOC |
| [Server Authority, técnicas](https://create.roblox.com/docs/projects/server-authority/techniques) | DOC |
| [Relato de atraso no SA](https://devforum.roblox.com/t/server-authority-input-delay-scales-with-player-count-at-high-ping/4763481) | COMUNIDADE + STAFF |
| [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) | DOC |
| [GroundController](https://create.roblox.com/docs/reference/engine/classes/GroundController) | DOC |
| [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart) | DOC |
| [AnimationConstraint](https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint) | DOC |
| [Animator](https://create.roblox.com/docs/reference/engine/classes/Animator) | DOC |
| [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack) | DOC |
| [Customizing the camera](https://create.roblox.com/docs/workspace/camera) | DOC |
| [TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService) | DOC |
| [PlayerModule no espelho v0.749](https://github.com/MaximumADHD/Roblox-Client-Tracker/tree/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule) | ESPELHO |
| [WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) | DOC |
| [RaycastParams](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams) | DOC |
| [Streaming techniques](https://create.roblox.com/docs/workspace/streaming/techniques) | DOC |
| [BaseCamera.lua no espelho](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/BaseCamera.lua) | ESPELHO |
| [Player](https://create.roblox.com/docs/reference/engine/classes/Player) | DOC |
| [Frustum Streaming, guia](https://create.roblox.com/docs/workspace/streaming/frustum) | DOC |
| [VR guidelines](https://create.roblox.com/docs/production/publishing/vr-guidelines) | DOC |
| [InputContext](https://create.roblox.com/docs/reference/engine/classes/InputContext) | DOC |
| [GuiObject](https://create.roblox.com/docs/reference/engine/classes/GuiObject) | DOC |
| [InputAction](https://create.roblox.com/docs/reference/engine/classes/InputAction) | DOC |
| [ContextActionService](https://create.roblox.com/docs/reference/engine/classes/ContextActionService) | DOC |
| [InputBinding](https://create.roblox.com/docs/reference/engine/classes/InputBinding) | DOC |
| [Resposta de staff sobre dead zones](https://devforum.roblox.com/t/client-beta-input-action-system-is-now-available-to-publish-in-experiences/3890979/79) | STAFF |
| [Enum KeyCode](https://create.roblox.com/docs/reference/engine/enums/KeyCode) | DOC |
| [CameraInput.lua no espelho](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/CameraInput.lua) | ESPELHO |
| [UserInputService](https://create.roblox.com/docs/reference/engine/classes/UserInputService) | DOC |
| [Enum DevTouchMovementMode](https://create.roblox.com/docs/reference/engine/enums/DevTouchMovementMode) | DOC |
| [Enum ScreenInsets](https://create.roblox.com/docs/reference/engine/enums/ScreenInsets) | DOC |
| [GuiService](https://create.roblox.com/docs/reference/engine/classes/GuiService) | DOC |
| [Update to Input Processing, 2023](https://devforum.roblox.com/t/update-to-input-processing/2232983) | ANÚNCIO, autor não confirmado como staff |
| [ControlModule no espelho](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/ControlModule/init.lua) | ESPELHO |
| [CCL, custom abilities](https://create.roblox.com/docs/characters/character-controller-library/custom-abilities) | DOC |
| [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter) | DOC |
| [Model](https://create.roblox.com/docs/reference/engine/classes/Model) | DOC |
| [Bone](https://create.roblox.com/docs/reference/engine/classes/Bone) | DOC |
| [Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D) | DOC |
| [Particle emitters](https://create.roblox.com/docs/effects/particle-emitters) | DOC |
| [Qualidade automática e draw distance](https://devforum.roblox.com/t/increasing-the-minimum-draw-distance-to-500-studs-and-other-auto-quality-level-improvements/4977292) | ANÚNCIO |
| [Beam](https://create.roblox.com/docs/reference/engine/classes/Beam) | DOC |
| [Highlight](https://create.roblox.com/docs/reference/engine/classes/Highlight) | DOC |
| [Sound](https://create.roblox.com/docs/sound) | DOC |
| [Audio](https://create.roblox.com/docs/audio) | DOC |
| [Sound](https://create.roblox.com/docs/reference/engine/classes/Sound) | DOC |
| [AudioPlayer](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer) | DOC |
| [AudioFader](https://create.roblox.com/docs/reference/engine/classes/AudioFader) | DOC |
| [SoundService](https://create.roblox.com/docs/reference/engine/classes/SoundService) | DOC |
| [HapticEffect](https://create.roblox.com/docs/reference/engine/classes/HapticEffect) | DOC |
| [HapticService](https://create.roblox.com/docs/reference/engine/classes/HapticService) | DOC |
| [RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent) | DOC |
| [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent) | DOC |
| [Client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary) | DOC |
| [Repositório Creator Docs, commit 47ec857d](https://github.com/Roblox/creator-docs/tree/47ec857d6a0805124d089d3a2f68d970ccbf70d0/content/en-us) | DOC |
| [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings) | DOC |
| [Console guidelines](https://create.roblox.com/docs/production/publishing/console-guidelines) | DOC |
| [Test on hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware) | DOC |
| [Performance Simulator](https://devforum.roblox.com/t/test-graphics-and-memory-on-lower-end-devices-with-the-performance-simulator/4979313) | ANÚNCIO |
| [Controller Emulator](https://create.roblox.com/docs/studio/controller-emulator) | DOC |
| [Testing modes](https://create.roblox.com/docs/studio/testing-modes) | DOC |

## Adendo: contextos e sensações

**Este adendo junta a rodada extra de notas (06 a 09), que organiza câmera, movimento, juice e Roblox por contexto e pela sensação buscada.** Ele não substitui o resto do relatório. Cada linha resume uma decisão de design com cinco partes: a sensação que o contexto busca, as técnicas que costumam criá-la, o que a quebra, como testar e quanto a evidência sustenta a recomendação. As etiquetas vêm das notas. **[P]** é fonte primária: o dev falando do próprio trabalho ou a documentação oficial. **[P via S]** é a fala do dev citada numa reportagem. **[E]** é estudo, **[S]** é fonte secundária, **[O]** é opinião e **[I]** é inferência do pesquisador. "Não aberto" quer dizer que só o resumo ou o snippet foi lido. Na camada Roblox valem as etiquetas que a nota 09 usa. Nenhuma pista [S] ou [O] foi promovida a fato, e os exemplos de jogos explicam técnicas, não servem de molde para recriar esses jogos. Todo valor citado continua preso ao jogo e ao contexto de origem.

### Câmera: o contexto decide quanta câmera o jogador controla e quanto movimento ele não comandou

**O gênero decide duas coisas antes de qualquer número: a câmera comunica o estado do corpo ou funciona como instrumento de medição, e o que ela pode deixar fora do quadro.** Em primeira pessoa, horror e parkour usam corpo e movimento para criar presença. O shooter competitivo tira quase tudo o que atrapalha a leitura. O caso de parkour com a melhor documentação foi na direção contrária à intuição: segundo a DICE, a equipe de *Mirror's Edge* **removeu** o head bob da build mostrada na GDC. Passou a simular a posição dos olhos em vez da cabeça, acrescentou um ponto central desligável para fixar o olhar, alargou o FOV e clareou a direção de arte, porque a arte "suja" causava simulation sickness em alta velocidade. Nenhum número foi publicado ([Engadget, P via S](https://www.engadget.com/2008/07/17/how-mirrors-edge-fights-simulation-sickness/); [GamesRadar, P via S, não aberto](https://www.gamesradar.com/games/action/mirrors-edge-originally-looked-like-every-other-unreal-game-in-2008-but-it-literally-made-people-sick-moving-very-fast-through-the-world-you-got-simulation-sickness)). Em terceira pessoa, distância, altura e ombro escolhem **qual relação** aparece na tela. Para Hirabayashi, a OTS do remake de *RE2* mostra "o mordedor e o mordido" no mesmo quadro. Kanda conta que a câmera nova obrigou a refazer o Licker, que passou a usar o espaço em 360° ([Wccftech, P via S](https://wccftech.com/resident-evil-2-remake-camera/)). Na mesma linha, a câmera livre do remake de *Silent Hill 2* deixou o combate fácil demais até os inimigos mudarem ([GamingBible, P via S, não aberto](https://www.gamingbible.com/features/silent-hill-2-remake-developer-interview-398071-20240816)). **[I] Trocar a câmera é trocar o design de inimigos e a dificuldade, não só o rig.**

| Contexto | Sensação buscada | Técnicas que a criam | O que a quebra | Como testar | Evidência |
|---|---|---|---|---|---|
| 1ª pessoa, parkour | velocidade e corpo sem enjoo | simular os olhos, não a cabeça; FOV mais largo; ponto de fixação desligável; arte clara; roll curto no wallrun [I] | câmera presa a um osso animado; head bob em alta velocidade | relato de enjoo por sessão; comparar A/B com e sem bob | P via S (DICE); números ausentes |
| 1ª pessoa, horror | presença e vulnerabilidade | bob sutil ligado a medo ou cansaço; landing dip marcado; mãos ou lanterna para ancorar; olhar para trás custa tempo [I] | câmera tão restrita que vira frustração de navegação [I]; monstro examinado de perto | jogar como novo jogador, à noite, em sessão longa ([Frictional, P via S](https://gamedeveloper.com/design/four-ways-to-design-for-horror-from-i-amnesia-i-dev-frictional-games)) | princípios P via S; nada medido por gênero |
| 1ª pessoa, competitivo | instrumento estável e justo | FOV fixo ou com teto igual; aspect ratio limitado; nenhum bob ou roll automático [I] | recoil visual que tira o alvo do quadro [I]; vantagem periférica no ultrawide | telemetria por configuração; contagem de "morri sem ver" [I] | S: os 103° e o letterbox do *Valorant* vêm de guias ([TechRadar, S](https://techradar.com/news/valorant-interview-talking-the-tech-behind-one-of-pcs-most-competitive-shooters)); falta o texto da Riot |
| 3ª pessoa OTS, horror | luta próxima e aflição | câmera curta perto do ombro; ombro fixo com troca manual; FOV mais estreito ao mirar [I] | ameaça que ataca de fora do quadro sem aviso; câmera que gira sozinha para mostrar o monstro [I] | % de dano recebido de fora do quadro; pergunta "foi justo?" [I] | P via S (*RE2*, *Dead Space*, Schofield) |
| 3ª pessoa, ação estilizada | estilo visível | aproximar a câmera "o mais perto possível" sem prejudicar a jogabilidade ([Itsuno, P via S](https://gameinformer.com/gamescom-2018/2018/08/24/capcoms-hideaki-itsuno-on-ninja-theory-nico-and-the-difference-between)); enquadramento automático de grupos [I] | OTS perto demais diante de hordas [I] | contagem de golpes recebidos fora do quadro [I] | P via S |
| 3ª pessoa narrativa | intimidade | ficar perto, sem cortes para outra pessoa, protagonista no centro ([Barlog, P via S](https://gamedeveloper.com/business/how-i-god-of-war-i-uses-cameras-to-craft-a-more-intimate-experience)) | combate com muitos inimigos; cortes; câmera girando sozinha em momentos emocionais [I] | descrição do personagem depois da sessão; tempo olhando o rosto [I] | P via S; crítica [O] diz que o plano contínuo custa escala |
| Plataforma 3D | não se perder; julgar profundidade | câmeras autorais (no *Galaxy 2*, "várias centenas" ajustadas à mão); cabeça do herói sempre para cima; câmera paralela a distância fixa desde *3D Land*; câmera livre como opção avançada ([Iwata Asks Galaxy 2, P](https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Super-Mario-Galaxy-2/Volume-2-Koizumi-Motokura-Hayakawa-and-Hayashida/4-A-New-Continent/4-A-New-Continent-238140.html); [Iwata Asks 3D World, P](https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Super-Mario-3D-World/Super-Mario-3D-World/3-An-Instinctively-Good-Feeling-/3-An-Instinctively-Good-Feeling--829583.html)) | câmera livre sem sombra nem marca no chão [I]; vistas de cabeça para baixo que invertem esquerda e direita | quedas por erro de profundidade; contagem de "me perdi" [I] | **P forte** (Nintendo, [Gavin](https://all-things-andy-gavin.com/2011/02/02/making-crash-bandicoot-part-1/)) |
| Lock-on, soulslike | duelo, peso e ameaça | câmera baixa no eixo jogador→alvo; pitch que sobe com o tamanho do alvo; o jogador escolhe entre lock e câmera livre [I] | ponto de mira no centro de um modelo gigante; câmera atravessando o chão ([devlog *Psyche*, P indie](https://sadogrestudios.itch.io/psyche/devlog/623213/camera-lockon-view-blocking)); zoom que "respira" a cada golpe [I] | perda de alvo no quadro durante saltos do chefe [I] | **fraca**: nada primário da FromSoftware; [O] de jogadores |
| Lock-on, monstro grande | ler partes e feridas | mirar partes em vez do centro; afastar a câmera pela distância e não pelo ataque; modo de foco que orienta sem travar [I] | não entender quais ataques funcionam ([Capcom IR, P via S, não aberto](https://www.capcom.co.jp/ir/english/interview/2019/vol01/)) | taxa de acerto em partes [I] | P via S, não aberto |
| 2D, runner | velocidade com tempo para reagir | look-ahead calculado em tempo: no *Canabalt*, 480 px vistos a 800 px/s dão cerca de 0,6 s, contra um reflexo estimado em 0,3 s; herói no extremo esquerdo; parallax de fundo lento ([Tuning Canabalt, P](https://gamedeveloper.com/design/tuning-canabalt)) | zoom out, que mostra mais mas deixa tudo mais lento | mortes por "não deu tempo de ver"; recalcular a cada aumento de velocidade [I] | **P forte**; o 0,6 s é deste jogo |
| 2D, precisão e metroidvania | desafio legível; revelação | mostrar a sala inteira antes do primeiro input; regiões que travam as bordas; zoom out leve na entrada de áreas grandes [I] | câmera que se move durante um salto difícil; borda escondendo uma ameaça imprevisível [I] | tempo entre respawn e primeiro input; % de mortes por "não vi" [I] | S/O (análises de *Celeste* e *Hollow Knight*); falta fonte primária |
| 2D/3D, co-op em tela compartilhada | ritmo social justo | regra explícita de quem manda; tela única em vez de split no *3D World*; no split da Hazelight, o mix de áudio também é dividido ([Audiokinetic, P via S](https://blog.audiokinetic.com/behind-the-sound-of-it-takes-two-a-qa-with-the-hazelight-audio-team)) | regra implícita de arrasto ou teleporte [I]; custo de renderizar duas vezes | perguntar quem se sentiu arrastado [I] | P e P via S |
| Top-down, twin-stick | mira legível | zoom leve e câmera deslocada **na direção da mira**; sensibilidade menor no modo de mira precisa ([Venturelli, P via S](https://gamedeveloper.com/design/everything-i-learned-about-dual-stick-shooter-controls)) | inimigos fora da tela sem indicador [I] | tempo até detectar o atacante [I] | P via S (só tradução e snippet) |
| Isométrica, ARPG e tática | clareza na decisão | escolher o **raio de decisão** e derivar dele o zoom; outline opcional ([Blizzard, P](https://news.blizzard.com/en-us/article/23954932/combatting-demons-with-accessibility-in-diablo-iv)); preview da ação inimiga ([*Into the Breach*, P via S](https://gamedeveloper.com/design/-i-into-the-breach-i-dev-on-ui-design-sacrifice-cool-ideas-for-the-sake-of-clarity-every-time-)); rotação em passos de 90° na tática [I] | câmera perto demais em hordas ([fórum, O](https://eu.forums.blizzard.com/en/d4/t/diablo-4s-camera-is-too-zoomed-in/2443)); rotação livre que desorienta no grid [I] | erros de leitura por decisão; uso do outline [I] | P (acessibilidade); a distância do *D4* é só S/O |
| Estratégia | comandar escalas diferentes | zoom contínuo até ícones quando as unidades variam 100× em tamanho ([PC Gamer, P via S, não aberto](https://pcgamer.com/the-making-of-supreme-commander)) | um "mar de ícones" que torna a arte irrelevante ([espelho de fórum, O](https://red.bismuth.it/r/FrostGiant/comments/k5b4fa/the_case_against_higher_zoom_levels)) | tempo jogado em cada nível de zoom [I] | conflito P via S × O |
| Cozy | calma e lar | câmera lenta e previsível, sem shake, ângulo fixo ou poucos ângulos, horizonte visível; o mundo curvo de *Animal Crossing* mostra o céu sem câmera que role ([80.lv, S](https://80.lv/articles/this-is-your-reminder-that-animal-crossing-new-leaf-s-world-is-a-cylinder/)) | tremor; cortes bruscos; ameaça escondida [I] | escala de calma antes e depois; frequência de ajustes manuais da câmera [I] | **fraca**: S e [I] |
| Fixa e rail | autoria, composição, dread | cada câmera é um plano com função; histerese nos volumes de troca; manter a referência do input até soltar o stick ou girá-lo mais que ~90° ([fóruns, O](https://forums.unrealengine.com/t/how-can-i-have-the-character-continue-to-move-in-the-same-direction-after-a-camera-swap/1334434)); mudança de mais de 30° entre cortes ([itch.io, O](https://itch.io/post/2820414)) | input invertido no corte; sala sem saída visível; ameaça que entra no quadro já em alcance [I] | mortes logo depois de um corte; tempo para atravessar [I] | P via S para os motivos dos remakes; O para as regras de corte |

**As sensações transversais também têm técnicas próprias.** Para **escala**, o único estudo direto de ângulo vem de fora dos jogos e tem efeito pequeno. Em Thomas e Pemstein (2015), com N=84, uma webcam 17 cm abaixo do centro fez a mesma pessoa parecer mais alta, 175,79 cm contra 171,93 cm (p=0,017). No jogo de coordenação, o efeito no nível dos pares foi só marginal (p=0,061) ([Frontiers, E](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2015.00306/full)). Nos jogos, a equipe de *Shadow of the Colossus* descobriu que um colosso nadando na velocidade do herói "parecia fraco" ([Siliconera, P via S](https://www.siliconera.com/graphic-designers-discuss-creating-shadow-of-the-colossus-majestic-world/)). **[I]** Daí a receita testável: pôr uma referência de tamanho conhecido no quadro, usar câmera baixa com o objeto cortado pela borda superior, movê-lo devagar e acrescentar névoa. Enquadrar o gigante inteiro o transforma em miniatura. O teste pede ao jogador que estime a altura "em vezes o herói", comparando A e B. Para **horror e dread**, a câmera controla a informação: a imaginação vale mais que a exposição, e um monstro examinado de perto perde a ameaça ([Grip sobre jogo alheio, O, não aberto](https://www.dsogaming.com/news/frictional-games-dev-on-alien-isolation-horror-game-suffers-from-two-major-horror-design-issues)). **[I]** Separar dread de susto ajuda: o dread pede câmera calma e estável; o susto pede a câmera parada para o evento entrar no quadro. O teste sugerido é um playtest silencioso gravado com rosto e jogo, com medo e justiça de 1 a 7 por segmento e A/B entre grupos diferentes para evitar o efeito de aprendizado. Para **comédia**, as notas só trazem [I]: mostrar causa e efeito no mesmo quadro, usar distância média-longa para ver o corpo inteiro e manter a câmera estável para o timing ser do mundo. O teste é contar risadas no vídeo e onde elas ocorreram.

**A velocidade tem fontes em conflito, e as notas tratam isso como mecanismos diferentes, não como uma regra.** Em jogos de corrida em terceira pessoa, Holm et al. (2017) relatam que um FOV geométrico maior aumentou a velocidade percebida e que motion blur forte a diminuiu ([Springer, E, não aberto, N não visto](https://rd.springer.com/chapter/10.1007/978-3-319-55834-9_14)). Diels e Parkes (2010) acharam efeito do fator de escala visual na velocidade escolhida, mas a tese de Goodenough (2010) achou velocidade percebida **menor** com GFOV maior ([TRID, E, não aberto](https://trid.trb.org/View/1646045); [Clemson, E, não aberto](https://tigerprints.clemson.edu/all_theses/978)). Já o roadie run de *Gears of War* **estreita** o FOV, baixa a câmera e treme muito, embora o personagem corra só 1,2× a velocidade normal ([GameSpot, P via S, não aberto](https://www.gamespot.com/news/6167213.html)). **[I]** Fluxo óptico, instabilidade e enquadramento são alavancas distintas. Teste-as em A/B com uma tarefa de matching, em que o jogador ajusta a cena B até ela "parecer tão rápida" quanto a A, e some a carga vestibular delas no orçamento de conforto do Núcleo 5.2.

**Sobre controle e medo, o resultado medido é nulo e precisa ser dito assim.** Na tese de MacPherson (2021), com N=80, dos quais 69 homens, três níveis de agência num jogo de horror não mudaram o medo nem a agência medidos. O estudo foi remoto por causa da COVID, o que os autores apontam como possível causa ([UNB, E](https://unbscholar.dspace.lib.unb.ca/server/api/core/bitstreams/06071453-bb33-4c34-9fef-deb59836c73e/content)). Nenhum estudo encontrado compara câmera fixa com livre, ou primeira com terceira pessoa, **dentro do horror** medindo medo. As fontes também discordam sobre câmera fixa. Tsuboyama disse em 2024 que a câmera do *Silent Hill 2* original "não foi um compromisso", mas outras matérias dizem que ele nunca ficou satisfeito com os ângulos impostos pelo PS2 ([Automaton, P via S, não aberto](https://automaton-media.com/en/news/the-original-silent-hill-2s-camera-was-not-a-compromise-director-talks-about-navigating-technical-limitations-with-deliberate-direction/); contra [Kotaku, P via S, não aberto](https://kotaku.com/silent-hill-2-remake-changes-camera-director-konami-ps2-1851667016)). No *RE2*, Turner diz que a equipe testou primeira pessoa e câmera fixa, enquanto Kanda diz que não pensaram em alternativas ([VideoGamer, P via S](https://www.videogamer.com/?p=90993); [Game Informer, P via S, não aberto](https://gameinformer.com/interview/2018/07/05/resident-evil-2s-producers-on-new-areas-and-scarier-zombies)). **As lacunas de câmera são estas:** nenhum valor primário de distância, altura ou FOV por gênero; nada primário da FromSoftware ou da Platinum sobre lock-on; nada primário de Team Cherry, Maddy Thorson ou Moon Studios sobre câmera 2D; e quase nada primário sobre comédia e cozy. A cobertura é boa para câmera fixa e remakes, plataforma 3D e runner. É fraca para soulslike, precisão 2D, ARPG isométrico, comédia e cozy.

### Movimento: o eixo peso↔controle vem da aceleração e do air control; câmera e som vendem a sensação

**A nota 07 usa as etiquetas em inglês [primary], [study], [secondary] e [opinion], que equivalem a P, E, S e O, e elas foram mantidas abaixo.** O achado mais consistente é que **a duração da aceleração e da desaceleração, junto com o air control, define o eixo entre peso e controle**. Câmera, áudio e animação vendem a sensação sem mudar a física. Existe um estudo controlado sobre exatamente essa variável, Dahl e Kraus (2015), mas os resultados não foram lidos ([researchr, study](https://researchr.org/publication/DahlK15)). O resto vem de praticantes: rampas longas dão peso, rampas curtas dão controle ([Game Developer, opinion](https://gamedeveloper.com/design/game-feel-tips-iii-more-on-smooth-movement)), e air acceleration baixa demais impede corrigir a trajetória e deixa tudo "pesado" ([Game Developer, opinion](https://gamedeveloper.com/design/platformer-controls-how-to-avoid-limpness-and-rigidity-feelings)). Um log de playtest registra que jogadores dizem preferir mais controle, embora abrir mão de parte dele possa parecer melhor ([devlog, secondary](https://swescot.itch.io/oneplatform/devlog/94278/one-platforms-movement)). **[I] Por isso o que o jogador diz preferir não substitui medir o desempenho.** A tabela abaixo dá direções, não valores, e é toda [I] na nota.

| Sensação | Aceleração e desaceleração | Curva | Air control | Animação × física | Câmera | Áudio e feedback |
|---|---|---|---|---|---|---|
| Peso | rampa longa; skid ao parar | turn rate limitado; pivô perde velocidade | baixo | root motion aceitável; anticipation | mais lag; shake no pouso | passos graves; impacto escalado pela altura |
| Agilidade | rampa curta | quase instantânea | alto; double jump ou dash | o código manda, a animação segue | responsiva; FOV um pouco maior | whooshes curtos |
| Velocidade e fluxo | top speed só com input mantido; boosts encadeáveis | curvas suaves preservam momentum | médio, preservando a velocidade horizontal | a física preserva momentum entre estados | FOV cresce com a velocidade; tilt | vento crescente |
| Precisão | rampa curta e simétrica, sem overshoot | instantânea | alto e consistente | a animação nunca atrasa o input | estável; sem auto-rotação no ar | contato nítido; sombra |
| Vulnerabilidade | lenta; sprint curto com stamina | limitada, inclusive a câmera | baixo | interações longas | próxima; campo restrito | respiração; passos do próprio jogador |
| Power fantasy | rápida, com cancels | instantânea ou com snap a alvos | alto | exagerada, mas cancelável | shake e hit stop em ações fortes | impactos longos |
| Playfulness | overshoot, ragdoll, tropeço | inércia cômica | médio | a física manda | mais distante | sons cômicos; squash e stretch |

**Por contexto, as técnicas e os testes mudam.** A tabela resume a nota. As técnicas marcadas como [I] são hipóteses a testar.

| Contexto | Sensação buscada | Técnicas que a criam | O que a quebra | Como testar | Evidência |
|---|---|---|---|---|---|
| Precisão em plataforma 3D e obstacle course | precisão justa, "foi culpa minha" | **sombra vertical** logo abaixo do personagem e de todo objeto no ar, tratada como regra de design, como nos Mario 3D ([Iwata Asks 3D Land, primary](https://www.nintendo.co.uk/Iwata-Asks/Iwata-Asks-SUPER-MARIO-3D-LAND/Vol-1-SUPER-MARIO-3D-LAND/4-It-s-So-High-I-m-Scared-/4-It-s-So-High-I-m-Scared--216999.html)); prioridade à sombra do próprio jogador no multiplayer, pitch levemente para baixo em saltos longos, arco fixo por tipo de salto e landing assist que nunca puxa contra o input [I] | shadow map que esconde a sombra de leitura (o problema da "double shadow", [Schreibt, secondary](https://simonschreibt.de/page/3/)); câmera que gira no ar; colisão diferente do visual; momentum herdado sem pista visual [I] | separar erros de profundidade (cair antes ou depois do alvo) dos laterais; A/B com e sem sombra; perguntar depois de cada morte "por que caiu?" [I] | primary sobre a sombra; nenhum número de dev; a tese da DiVA não foi lida |
| Combate 3D | commitment × responsividade | tabela explícita de duração total, janela de i-frames, recovery e cancel windows; rotação livre na locomoção e limitada nos ataques, com tracking curto no início; distância do dodge tratada como level metric [I] | i-frames invisíveis; buffer longo que faz o personagem rolar "sozinho"; i-frames que vazam para dodges falhos ([itch.io, secondary](https://itch.io/post/4582571)) | % de dodges que tomam dano no último frame; tempo entre telegraph e input; "o golpe pareceu acertar?" [I] | postmortem estudantil ([Uppsala, primary](https://babel.speldesign.uu.se/?p=1166845)), opinion e secondary; **nenhum número oficial de i-frames** |
| Traversal | liberdade e fluxo | gatilho, aderência, recompensa, limite e leitura. No wall run de *Titanfall*, o primeiro protótipo puxava o jogador para a parede e depois ganhou gravidade gradual; o boost justificou correr na parede; o tilt começava já no pulo em direção à parede; o landing bob escalava com a altura ([Game Developer, primary](https://www.gamedeveloper.com/design/designer-interview-getting-i-titanfall-i-s-controls-just-right)). Em *BotW*, quem esgota a stamina desliza em vez de cair ([Kotaku, primary via entrevista](https://kotaku.com/1793018219)). No swing de *Spider-Man*, um botão inicia e completa o movimento, e o acerto levou cerca de 3 anos ([GamesRadar, primary via artigo](https://www.gamesradar.com/it-took-three-whole-years-for-insomniac-to-get-marvels-spider-mans-web-swinging-just-right)) | superfície ambígua; mover a view sem input, porque "any time we move the view without your input that can cause motion sickness" (Haggerty, mesma fonte); assist contra o input [I] | mapa de calor de mantles falhos; "intent misses"; questionário de enjoo em 1ª pessoa; ver se o jogador **escolhe** a traversal quando o chão também serve [I] | **primary bom**; os "~30 mph" são do artigo, não do dev |
| Horror | vulnerabilidade | aceleração lenta e turn rate limitado com **latência baixa**; sprint com stamina sinalizada por respiração; perseguidor mais rápido na reta e mais lento em portas e curvas [I] | morte por input que não respondeu; colisão em quinas; checkpoint longo, que transforma medo em tédio [I] | medidas comportamentais: tempo parado, olhar para trás, recusa em avançar, mortes repetidas no mesmo ponto [I]; playtest interno longo, segundo Grip ([Game Developer, primary via entrevista](https://gamedeveloper.com/design/four-ways-to-design-for-horror-from-i-amnesia-i-dev-frictional-games)) | **fraca**: filosofia primária, sem números |
| Shooter competitivo | fairness e skill legível | acoplar movimento e precisão por estados, para que parar rápido vire skill. A Riot publicou tempos de transição medidos por terceiros com Phantom, frame rate inconsistente e amostra não informada: counter-strafe Run→Walk 0,055 s, Run→DeadZone 0,104 s e Run→Stop 0,160 s ([devtrackers, primary](https://devtrackers.gg/valorant/p/f29d0021-walking-running-accuracy-too-high)); animação de 3ª pessoa fiel à velocidade real [I] | tech só possível num dispositivo; mudanças de direção ilegíveis | precisão por estado de movimento; kills em movimento pleno por arma; "entendeu o que o oponente fez?" [I] | primary; os valores são do *Valorant* e não um padrão |
| Stealth | tensão legível | ruído visível: no *Mark of the Ninja*, se o anel de som toca o inimigo, ele ouve; luz e sombra "totalmente binárias" ([Game Developer, primary via entrevista](https://www.gamedeveloper.com/design/reinventing-stealth-in-2d-with-i-mark-of-the-ninja-i-); [GamesBeat, primary via entrevista](https://gamesbeat.com/inspiration-behind-mark-of-the-ninja/)); 2 ou 3 tiers com trade-off claro [I] | tier intermediário morto: no protótipo, "no one moved at the walking speed — ever" ([Giant Bomb, primary via artigo](https://giantbomb.com/posts/the-long-road-from-ninja-to-mark-of-the-ninja)) | tempo em cada tier, com menos de 5% indicando corte; detecções "injustas"; A/B da visualização do ruído [I] | primary em 2D; nada sobre stealth 3D |
| Cozy | relaxar e brincar | mover e planar como brinquedo ([*A Short Hike*, primary via entrevista](https://www.gamedeveloper.com/disciplines/road-to-the-igf-adam-robinson-yu-s-i-a-short-hike-i-)); respawn no último chão seguro; glide como rede de segurança [I] | punição escondida; precisão em trecho obrigatório; câmera brusca [I] | abandono depois de quedas; adjetivos; exploração "por brincadeira" [I] | **fraca**: um exemplo; o próprio dev diz que voar para qualquer lugar dificulta o level design ([Game Pilgrim, primary via entrevista](https://gamepilgrim.com/2020/02/26/developer-interview-adam-robinson-yu/)) |

**Na questão de skill ceiling contra acessibilidade, as duas fontes primárias decidem em direções opostas.** A Respawn anunciou em 2021 a remoção do tap-strafing do *Apex* porque ele era "inaccessible, lacks readability/counterplay, and is exacerbated by movement abilities" ([PC Gamer, primary via tweet](https://www.pcgamer.com/apex-legends-tap-strafing-removed)). Larson admitiu o custo em skill expression ([Dexerto, primary via entrevista](https://Dexerto.com/apex-legends/respawn-defends-apex-legends-tap-strafe-removal-criticism-1644249/)), e a mudança depois foi adiada por "unexpected side effects" ([PC Gamer, secondary](https://pcgamer.com/apex-legends-tap-strafing-nerf-has-been-delayed)). Já a Riot transformou o counter-strafe em skill necessária. **[I]** A checagem que a nota deriva pergunta se a tech é legível para o oponente, se tem counterplay, se funciona em todos os inputs, se se multiplica com outras habilidades e se o jogo é competitivo ou single-player. Ela também verifica se removê-la tem efeitos colaterais, e há um meio-termo: limitar o ganho e dar animação e som próprios à tech. **[I] Sobre animation-driven contra physics-driven, a nota sugere um híbrido:** a física decide a posição e a animação faz matching por warp ou IK. Mover a câmera para vender peso tem o custo de enjoo que Haggerty descreve. **As lacunas de movimento são estas:** nenhum número publicado por devs para plataforma 3D, i-frames, horror, stealth ou cozy; os resultados de Dahl e Kraus e o livro de Swink não foram lidos; power fantasy e playfulness só têm [I]; o status atual do tap-strafing não foi verificado; e nenhum tempo com frame rate explícito foi encontrado.

### Juice: o feedback forte vai para o resultado, e cada contexto tem um orçamento próprio

**A nota 08 usa as etiquetas [primário], [estudo], [secundário], [opinião] e [I], mantidas abaixo, e parte de uma base empírica transversal.** O estudo mais forte é Kao et al. (CHI 2024), pré-registrado, com **n=1.699**, num action RPG top-down próprio, em desenho 2×2 mais controle ([DOI, estudo](https://doi.org/10.1145/3613904.3642656)). Feedback **dependente de sucesso**, disparado só quando o golpe acerta ou o inimigo morre, melhorou curiosidade, efetância e competência. A amplificação, "inesperadamente", os reduziu. O mecanismo proposto é a **oclusão**: a grande bola de brilho do swing encobria o hit e o kill, e o jogador talvez não percebesse que acertou. A curiosidade foi o único preditor significativo do tempo de jogo voluntário, com cerca de +0,86 a 0,88 min por ponto na escala de 7, ou ~10,8% da média de 7,9 min. O enjoyment não previu esse tempo, e a variedade aleatória de feedback não aumentou a curiosidade. Os limites declarados são um único gênero, sessões curtas e nenhuma pretensão de valer para polish industrial. Pela revisão do mesmo paper, Kao 2020 (n=3.018) achou níveis médio e alto melhores que os extremos. Há uma discrepância: Kao 2024 chama os perdedores de "low and extreme", enquanto resumos do paper de 2020 falam em "none and extreme", e o original não foi aberto. **[I] Daí a regra-mãe da nota:** o feedback mais forte vai para o **resultado** (acerto, kill, coleta, compra confirmada), e o input recebe uma resposta imediata, pequena e legível. Nenhuma camada de VFX pode cobrir a seguinte na mesma cadeia. Variação aleatória pura é suspeita; variação aprendível, que codifica magnitude ou raridade, é mais defensável. Na avaliação, playtime voluntário e curiosidade contam ao lado do "gostou?". **Faltam estudos que comparem juice por contexto: quase todos usam action RPG ou match-3.**

| Contexto | Sensação buscada | Técnicas que a criam | O que a quebra | Como testar | Evidência |
|---|---|---|---|---|---|
| Combate | power, weight, closure, fairness ao apanhar | input aceito no mesmo frame; no contato, freeze, som e flash juntos; reação do alvo; partículas; UI; **camada exclusiva de kill** que o hit nunca usa. Melee pesa pelo contato; ranged divide disparo, voo e impacto, com hit marker e som de confirmação à distância; magia vende power pela carga. O pesado ganha antecipação e impacto mais grave. Dano recebido informa direção e quantidade, sem shake forte [I] | swing que oclui o hit; kill igual ao hit; dano recebido com mais juice que dano causado; números cobrindo o alvo; o mesmo som por horas [I] | **frame congelado** ("quem acertou quem? alguém morreu?"); teste sem som e teste só com som; A/B entre sujeitos medindo playtime voluntário; contar kills ocluídos em 10 min de horda [I] | estudo (Kao 2024) para a oclusão e o sucesso; a matriz por arma é [I]; **nenhum número de estúdio por tipo de arma** |
| Movimento | ler o estado (posso dar dash? estou no chão?) antes da sensação | estado de recarga na própria personagem: em *Celeste*, a cor do cabelo indica os dashes ([Wikipedia, secundário](https://en.wikipedia.org/wiki/Celeste_(video_game))); o pouso escala com a velocidade de queda, e pousos de rotina ficam quase silenciosos; o dash concentra o orçamento; speed lines só acima de um limiar; pool de passos com pitch variado [I] | antecipação que atrasa a física; shake em pouso de rotina; speed lines permanentes; cor de estado só por matiz [I]; contraste insuficiente: um dev achou a cor de dash "pretty unnoticeable" ([itch.io, opinião](https://itch.io/post/2197084)) | clipes de 2 s ("o dash estava disponível?"); sessão de 30 a 60 min; shake e blur no zero; filtro de daltonismo e escala de cinza [I] | secundário: a pausa de **4 frames** no dash de *Celeste* vem de uma transcrição da GMTK, não da dev ([GMTK, secundário](https://huggingface.co/datasets/taesiri/GMTK-Transcripts/viewer/default/train?p=335)); XAG 117 pede sliders de 0 a 100% para blur, shake e speed lines ([XAG 117, primário](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117)) |
| Recompensa e progressão | satisfação, progresso, surpresa, antecipação | a coleta voa até o contador, que reage; cadeias sobem de pitch; raridade com codificação **redundante** (cor, forma, som, luz, duração), cada tier ganhando uma camada que os de baixo nunca usam; som de "algo bom caiu" antes do visual, como no primeiro *Diablo* ([Mein-MMO, secundário](https://mein-mmo.de/en/fathers-of-diablo-explain-how-they-invented-loot-in-video-games-that-makes-us-addicted,670631)); level up como marco pulável; em incremental e tycoon, comunicar a **taxa** e agregar números [I] | inflação de juice; raridade só por cor; celebração que bloqueia o jogo; antecipação que "mente": o brilho dourado antes de uma legendary duplicada levou a Blizzard a mudar os packs ([PC Gamer, secundário](https://pcgamer.com/hearthstone-changing-card-packs-so-youll-never-get-duplicate-legendaries)) | **teste de memória**: o jogador estima quanto ganhou e compara-se com a telemetria; identificar o tier sem cor e sem som; telemetria de skip [I] | estudo via release: com som, as vitórias foram superestimadas em 24% contra 15% (n=96, slots, [U. Waterloo, estudo](https://uwaterloo.ca/news/news/music-gamblers-ears)); near-miss no Candy Crush (n=60, não aberto); falta estudo de apresentação de loot em jogos |
| UI e menus | clareza, confiança, nenhuma culpa ao errar | press que responde no mesmo frame; botão desabilitado explica o motivo; **compra em dois passos** ou hold-to-confirm, com preço real e celebração só depois; erro localizado com som suave; notificações em camadas (toast < badge < modal) [I] | animação que impede navegação rápida; compra num botão compartilhado com "continuar"; flashing; FTC contra Epic: **US$245 mi** por botões "counterintuitive, inconsistent, and confusing" que cobravam com um toque ([GamesRadar, primário regulador](https://www.gamesradar.com/fortnite-developer-ordered-to-pay-dollar245-million-to-players-tricked-into-making-unwanted-purchases)) | compra acidental apertando rápido depois de loading ou sleep; tempo de tarefas com e sem animação; análise de flashing ([XAG 118, primário](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118)) [I] | primário regulador; os limites de 0,1 s, 1 s e 10 s de Nielsen vêm de conhecimento prévio, não reaberto ([NN/g, secundário](https://www.nngroup.com/articles/response-times-3-important-limits/)) |
| Destruição | power, consequência, peso por material | rachaduras como affordance; dano em estágios antes da quebra; som por material; debris que assenta ou some [I] | debris que esconde inimigos; física flutuante; o mesmo som em tudo; poeira de tela cheia sem opção de desligar [I] | frame congelado ("onde está o inimigo?"); identificar o que é destrutível sem tentar [I] | **quase só [I]**; Kao 2024 como analogia de oclusão; nenhum postmortem aberto |
| Horror | tensão, vulnerabilidade, dread, alívio | retirar celebração e números; som conduz a informação; os "fear emitters" de *Dead Space* variam o medo ouvido com a proximidade ([Game Informer, primário via entrevista](https://gameinformer.com/b/features/archive/2009/12/11/feature-noises-in-the-dark-exploring-the-sounds-of-dead-space.aspx)); vocalizações sub-audíveis em *Dead Space 2* ([Game Developer, primário](https://gamedeveloper.com/audio/creating-audio-that-matters)); feedback corporal em vez de HUD; impacto pesado mas não empoderador [I] | juice arcade; som de pickup alegre; jump scares repetidos; **sutileza que vira ilegibilidade**; informação só por áudio, que exclui jogadores surdos [I] | FC e condutância comparando versões; slider contínuo de tensão no replay; "sabia de onde vinha a ameaça?"; áudio desligado com legendas [I] | primário sem números; a fala dos fear emitters é atribuída a "Viktor Veca" no snippet, e a nota pede conferir |
| Falha e morte | "foi culpa minha", "mais uma" | **a punição é o tempo até voltar a jogar** (McMillen, [Game Developer, primário](https://www.gamedeveloper.com/game-platforms/-i-super-meat-boy-i-s-mcmillen-explains-why-so-hard-)); beat curto de causa; retorno proporcional à frequência esperada de morte; progresso parcial; animação pulável depois da primeira vez [I] | morte longa e não pulável em trecho difícil; causa ocluída; loja depois da derrota, que a ACM trata como pressão indevida e proibida ([ACM, primário regulador](https://www.acm.nl/en/publications/acm-and-other-european-consumer-authorities-step-action-protect-gamers-against-deception)) | tempo da morte ao próximo input; quit logo depois da morte; "por que você morreu?" [I] | primário; nenhum valor em segundos para o respawn |

**A nota liga cada sensação a um perfil (quanto, quando, onde e em qual canal), e só duas linhas têm apoio direto.** **Power** tem apoio na definição original de juice de Gray et al., citada por Kao 2024, e no eixo de competência. **Fairness** tem apoio em McMillen, nas técnicas de tolerância de Thorson ([maddymakesgames, primário, lido via resumo](https://maddymakesgames.com/articles/celeste_and_forgiveness/)) e na ACM. Weight, satisfaction, surprise, tension, calm e urgency são [I] ou primário sem estudo. Calm não tem fonte específica, e urgency só tem os limites éticos. **[I] Os princípios que convergem são contraste, proporcionalidade ao sucesso e legibilidade.** A escalada cresce em dimensões (canais, duração, camadas exclusivas) e não só em intensidade. O pico fica reservado para marcos, como o "Extreme Fever" do *Peggle*, montado em camadas sucessivas ([Gamezebo, primário/secundário](https://www.gamezebo.com/news/peggle-how-a-spark-started-a-fever/)). A micro-variação de pitch e samples combate a fadiga, mas não gera curiosidade. Um **orçamento de juice** por contexto impede que um evento de rotina gaste o máximo.

**A ética do reward feedback tem base regulatória, e a academia discorda sobre como rotulá-la.** A FTC, o ICO e a ACM/CPC já tratam como ilegais ou não recomendados: compra por input ambíguo, pressão depois da derrota, preço escondido em moeda virtual e nudges contra o interesse da criança ([ICO Standard 13, primário regulador](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/13-nudge-techniques/)). As dicas do ICO para game designers estão "under review" depois do Data (Use and Access) Act de 19/06/2025, e a nota não verificou a versão atual. **[I] A linha operacional da nota tem sete pontos.** Celebrar na proporção do valor real e nunca uma perda líquida. Fazer a antecipação honesta sobre o tier. Não fabricar near-miss em sistemas aleatórios pagos. Não ligar feedback de recompensa a gasto real em produtos para menores. Mostrar o preço em moeda real. Oferecer pausa e salvamento. Revisar o "volte depois" de incrementais infantis contra o Standard 13. Zagal, Björk e Lewis (FDG 2013) catalogam dark patterns ([Chalmers, estudo/teoria](https://research.chalmers.se/en/publication/177148)). Deterding, Stenros e Montola (DiGRA 2020), lidos só pelo título e pelo resumo, criticam rotular padrões como intrinsecamente antiéticos ([White Rose, estudo/teoria](https://eprints.whiterose.ac.uk/156460/1/DiGRA_2020_paper_189.pdf)). **[I] Por isso a nota recomenda avaliar efeito e público em vez de proibir técnicas pelo nome.** Os estudos de slots e de Candy Crush usam adultos e sessões curtas, então extrapolar para crianças é plausível pelo mecanismo, mas **não demonstrado**. **As lacunas de juice são estas:** nenhum estudo controlado por contexto; nada sobre feedback de dano recebido contra dano causado; destruição e incremental sem fonte de design; nenhum estudo de weight, calm, urgency ou surprise como desfecho; e Dixon, Candy Crush, Kao 2020, Hicks 2019 e Juul e Begy sem leitura integral, com os números vindo de releases e da revisão de Kao 2024.

### Roblox: a câmera padrão serve à 1ª e à 3ª pessoa livre, e quase todo contexto especializado exige interceptar o ControlModule

**A nota 09 tem corte em 02/12/2026, dois dias depois do corte da camada Roblox principal (30/11/2026).** As etiquetas dela são mantidas. **[DOC]** é a fonte do repositório Roblox/creator-docs, commit `e5077d6`. **[DUMP]** é o Full API Dump 0.749.0.7491426: prova nome e default, mas não prova status de beta nem funcionamento em jogo publicado. **[ESPELHO]** são os scripts do PlayerModule no Roblox-Client-Tracker, commit `bd07b7fa`; é código interno, sujeito a FFlags desconhecidas. **[ANÚNCIO]** é post de staff, **[COMUNIDADE]** é material de terceiros e **[INFERÊNCIA]** é conclusão do pesquisador. **O achado que atravessa todos os contextos vem do [ESPELHO]: em `calculateRawMoveVector`, o `ControlModule` lê `Workspace.CurrentCamera.CFrame`, projeta o input no plano XZ pelo yaw da câmera e chama `Player:Move`** ([ControlModule, ESPELHO](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/bd07b7fa/scripts/PlayerScripts/StarterPlayer/PlayerModule/ControlModule/init.lua)). Por isso cortes, câmeras laterais e câmeras fixas mudam a direção do movimento, a menos que esse passo seja interceptado. Pela mesma razão, o strafe circular do lock-on sai de graça quando a câmera olha para o alvo [INFERÊNCIA]. Os dois ganchos baratos para câmera são `Humanoid.CameraOffset`, relativo ao HRP, cujo code sample oficial se chama "Walking-Camera-Bobble-Effect", e `Humanoid.AutoRotate`, com default `true` ([Humanoid, DOC](https://create.roblox.com/docs/reference/engine/classes/Humanoid)). `Enum.RenderPriority` define Input 100, Camera 200 e Character 300 [DUMP]. O tutorial oficial de câmera lateral e isométrica não usa Scriptable: ele sobrescreve `camera.CFrame` em `RenderPriority.Camera.Value + 1` ([tutorial, DOC](https://create.roblox.com/docs/tutorials/use-case-tutorials/input-and-camera/control-the-users-camera)).

| Contexto | Sensação buscada (núcleo) | Técnicas e APIs no Roblox | O que quebra | Como testar | Evidência e status |
|---|---|---|---|---|---|
| 1ª pessoa | presença ou instrumento estável | `CameraMode = LockFirstPerson` ([Camera, DOC](https://create.roblox.com/docs/workspace/camera)); bob escrito em `Humanoid.CameraOffset`, zerado no ar, em VR e com redução de movimento; viewmodel local em Camera+1 depois de bob e recoil; ADS interpolando `FieldOfView` com `dt` sem tocar o FOV base do usuário [INFERÊNCIA] | botões de tiro dentro da zona de arrasto da câmera no touch; mirar por `MouseDeltaSensitivity`, que segundo a doc não altera a sensibilidade escolhida pelo usuário ([UIS, DOC](https://create.roblox.com/docs/reference/engine/classes/UserInputService)) | sessão com Reduced Motion ligado; emulador de touch para ver conflito de polegares [I] | DOC + INFERÊNCIA; não há módulo de viewmodel confiável; não confirmado se a câmera padrão lê `GetMouseDelta` |
| Over-the-shoulder | relação personagem×alvo | no mouse, `CameraOffset` lateral + `MouseBehavior = LockCenter` + `AutoRotate = false` + yaw do HRP alinhado à câmera; no touch e no gamepad, alinhamento próprio ativado por estado (mirando, em combate) [INFERÊNCIA] | Shift Lock nativo só com `PreferredInput == KeyboardAndMouse` e offset padrão `(1.75, 0, 0)` ([MouseLockController, ESPELHO](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/bd07b7fa/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/MouseLockController.lua)); `CameraOffset` entra **antes** do Popper e empurra a câmera para dentro da parede [INFERÊNCIA]; não há API para forçar Shift Lock ([thread, COMUNIDADE](https://devforum.roblox.com/t/how-can-i-force-shift-lock/239206)) | encostar o ombro numa parede em cada tipo de input; trocar de ombro em corredor estreito [I] | ESPELHO + COMUNIDADE; ombro com colisão fina pede Scriptable |
| Lock-on | duelo e ameaça | `AutoRotate = false` com alvo; yaw do HRP para o alvo com taxa limitada por `AlignOrientation` no cliente dono; câmera atrás do jogador mirando o ponto médio jogador–alvo; ao soltar, `AutoRotate = true` e reset do SmoothDamp [INFERÊNCIA] | alvo gigante e câmera no chão, como no núcleo | perda do alvo no quadro durante saltos do chefe [I] | ✘ nenhum módulo de lock-on com adoção; API só AutoRotate |
| 2D lateral | tempo de reação e revelação | câmera em Camera+1 com profundidade fixa e look-ahead; movimento projetado no eixo X com `ControlModule.Enabled = false` e `Humanoid:Move`, ou `LinearVelocity` em `VelocityConstraintMode.Plane`/`Line` [DUMP]; NPCs e projéteis também restritos ao plano [INFERÊNCIA] | W/S apontam "para dentro" da câmera e geram drift em Z; ortográfica usada em jogo publicado | medir o drift de Z depois de 5 minutos de input diagonal [I] | DOC (tutorial) + ESPELHO |
| Top-down e isométrica | clareza na decisão | Scriptable com pitch fixo e yaw fixo ou em passos de 90°; perspectiva com FOV ~15–25 e mais distância no lugar da ortográfica; `ViewportPointToRay` + raycast para click-to-move; telhados por `LocalTransparencyModifier` em zonas com tag; Frustum Streaming ou `RequestStreamAroundAsync` [INFERÊNCIA] | a projeção ortográfica "is a Studio beta, so published games can't use it yet" ([Camera, DOC](https://create.roblox.com/docs/workspace/camera)); o Popper não ajuda em top-down | precisão de profundidade com FOV baixo; regiões sem streaming ao afastar a câmera [I] | DOC; nenhuma data de liberação da ortográfica |
| Fixa e trilho | autoria e dread | zonas com tag + `GetPartBoundsInBox`; Scriptable com corte seco ou blend curto; **direction hold**: ControlModule desligado e uma câmera de referência que só muda quando o stick volta ao neutro ou gira além de um limiar [INFERÊNCIA a partir do ESPELHO] | o jogador inverte no meio do corredor depois do corte; arrasto de câmera sem efeito no mobile | atravessar o mesmo corte 20 vezes em cada input e contar inversões [I] | INFERÊNCIA; a Roblox não documenta o direction hold |
| Obby e precisão | precisão justa | **Avatar Settings → Consistent Gameplay**, que "sets all avatars to the same height with the same box collider", com Single Collider ([Avatar Settings, DOC](https://create.roblox.com/docs/studio/avatar-settings)); `CharacterUseJumpPower = false` + `JumpHeight` fixo; sombra de pouso feita por raycast do HRP para baixo, em part fina sem colisão nem query, só no cliente [INFERÊNCIA] | StarterCharacter não é afetado; scripts que contam com HRP ou torso colidíveis; alguns avatares UGC parecem menores ([ANÚNCIO de 21/07/2025](https://devforum.roblox.com/t/introducing-avatar-settings-more-control-for-developers-better-expression-for-players/3828640)); `Touched` de dono-cliente confiado para progresso | medir gaps com o collider real; erros de profundidade com e sem sombra, como no núcleo [I] | DOC + ANÚNCIO; **sem dimensões oficiais do Single Collider** |
| Dash e esquiva | commitment × responsividade | o exemplo de custom ability da CCL é um Dash com `DashWindow` 0,2 s, `DashCooldown` 1,0 s e `ApplyImpulse(RootLookVector * 80 * AssemblyMass)` ([Custom abilities, DOC](https://create.roblox.com/docs/characters/character-controller-library/custom-abilities)); para distância previsível, `LinearVelocity` com `MaxForce` alto por 0,15–0,25 s, removida ao fim; sem SA, o cliente move e o servidor valida e abre as i-frames no tempo dele; com SA, a habilidade roda na simulação compartilhada [INFERÊNCIA] | `ApplyImpulse` chamado do cliente numa parte do servidor "não faz nada" ([BasePart, DOC](https://create.roblox.com/docs/reference/engine/classes/BasePart)); atrito do Humanoid corroendo o impulso; cliente dono forjando física ([Network ownership, DOC](https://create.roblox.com/docs/physics/network-ownership)) | distância do dash por tipo de chão; dodge sob Network Simulator [I] | DOC; os 0,2 s, 1,0 s e 80 são do exemplo, não padrão; i-frames com SA não documentadas |
| Traversal | liberdade e fluxo | escada por TrussPart invisível + mesh, sabendo que a subida é **70% da WalkSpeed** ([Humanoid, DOC](https://create.roblox.com/docs/reference/engine/classes/Humanoid)) e que a Truss é `2×2×n` ([TrussPart, DOC](https://create.roblox.com/docs/reference/engine/classes/TrussPart)); wall run por raycast lateral em Freefall com `LinearVelocity` no plano e gravidade parcial; mantle por dois raycasts e `AlignPosition`; slide com `LinearVelocity` decrescente [INFERÊNCIA] | deslocamento de dono-cliente sem validação de distância; `Climbing` do Humanoid em conflito com o mantle | "intent misses" perto de bordas, como no núcleo [I] | DOC para Truss; ✘ nenhum guia nem módulo confiável de wall run ou mantle |
| Natação | — (contexto técnico) | Terrain water; para água em parts, empuxo por `VectorForce` e troca de estado por zona, ou ControllerManager + `SwimController` ([SwimController, DOC](https://create.roblox.com/docs/reference/engine/classes/SwimController)) [INFERÊNCIA] | estado `Swimming` fora d'água vira `GettingUp` (DOC) | entrar e sair da água repetidamente nas bordas [I] | DOC; água em parts sem solução oficial |
| Horror (movimento) | vulnerabilidade | WalkSpeed baixa; stamina no servidor com `WalkSpeed` predito no cliente e histerese (voltar a correr só a partir de ~30%); respiração por `AudioPlayer` ou `Sound`; Shift Lock desligado se o design pedir [INFERÊNCIA] | flicker de sprint sem histerese; o Humanoid não tem aceleração configurável nativa | as medidas comportamentais do núcleo [I] | fraco: só INFERÊNCIA |
| Competitivo | fairness | SA quando o custo de cheat de movimento for alto; fora dele, validar o deslocamento por tick; Consistent Gameplay para hitbox igual [INFERÊNCIA] | hitbox variável por avatar | telemetria de correções de posição por jogador [I] | DOC/ANÚNCIO para SA, que segue opt-in e dependente da NGR em beta |
| Hits replicados | power com confirmação justa | atacante prevê som, flash, hit stop e háptica; servidor valida e envia o resultado por RemoteEvent **confiável**; vítima reage só à confirmação, porque "falso positivo frustra mais que atraso"; observadores recebem impactos cosméticos agregados por `UnreliableRemoteEvent` com número de sequência [INFERÊNCIA] | payload de URE acima de **1.000 bytes** descartado; sem listener, descarte imediato; nenhuma ordem em relação a RemoteEvents; ~500 req/s por cliente e por tipo ([URE, DOC](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent)) | o teste de frame congelado do núcleo, com e sem Network Simulator; contar efeitos fora de ordem [I] | DOC; módulos de hitbox com adoção pequena |
| Recompensa e moeda | satisfação honesta | som e partícula no cliente no contato; moeda que "voa" por `WorldToViewportPoint` e tween com spring antes do incremento; contador que reconcilia com o valor replicado sem "voltar" [INFERÊNCIA] | **itens aleatórios pagos** sem odds visíveis somando 100% ou só com um ícone (i) ([Paid random items, DOC](https://create.roblox.com/docs/production/monetization/paid-random-items)); `ArePaidRandomItemsRestricted` ignorado ([PolicyService, DOC](https://create.roblox.com/docs/reference/engine/classes/PolicyService)); falsa escassez, countdown que reinicia e "GET IT NOW" para menores ([Monetization, DOC](https://create.roblox.com/docs/production/monetization)) | o teste de memória do núcleo; revisão de cada tela pós-recompensa contra as regras [I] | DOC; near-miss em loot pago **sem regra explícita**, e a leitura da nota é INFERÊNCIA |
| UI | clareza | resposta em ≤1 frame no `Activated` ou no press da IAS; som curto; háptica só em gamepad e mobile; Reduced Motion respeitado nos pops [INFERÊNCIA]; springs de UI ([ripple, COMUNIDADE](https://github.com/littensy/ripple)) | pop e shake de UI ignorando a redução de movimento | tempo de tarefa com e sem animação [I] | parcial: módulos e INFERÊNCIA |
| Destruição | power e consequência | o servidor decide o que quebrou e envia ID + seed + ponto; cada cliente gera o debris local, com seed determinística, pooling, `CanQuery`/`CanTouch` falsos, limite global e queda de qualidade com o FPS; debris que afeta o gameplay fica no servidor, pouco e ancorado depois de assentar [INFERÊNCIA] | parts soltas viram de dono-cliente e aceitam física forjada; `SetNetworkOwner(nil)` causa jitter ([Network ownership, DOC](https://create.roblox.com/docs/physics/network-ownership)) | contagem de parts por cliente em device fraco; frame congelado [I] | fraco: ✘ nenhum limite numérico oficial de debris |
| Horror (feedback) | tensão | frequência de sustos tratada como decisão de **distribuição**: a categoria **Fear** separa scary de horrifying e pede a frequência; jumpscares, tensão sustentada e áudio sinistro sobem o rating ([Content ratings, DOC](https://create.roblox.com/docs/production/promotion/content-ratings)) | perder o acesso às contas Kids e Select | refazer o questionário depois de cada mudança de ritmo de sustos [I] | DOC |

**O esboço abaixo mostra o direction hold de câmeras fixas e não foi executado no Studio.** Ele parte da mesma ideia da nota 09, com ajustes: re-ancora quando o stick gira além de um limiar e mantém a referência enquanto o jogador segura a direção. O limiar varia entre as notas: ~45° na nota 09 e ~90° nos relatos de fórum da nota 06 [O]. Os 60° abaixo são só um ponto de partida para playtest. O `moveInput` vem de uma ação Direction2D da IAS, e `getLocalHumanoid` é uma função do projeto.

```lua
-- LocalScript. Não executado no Studio. ControlModule desligado; moveInput: Vector2 da IAS.
local RunService = game:GetService("RunService")
local camera = workspace.CurrentCamera
local DEAD, REANCHOR = 0.2, math.rad(60) -- hipóteses de playtest
local refYaw: CFrame?, refDir: Vector2? = nil, nil

local function yawOf(cf: CFrame): CFrame
	local flat = cf.LookVector * Vector3.new(1, 0, 1)
	if flat.Magnitude < 1e-3 then
		return CFrame.identity
	end
	return CFrame.lookAt(Vector3.zero, flat.Unit)
end

RunService:BindToRenderStep("DirectionHold", Enum.RenderPriority.Input.Value + 1, function()
	local humanoid = getLocalHumanoid()
	if not humanoid then
		return
	end
	local v: Vector2 = moveInput
	if v.Magnitude < DEAD then
		refYaw, refDir = nil, nil -- neutro: a próxima entrada adota a câmera atual
		humanoid:Move(Vector3.zero, false)
		return
	end
	local dir = v.Unit
	if refYaw == nil or math.acos(math.clamp(dir:Dot(refDir), -1, 1)) > REANCHOR then
		refYaw, refDir = yawOf(camera.CFrame), dir
	end
	humanoid:Move(refYaw:VectorToWorldSpace(Vector3.new(v.X, 0, -v.Y)), false)
end)
```

**A nota 09 traz um conflito de status que muda o que a camada Roblox principal afirma.** Aquela camada registrou a base da CCL como released, com a CCL2 em Studio Beta. Já a página índice da CCL no commit de 02/12/2026 mostra o BetaAlert "The CCL is currently in beta" ([CCL, DOC](https://create.roblox.com/docs/characters/character-controller-library)). A nota recomenda tratar a CCL inteira como beta até um anúncio resolver a contradição, e este adendo adota essa leitura conservadora. Para requisitos e política, a nota confirma pela doc o seguinte. Itens aleatórios pagos incluem pity systems e luck boosts como modificadores de probabilidade. Recompensas aleatórias **não pagas** dispensam divulgação. Para alcançar menores de 16, um jogo precisa de criador verificado com 2FA, questionário com rating até Moderate (9+) e uma avaliação que inclui **100 plays únicos de usuários altamente engajados em 60 dias** ([Kids and Select, DOC](https://create.roblox.com/docs/production/publishing/kids-and-select)). A data de lançamento desse sistema não foi achada, e o thread de 16/10/2026 sobre itens aleatórios pagos não pôde ser lido. **As lacunas da camada Roblox por contexto são estas:** nenhuma data para a ortográfica em jogos publicados; nenhuma API para forçar Shift Lock ou fazer lock-on; nenhuma dimensão oficial do Single Collider; i-frames sob SA não documentadas; nenhum guia de wall run, mantle, slide ou destruição; nenhum limite numérico de debris ou ownership; comportamento da URE sob SA e NGR não verificado; e nenhum módulo comunitário de lock-on, câmera de trilho ou viewmodel com adoção e manutenção. As afirmações sobre o PlayerModule dependem do espelho de 01/12/2026 e devem ser revalidadas a cada update do Studio. Nada foi testado no Studio nem em device real.

### Síntese do adendo: o que a rodada extra muda e onde ela continua fraca

**A rodada extra acrescenta um princípio às ordens de ajuste do relatório: antes de escolher técnicas, defina a sensação do contexto e o que o jogador precisa ler para senti-la.** Nas quatro notas, a mesma ferramenta muda de sinal conforme o contexto. Câmera nervosa serve à velocidade e destrói o cozy. Juice abundante serve ao power e destrói a tensão. Liberdade de câmera serve à exploração e atrapalha a plataforma 3D. A tabela consolida a força da evidência por área, segundo as checklists de cobertura das próprias notas.

| Área | Mais bem sustentado | Mais fraco | Conflitos abertos |
|---|---|---|---|
| Câmera | fixa e remakes; plataforma 3D (Iwata Asks); runner (*Canabalt*) | lock-on de soulslike; precisão 2D e metroidvania; ARPG isométrico; comédia e cozy | FOV e velocidade (Holm × Goodenough × *Gears*); Tsuboyama sobre a câmera fixa; Turner × Kanda sobre alternativas no *RE2*; zoom de estratégia |
| Movimento | sombra de pouso em 3D; traversal (*Titanfall*, *BotW*); competitivo (Riot, Respawn); ruído visível em stealth | i-frames; horror; cozy; power fantasy e playfulness só com [I] | remover × institucionalizar techs de movimento; preferência declarada × sensação vivida |
| Juice | oclusão e feedback dependente de sucesso (Kao 2024, n=1.699); ética regulatória (FTC, ICO, ACM) | destruição; calm e urgency; feedback de dano recebido | "low" × "none" em Kao 2020; Zagal × Deterding sobre dark patterns |
| Roblox | integração com PlayerModule; Avatar Settings; `ApplyImpulse`; URE; política de loot pago | status da CCL; ortográfica; wall run e mantle; destruição; i-frames com SA | CCL released (corte de 30/11) × CCL em beta (doc de 02/12) |

**Nenhuma sensação desta rodada tem garantia de que uma técnica a produz.** Os poucos estudos são de um gênero só (Kao), de fora dos jogos (Thomas e Pemstein), nulos (MacPherson) ou não foram abertos (Holm, Dahl e Kraus). Os testes propostos são, na maioria, [I] das próprias notas: frame congelado, teste de memória, matching de velocidade, A/B entre grupos, medidas comportamentais e telemetria por configuração. Eles valem como protocolo de playtest e não como resultado já medido.
