# 5.2 Câmera: design e algoritmos de câmera de gameplay (agnóstico de engine)

Pesquisa feita em 2026-11-30 e fechada em 2026-12-01. **Legenda, presente em cada link:** **P** = primária (dev falando do próprio trabalho, documentação oficial ou patente); **E** = estudo; **D** = diretriz de acessibilidade (prática recomendada, não é prova experimental); **S** = secundária; **O** = opinião ou análise de praticante. **[I]** = inferência minha. **[C]** = conta ou simulação numérica minha, só da parte matemática (não é dado sobre jogadores). Pseudocódigo e fórmulas sem fonte são originais. Quando um link traz "só abstract", "espelho", "tradução" ou "resumo", foi só isso que abri.

**Regra de portabilidade:** nenhum número daqui é default universal. Cada um vale para a unidade, escala, frame rate e jogo indicados. Notação: ângulos em radianos nas fórmulas, `dt` em segundos, `v` = FOV vertical, `h` = FOV horizontal, `a` = largura/altura.

## Qual é o trabalho da câmera e como escolher o tipo? O que cada tipo custa?

### Takeaway
Escolha a câmera pelas decisões que o jogador precisa tomar (distância, altura, mira, ameaças fora da tela). Ela também define os controles, o espaço das fases, o combate e a animação. A dinâmica em terceira pessoa é a mais difícil: use quando o jogo precisar mesmo mostrar o personagem e deixar explorar em todas as direções.

### Cited Findings
**Função**
- A câmera apresenta o mundo, fornece a referência que converte input em movimento e arbitra pedidos concorrentes de comportamento. O ideal é não chamar atenção. Deve ser prototipada antes de fechar ambiente e arte, porque corrigir depois gera retrabalho. [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)
- Perguntas iniciais: como o personagem se move, o que precisa ser visto, em que espaço, com qual controle, o que fazer se a posição ideal for impossível e se a opção mais dinâmica é mesmo a mais clara. [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)
- O cinema ajuda, mas não basta: o jogo precisa reagir a ações imprevisíveis. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/) [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)
- Direção e emoção são funções legítimas: zoom e caminhos autorais podem antecipar perigo, revelar escala ou criar drama. [Keren, Scroll Back, 2015 — P sobre Mushroom 11; O sobre outros jogos](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers)

**Escolha**
- A distância até o personagem separa três famílias. Câmera fixa distante: remove-se a "quarta parede" ou o teto. Primeira pessoa: distância zero. Terceira pessoa dinâmica: fica no meio e herda os problemas das duas. Para prazos curtos, Nesky recomenda as opções simples. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/) A Vice cita diretamente o mesmo conselho de Nesky: confirma a atribuição, mas não é uma segunda evidência independente. [Vice, com Nesky e Kaerlev — S](https://www.vice.com/en/article/lights-camera-distraction-the-problem-with-virtual-camera-systems)
- Cada vista esconde uma dimensão: primeira pessoa dificulta julgar distância; isométrica, altura; lateral, profundidade. O autor também considera o tempo até a colisão mais fácil de julgar em primeira pessoa. [The Curse of the Camera — O de dev](https://gamedeveloper.com/design/the-curse-of-the-camera) Nesky resume: avaliamos melhor distâncias no plano da tela. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/)
- Terceira pessoa a média distância mostra os pés, o que ajuda a julgar saltos. Se o salto for automatizado, essa exigência diminui. [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)
- Em *Ocarina of Time*, a equipe testou primeira pessoa e preferiu manter Link visível. Isso dificultou câmera e batalhas e levou a soluções como o Z-targeting. [Iwata Asks, Ocarina of Time 3D — P](https://www.nintendo.co.uk/Iwata-Asks/Iwata-Asks-The-Legend-of-Zelda-Ocarina-of-Time-3D/Vol-2-Original-Development-Staff-Part-1/3-Let-s-Go-to-Toei-Kyoto-Studio-Park-/3-Let-s-Go-to-Toei-Kyoto-Studio-Park--231680.html)
- No reboot de *God of War*, a câmera íntima e controlada pelo jogador mudou a base do combate (confirmado na descrição oficial da palestra). [GDC Vault, Sheth 2019 — P, só descrição](https://gdcvault.com/play/1026423/Evolving-Combat-in-God-of) Um resumo automático relata mudanças em posicionamento de inimigos, indicadores, seleção de alvo e deslocamento das animações. [Video Highlight, Sheth 2019 — S, resumo automático](https://videohighlight.com/v/hE5tWF-Ou2k)
- Estudo: 40 pessoas jogaram *Skyrim* por 15 min. A imersão (IEQ) foi maior em primeira pessoa, t(38)=2,57, p=0,014, e a preferência não explicou o efeito principal. Isso **não** mostra superioridade em outros gêneros, sessões longas ou desempenho. [Denisova e Cairns, CHI 2015 — E](https://www-users.york.ac.uk/~pc530/pubs/Denisova_CHI2015.pdf)

**Custos no level design, na animação e na UI**
- Ex-Naughty Dog: em escala realista, o espaço parece pequeno por causa da câmera; portas normais são difíceis em terceira pessoa, e a equipe usou um campo vetorial sutil para guiar o personagem. Outro dev atribui portas e interiores grandes às cápsulas de colisão e à câmera. [GamesRadar, entrevistas com devs — S](https://www.gamesradar.com/why-are-the-doors-so-big-in-video-games-some-developers-explain)
- Exemplo isolado: com um lobo de 1 × 1 × 2 m, um corredor de 5 módulos pareceu apertado e o dev adotou 12, também por grandiosidade e stealth. Os módulos parecem ser metros. **Não é uma proporção para copiar.** [DeLorenzo, métricas de fase, 2019 — P, projeto individual](https://coreydelorenzo.squarespace.com/designblog/2019/6/22/level-design-metrics)
- Split-screen no pipeline da Hazelight: tudo é renderizado duas vezes, e um jogador vê o outro de outros ângulos. Sobram menos truques de câmera para esconder foot sliding ou teleportes. [80 Level, entrevista com a Hazelight — P](https://80.lv/articles/the-making-of-split-fiction-behind-the-scenes-of-character-design-animation)

### Inferences
- **[I] Tabela de escolha e custo:**

| Tipo | Escolha quando | Fase | Combate e mira | Animação e arte | UI | Perde força quando |
|---|---|---|---|---|---|---|
| 1ª pessoa | mira precisa, presença, interação próxima | landmarks; cuidado com ameaças atrás | mira e câmera quase coincidem; consciência lateral menor | mãos e armas próximas; corpo separado para outros jogadores e sombras | retículo, direção do dano | jogo exige ler os pés, o próprio corpo ou um cerco |
| 3ª orbital | corpo, traversal, exploração e melee | folga para pivot e boom; teste cantos, portas e tetos | exige regras para ameaças fora da tela e alvos | corpo inteiro visível de todos os ângulos | indicadores; HUD livre no centro de ação | espaço apertado ou precisão de mira dominante |
| 3ª no ombro | mira com personagem visível | coberturas e cantos dos dois lados | parallax, troca de ombro, informação atrás da cobertura | aim pose/IK, transições e pés coerentes | retículo e aviso de cano bloqueado | melee com ameaças em 360° |
| Lateral | saltos, trajetórias e timing em um plano | controle visual da rota | dois eixos claros, profundidade fraca | silhueta lateral forte | pouco HUD na direção do avanço | profundidade é essencial |
| Top-down | rotas e ameaças em volta | teto removido; planta legível | 360° forte, altura fraca | cabeça/ombros e telegraphs no chão | seleção, área e marcadores | verticalidade domina |
| Isométrica/oblíqua | espaço tático com volume | paredes e alturas geram oclusão | desambiguar altura e célula selecionada | arte sob poucos ângulos, se a vista for fixa | outline, células e alvo em altura | quer mira longa ou interiores sem cutaway |
| Fixa/rail | composição, puzzle, terror ou rota autoral | cada região tem câmera; testar ida e volta | alvo pode sair; cortes afetam controles | ângulo conhecido permite direcionar detalhes | orientação ao mudar de região | exploração livre e combate imprevisível |
| Grupo/split | coop ou versus local | define a separação máxima | equidade entre jogadores vira requisito | escala varia, ou a cena é desenhada mais vezes | HUD por jogador e safe areas | um alvo obrigatório fica pequeno demais |

- **[I] Processo:** (1) liste cada decisão do jogador e o que ele precisa ver **antes** dela; (2) monte greybox com pior velocidade, altura, canto, inimigo e número de jogadores; (3) compare duas câmeras **simples**; (4) só acrescente um comportamento se ele corrigir uma falha observada; (5) documente envelope (folga, distância, pitch, velocidade, alvos) e plano B.
- **[I] Prioridade recomendada:** segurança visual e intenção explícita > informação para agir > alvo secundário > composição > efeito. "Intenção" não permite câmera dentro da parede: preserve a rotação pedida e ajuste a posição.

### Gaps
- Não achei estudo controlado que compare os oito tipos no mesmo jogo, nem fórmula confiável para converter o tipo de câmera em largura de porta ou altura de teto.

## Primeira pessoa: FOV, bob, view model, sway, pouso e conforto

### Takeaway
Defina o eixo do FOV e o comportamento por aspect ratio, separe câmera e cabeça animada e trate movimentos secundários como camadas opcionais. Não existe FOV "sem enjoo": as evidências e diretrizes divergem, e monitor, distância e jogador mudam o resultado.

### Cited Findings
- Deixe a câmera separada da cabeça: uma defasagem **vertical** evita transmitir cada degrau. Ela pode ser orientada independentemente do personagem. [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929) Martel considera prender a câmera ao osso da cabeça uma opção mais realista, com bob e respiração. É uma troca real, não consenso. [Martel, Game AI Pro, cap. 47 — P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)
- O volume do personagem precisa conter a câmera e o near plane. Mesmo assim, objetos que ignoram essa colisão ou têm malha fora do collider podem atravessar a imagem. [Haigh-Hutchinson, trecho de Real-Time Cameras, 2009 — P](https://www.gamedeveloper.com/design/real-time-cameras---navigation-and-occlusion)
- GAG cita cerca de **60° para TV e 90° para monitor**, mas não informa o eixo nem apresenta, na página, um experimento que sustente esses números. Use como prática, não limiar científico. [GAG, FOV padrão — D](https://gameaccessibilityguidelines.com/if-the-game-uses-field-of-view-3d-engine-only-set-an-appropriate-default-for-the-expected-viewing-environment/) GAG também pede ajuste, pois um default não cobre telas e distâncias diferentes. [GAG, FOV ajustável — D](https://gameaccessibilityguidelines.com/if-the-game-uses-field-of-view-3d-engine-only-allow-a-means-for-it-to-be-adjusted/)
- XAG 117 recomenda FOV ajustável. Um exemplo associa FOV **menor** a menos "fishbowl" e enjoo. [XAG 117, Microsoft — D](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) Nesky alerta para FOV **pequeno**, que amplia o movimento na tela, e para mudanças rápidas na mira ou velocidade. [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/) Haigh-Hutchinson (2005) ligava um FOV de cerca de 90° à distorção e ao enjoo por rotação exagerada. O contexto fala da visão horizontal, mas o número não traz eixo explícito; é um alerta antigo, sem experimento no paper. [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929) **Conflito aberto: ofereça ajuste nos dois sentidos.**
- Em uma rotação, FOV baixo cria mais fluxo na tela. Exemplo dos autores: 180°/s equivale a 18 telas/s com 10° horizontais e 3 telas/s com 60°. Na translação, um FOV alto pode aumentar o fluxo óptico. Logo, aumentar o FOV não reduz todo tipo de movimento. [de Vries et al., VIMS 2007 — E](https://www.ieda.ust.hk/dfaculty/so/pdf/Pages89-95-VIMS2007.pdf)
- View model pode ter FOV e escala próprios para reduzir clipping. Na implementação documentada da Unreal, essa geometria é encolhida e deformada e só serve à câmera do dono. Sombra, reflexo e visão dos outros usam uma representação no mundo. É um conceito útil, mas os efeitos colaterais dependem da engine. [Epic, First Person Rendering — P](https://dev.epicgames.com/documentation/en-us/unreal-engine/first-person-rendering)
- GAG e XAG recomendam evitar ou deixar desligar bob, weapon sway, shake, blur e rotação não pedida. GAG inclui **mouse smoothing**. [GAG, comando e câmera — D](https://gameaccessibilityguidelines.com/avoid-or-provide-option-to-disable-any-difference-between-controller-movement-and-camera-movement/) [XAG 117, Microsoft — D](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117)
- Transformação do input e retículo: arma e câmera também podem divergir em primeira pessoa; perto do corpo, a diferença parece maior. [The Curse of the Camera — O de dev](https://gamedeveloper.com/design/the-curse-of-the-camera)

### Inferences
- **[C] Conversão:** `h = 2·atan(a·tan(v/2))` e `v = 2·atan(tan(h/2)/a)`. Não use regra de três com graus.

| Política | 4:3 | 16:10 | 16:9 | 21:9 (=2,333) | 32:9 |
|---|---:|---:|---:|---:|---:|
| Mantém `v=58,7°`; resultado em `h` (Hor+) | 73,7° | 84,0° | 90,0° | 105,4° | 126,9° |
| Mantém `h=90°`; resultado em `v` (Vert− ao alargar) | 73,7° | — | 58,7° | 46,4° | — |

Muitos monitores vendidos como 21:9 não têm exatamente a proporção 2,333; use a resolução real do viewport. Em split-screen, use a proporção **de cada viewport**. Hor+ preserva a altura, mas amplia a informação lateral; em PvP, isso também é decisão de equidade. Em ultrawide, limite o FOV ou adapte HUD e projeção se a distorção nas bordas for inaceitável.
- **[C] FOV externo plano**, com olho centralizado: `hExt=2·atan(larguraFísica/(2·distância))`. Uma tela 16:9 de 27" a 0,6 m ocupa 53,0°; uma de 55" a 2,5 m, 27,4°. Isso descreve geometria e **não** prescreve o FOV da câmera.
- **[I] UI de FOV:** mostre eixo, aspect ratio de referência, valor convertido e prévia. Informe se ADS, sprint, veículos e cutscenes mudam o valor. Separe intensidade do efeito e FOV base. Mudança brusca soma escala e fluxo óptico ao movimento, portanto precisa de transição limitada ou desligamento.
- **[C] FOV do view model:** para imitar `fv` dentro da projeção do mundo `fw` no **mesmo eixo**, escale `x,y` em espaço de câmera por `k=tan(fw/2)/tan(fv/2)` e preserve `z`. A escala uniforme (`x,y,z`) em torno da câmera muda a profundidade sem mudar a projeção. Traçantes, flash e acessórios precisam do mesmo espaço; use o ponto no mundo para simulação e terceiros.
- **[I] Pilha visual:** `controle de yaw/pitch → posição da cabeça estabilizada → recoil de gameplay → efeitos cosméticos`. Bob, sway e respiração devem alterar primeiro o view model. Se deslocarem a vista, preserve o ponto de mira ou faça o tiro seguir o retículo visível. Nunca atrase o input de olhar para suavizar animação.
- **[I] Bob:** guie a fase por distância percorrida ou contatos dos pés e leve a amplitude a zero em parada, ar e mira. Fase só por tempo causa "passos" parado ou fora de sincronia. Opção de câmera e opção de arma separadas. Uma curva periódica pode ficar perto da faixa estudada em outra condição (ver conforto); **não** transforme essa faixa em limiar universal.
- **[I] Pouso:** produza um impulso a partir da velocidade normal de impacto, **antes** de a física zerá-la. Filtre degraus e contatos repetidos, limite o efeito, deixe-o expirar e evite acumulá-lo. Prefira arma, som e corpo; a queda vertical da câmera deve ser opcional. Se prejudicar mira ou visão da próxima plataforma, reduza.
- **[I]** Sway pode ser custo de mira ou só estilo. Se for mecânica, mostre a direção real do tiro e ofereça alternativa acessível; se for cosmético, não desloque o tiro.

### Gaps
- Não achei estudo forte de desktop que isole FOV de view model, sway ou resposta de pouso, nem FOV e desempenho em FPS. Amplitudes, frequências e tempos desses efeitos ficam sem valores recomendados.
- Um fórum de Unreal relata clipping residual em armas longas, mas não abri o relato completo. Não uso isso como prova.

## Terceira pessoa: rig orbital, ombro, enquadramento, recentralização, transições e mira

### Takeaway
Represente a câmera ao redor de um pivot estável, com yaw, pitch, distância e offset separados, e dê um único dono a cada parâmetro. O input manual vence a automação. Para atirar do ombro, encontre o alvo pela câmera e valide o caminho desde o personagem ou cano.

### Cited Findings
**Rig, pitch e distância**
- A câmera tem cerca de sete controles: yaw, pitch, roll, distância, dois offsets na tela e FOV. Guardar esses valores em torno do alvo combina melhor com uma órbita do que guardar a posição absoluta. Resolva conflitos por grau de liberdade, dando prioridade ao jogador. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/)
- Exemplo de rig: a origem controla yaw; o **ombro**, pitch; a **mão** tem altura própria; a câmera fica atrás. A altura da mão muda a posição vertical do personagem quando o pitch muda. Os offsets do exemplo oficial são (0,7; 0,3; −0,5), braço 0,5 e distância 2 em unidades do exemplo, **não defaults para qualquer personagem**. [Cinemachine 3.1, Third Person Follow — P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineThirdPersonFollow.html)
- Olhando para cima, uma câmera baixa tende a bater no chão. Aproxime-a antes; olhando para baixo, ela pode se afastar para mostrar mais chão. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/) Martel usa uma spline vertical que combina ângulo e distância. [Martel, Game AI Pro, cap. 47 — P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf) *Uncharted 3* usa duas: alvo e posição da câmera. [Gregory e McIntosh, The Cameras of Uncharted 3, 2011 — P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf)
- Distância e FOV mudam juntos o tamanho na tela. Derive ambos do pitch e combine modificadores para evitar "respiração" de escala. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/)
- Desacelere antes do limite de pitch, em vez de parar de repente. Perto de ±90°, Euler gera ambiguidade. [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/) Em *God of War*, a solução habitual foi manter uma pequena inclinação e, em casos raros, usar outro eixo de referência. [Wilkins, câmera dinâmica de God of War — P, espelho](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970)
- Para regra dos terços, desloque o frame sem girar a câmera sobre si. Em *Journey*, o personagem deslocado atrapalhou a direção no stick, então esse offset só aparecia parado. Contraexemplo: cavalgar em *Shadow of the Colossus*, onde o stick tem outra função. [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/)

**Recentralização e modos**
- Siga a velocidade **efetiva**, não só o stick: correr contra uma parede não deve mostrar a parede. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/) Depois do input manual, aguarde antes de assistir e prefira começar quando o personagem se move. Desative dicas já cumpridas para não impedir exploração. [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/)
- O recenter documentado separa **espera após input** e **duração**. [Cinemachine 3.1, Orbital Follow — P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineOrbitalFollow.html) XAG pede opção de desativar a câmera automática e cita ajuste de atraso e velocidade em *Sea of Thieves*. [XAG 117, Microsoft — D](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117)
- Para *Uncharted 3*, a câmera gira sozinha na travessia, mas **nunca no combate**, para não prejudicar a mira. [Gregory e McIntosh, The Cameras of Uncharted 3, 2011 — P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf) Já *God of War* (2018) usa assistência de strafe e reorientação em ataques, segundo resumo. [Video Highlight, Sheth 2019 — S, resumo automático](https://videohighlight.com/v/hE5tWF-Ou2k) A diferença vem da tarefa: mira manual e melee com alvo têm necessidades diferentes.
- Na subida e na borda, sondas à frente do personagem permitem ajustar o pitch. A normal sob os pés é ruidosa. Na borda, a câmera sobe e inclina antes da queda. No ar, a informação muda: *Journey* primeiro mostra o destino e depois o pouso. Saltos curtos não precisam dessa mudança. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/) [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/)
- Um protótipo da Daedalic, cujos requisitos se baseiam **na palestra de Nesky** (portanto, não é confirmação independente dela), usa modificadores com cooldown após input, volumes de área, curva por pitch e câmera de combate mais distante com mais depth of field. Eles alteram um conjunto comum de propriedades, em vez de mover o resultado uns dos outros. [Pruehs/Daedalic, Six ingredients, 2018 — P, protótipo](https://www.unrealengine.com/tech-blog/six-ingredients-for-a-dynamic-third-person-camera)
- *Uncharted 3* tinha **31 tipos de câmera**. A de acompanhamento ocupava mais de 50% do tempo e era a mais difícil. Blends usavam uma pilha, e o gerente escolhia por prioridade. [Gregory e McIntosh, The Cameras of Uncharted 3, 2011 — P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf)

**Corte, blend e referência do input**
- Faça o blend de orientação, alvo no mundo e alvo no espaço da câmera, não só de posições finais. Isso evita atravessar o herói. [Wilkins, câmera dinâmica de God of War — P, espelho](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970) Martel sugere interpolar posição, rotação e FOV nos casos comuns, usa o menor tempo entre entrada e saída e copia o estado anterior ao ativar outra câmera. [Martel, Game AI Pro, cap. 47 — P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf) Os métodos divergem; a trajetória precisa ser testada.
- Martel considera corte em vez de blend quando a orientação difere em **mais de 90°**. [Martel, Game AI Pro, cap. 47 — P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf) Nesky usa a regra cinematográfica de **30°** para cortes pequenos demais e prefere cortar a fazer um movimento rápido sem controle. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/) [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/) Um número evita cortes sutis, o outro evita blends longos; não são o mesmo limiar.
- Nunca inverta de repente a referência do input. Interpole ou mantenha a anterior até o jogador reorientar o personagem ou por certo tempo. [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929) Martel mantém a matriz antiga **enquanto o stick está pressionado** após um corte, evitando ping-pong entre volumes. Em blends contínuos, seus jogadores se adaptavam. [Martel, Game AI Pro, cap. 47 — P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)
- Para mirar, *Uncharted 3* resolve colisão **sem mudar o ângulo** e preserva o centro da tela no blend. [Gregory e McIntosh, The Cameras of Uncharted 3, 2011 — P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf)

**Parallax entre câmera e arma**
- Com mira no centro, a diferença angular entre personagem e câmera cresce quando o alvo está perto. Aim IK melhora a pose. [Martel, Game AI Pro, cap. 47 — P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)
- Se a arma dispara paralela à câmera, erra pela distância entre as origens. A abordagem comum é convergir no ponto visto pela câmera. Se algo bloqueia só o personagem, o ponto realmente atingido será outro. [Cinemachine 3.1, Third Person Aim — P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineThirdPersonAim.html)
- *Monday Night Combat* combina três testes: **mão → cano** (cano dentro da parede), **câmera → mundo** (alvo desejado) e **cano → alvo** (obstáculo). Mover o retículo para o impacto real confundiu os jogadores. [Forrest Smith, Monday Night Combat, 2011 — P](https://www.forrestthewoods.com/blog/adventures_with_guns_in_a_third_person_shooter/)
- Naquele jogo, o teste cano → alvo foi limitado a cerca de **7 m**, ajustados por teste. Isso evitava bloqueios injustos no fim, mas geometria baixa ou tiros de cima ainda falhavam. Um efeito visual podia atravessar uma quina sem incomodar. **Não copie os 7 m nem aplique isso às cegas a jogos competitivos.** [Forrest Smith, Monday Night Combat, 2011 — P](https://www.forrestthewoods.com/blog/adventures_with_guns_in_a_third_person_shooter/)

### Inferences
- **[I] Posição orbital:** com base ortonormal `(R,U,F)` da câmera, `cam = pivot + R·ombro + U·altura − F·distância`. Nessa versão, todos os offsets giram com a câmera. Para offset só em yaw ou pivô de pitch separado, calcule a hierarquia explicitamente. Use uma âncora estável, não um osso ruidoso da cabeça. Teste também o caminho **personagem → ombro**: o próprio pivot pode estar na parede.
- **[C] Escala:** perto do eixo óptico, `altura na tela ∝ alturaReal/(distância·tan(v/2))`. Para manter o tamanho durante dolly e zoom, conserve `distância·tan(v/2)`. O fundo ainda muda (dolly zoom), então isso não garante conforto.
- **[I] Rotação com prioridade:**

```text
se houver input de olhar:
    aplicar delta de mouse ou velocidade de stick × dt
    cancelar ou reduzir assistência em conflito; reiniciar espera
senão se assistência permitida e espera terminou e personagem anda:
    objetivo = direção EFETIVA, descartando velocidade pequena ou ruidosa
    mover yaw ao objetivo pelo menor arco, com limite de velocidade e aceleração
limitar pitch com desaceleração, sem inverter ou descartar a entrada oposta
```

Delta de mouse já é deslocamento no quadro: **não multiplique de novo por `dt`**. Stick representa velocidade, então multiplique. Se andar para trás significa ir em direção à câmera, um yaw automático muda a referência do movimento e pode gerar círculos: reduza ou bloqueie o recenter nessa direção.
- **[I] Sprint:** reserve tela na direção **efetiva**, depois teste uma pequena mudança de distância ou FOV. Entrada e saída precisam de histerese. Não afaste em corredor, quando os inimigos ficam pequenos demais ou se o FOV causar desconforto.
- **[I] Combate:** priorize o atacante que exige resposta, o personagem e o chão próximo; só depois o resto do grupo. Antes de mover a câmera, veja se áudio, indicador ou coordenação da IA resolvem. Separe exploração, melee livre, lock-on e ADS, com dono e saída para cada um.
- **[I] Espaço estreito:** reduza o offset do ombro e a distância, teste o outro ombro com histerese e ajuste altura/pitch. Se o corpo tapar a visão, use fade parcial ou uma câmera autoral. Trocar de lado sozinho muda mira e informação na cobertura: bloqueie durante ADS ou peça input, salvo numa emergência bem sinalizada.
- **[C] Erro de convergência:** para câmera e cano em eixos quase paralelos, offset lateral `s` e convergência na profundidade `D`, o erro no plano `d` é `s·|1−d/D|`. Com `s=0,5 m` e `D=50 m`, o erro é 0,40 m a 10 m e 0,45 m a 5 m. Com `D=10 m`, ele cai para 0,25 m a 5 m. Mirar sempre num ponto distante fixo não elimina o parallax.
- **[I] Resolver a mira** (filtros e máscaras dependem das regras):

```text
C,F = câmera final usada no quadro; M = cano; H = mão ou ponto seguro
início = C + F × max(0, dot(PontoDoPersonagem − C, F))   // ignora objetos atrás do personagem
desejado = primeiro impacto de início ao longo de F, ou C + F×alcance
se H→M bloqueado: aplicar política de cano bloqueado; mostrar aviso
senão se desejado não estiver na frente e num cone válido do cano:
    não virar a arma para trás; usar regra próxima (bloquear, elevar a arma ou ajustar a pose)
senão: testar M→desejado; tratar obstáculo segundo as regras do jogo
```

Esse plano inicial reduz acertos em objetos atrás do personagem, mas pode pular algo próximo em ângulos extremos. Confirme com testes de proximidade. Projétil lento tem trajetória própria: use simulação, colisão ao longo dela e convergência compatível, não só uma linha. Arma penetrante ou dispersão precisa de regra explícita. Em rede, a autoridade valida origem, direção, timing e obstrução; **não aceita apenas o impacto do cliente**.
- **[I]** Se `M→alvo` acerta cobertura, mostre um marcador **secundário** no bloqueio e mantenha o retículo principal estável. Esconder a obstrução faz o jogador parecer errar um alvo visível.

### Gaps
- Não achei valores comparáveis entre jogos para distância, ombro, pitch, espera de recenter, sprint ou duração de blend. Precisam de tuning na escala do projeto.
- O tiro com parallax em rede e câmeras muito próximas exige validação de combate e networking. A fonte de 2011 não cobre esse problema por completo.

## Lateral, top-down, isométrica, fixa e multiplayer local

### Takeaway
Primeiro defina quando a câmera **não** precisa se mover. Só depois combine look-ahead, regiões e zoom. Em multiplayer local, a regra para jogadores separados faz parte do design, não só da câmera.

### Cited Findings
**Lateral: repertório e limites.** A taxonomia abaixo é de Itay Keren. As leituras dos jogos são análises dele; só o sistema de *Mushroom 11* é relato do próprio dev. [Keren, Scroll Back, 2015 — P sobre Mushroom 11; O sobre outros jogos](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers)

| Técnica | Benefício | Limite ou condição |
|---|---|---|
| Position lock | previsível; espaço igual nos dois lados | repassa saltos e ruído; mostra menos à frente se centralizada |
| Camera window / dead zone | reduz movimento e pode conter um salto | alvo fica preso perto da borda; entrada em movimento pode dar tranco |
| Edge clamp | não mostra o lado de fora da fase | alvo sai da posição normal e perde look-ahead |
| Position snapping | recentraliza lentamente a janela | conflita com o input se começar cedo ou forte demais |
| Platform snapping | ignora o salto e ajusta ao **pousar** | não basta com voo, queda longa, jetpack ou sem pouso |
| Lerp | reduz movimentos bruscos | personagem rápido ou grande pode chegar à borda |
| Física com velocidade | acelera e desacelera suavemente | reage menos e pode passar do ponto, conforme o ajuste |
| Push/pull zone | acelera a câmera antes ou após a borda | define quanto o personagem pode escapar |
| Static forward focus | mais espaço na direção principal | revela pouco ao voltar |
| Dual forward focus | dois lados, com troca por limiar | sem histerese, treme ao virar |
| Projected focus | antecipa pela velocidade | salto e pouso extrapolam mal; amplifica ruído |
| Target focus | usa direção, stick ou ponteiro | pode mover demais quando o alvo oscila |
| Região + jogador | mostra o puzzle e ainda responde ao jogador | regiões ambíguas disputam a câmera |
| Cue/attractor | peso aumenta perto de um elemento | precisa de filtro e saída; pode roubar a atenção |
| Path/rail | antecipa, revela e controla a composição | ida, volta e exploração precisam funcionar |
| Média + zoom | mantém o grupo no frame | pode diminuir personagens demais ou favorecer um jogador |

- Exemplos, **não defaults**: foco cerca de 25% à frente em *Defender*; limiar deslocado cerca de 25% do centro em *Super Mario Bros.*; e troca a cerca de 2× a velocidade do jogador em *Bonanza Bros.* A janela de *Rastan* acompanha a altura do salto; a de *Sonic* usa largura e altura diferentes. [Keren, Scroll Back, 2015 — P sobre Mushroom 11; O sobre outros jogos](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers)
- *Mushroom 11* tem dezenas de regiões por fase, cada uma com caminho e zoom. Há regiões **média** (várias peças) e de **progresso** (a peça mais avançada). O smoothing depende da velocidade: preciso e mais brusco ao correr, suave em ajustes pequenos. Como não há salto, a projeção funciona melhor. [Keren, Scroll Back, 2015 — P sobre Mushroom 11; O sobre outros jogos](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers)
- No exemplo de *Vessel*, um pequeno movimento pelo jogador dá sensação de controle mesmo numa região e prepara a transição. [Keren, Scroll Back, 2015 — P sobre Mushroom 11; O sobre outros jogos](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers)
- Para pixel art, *Hyper Light Drifter* renderiza na grade do jogo e move a imagem final pelo restante em pixels da tela. [Keren, Scroll Back, 2015 — P sobre Mushroom 11; O sobre outros jogos](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers) Só arredondar a câmera pode voltar a causar passos e shimmer.
- Look-ahead de documentação oficial amplifica ruído; mais smoothing reduz jitter, mas atrasa a previsão. É possível ignorar o eixo vertical. [Cinemachine 3.1, Position Composer — P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachinePositionComposer.html)

**Top-down, isométrica e fixa**
- Oclusão em jogos táticos esconde informação essencial. A experiência de *Hellenica* agrupa tiles para esconder **só** a geometria que cobre personagens ou tiles interativos; o custo cresce com o número de grupos. É um experimento inicial do dev, sem medição. [Dragonloft, Hellenica, 2014 — P, experimento inicial](https://thedragonloft.blogspot.com/2014/04/an-experiment-in-dealing-with-occlusion.html)
- Opções em comparação de dev: parede transparente, outline ou câmera fixa com paredes inclinadas. Um cutout circular que removia pixels por completo falhou no protótipo: sem a parede, ficou difícil entender onde ela estava. [Devlog Slippery time evades me — P sobre o protótipo; O sobre outros jogos](https://gamedeveloper.com/design/slippery-time-evades-me)
- Outline revela a unidade, mas nem sempre distância, altura ou espaço andável. Na vista isométrica, diferenças de altura dificultam mira; auto-targeting ou jogo quase plano são alternativas. Aumentar a distância também aumenta as oclusões. [The Curse of the Camera — O de dev](https://gamedeveloper.com/design/the-curse-of-the-camera)
- Para um rail, projete a posição do jogador em uma curva ou mapeie um volume para 0–1. Esse valor pode controlar posição e rotação. [Martel, Game AI Pro, cap. 47 — P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf) *God of War III* mapeia o ponto mais próximo de uma NURBS para o tempo de animação; parâmetros da câmera também podem ser animados. [Wilkins, câmera dinâmica de God of War — P, espelho](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970)
- A curva pode ser um trilho exato ou um objetivo ("cenoura") com folga. Um limite rígido pode causar trancos; amortecimento ajuda. [Haigh-Hutchinson, trecho de Real-Time Cameras, 2009 — P](https://www.gamedeveloper.com/design/real-time-cameras---navigation-and-occlusion)

**Grupo e tela dividida**
- Outras políticas: ninguém sai da tela, sair é permitido, quem sai morre, teleporte, um jogador arrasta o outro, zoom ou split. Eiserloh defende que só split preserva totalmente o gameplay, mas ele reduz a área visível para 50% ou 25%. [Eiserloh, GDC 2016, slides — P da palestra; O de praticante](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Eiserloh_Squirrel_JuicingYourCameras.pdf)
- Média simples muda de repente após morte, spawn ou teleporte. Alternativas são pesos que entram aos poucos, janela compartilhada ou um líder. Priorizar um jogador também vira regra do jogo. [Keren, Scroll Back, 2015 — P sobre Mushroom 11; O sobre outros jogos](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers)
- No Voronoi dinâmico, os jogadores dividem a tela conforme suas posições. Entre uma distância interna e outra externa, as vistas convergem aos poucos; sem isso há pop. Três ou quatro jogadores são viáveis, mas mais difíceis. [Eiserloh, GDC 2016, slides — P da palestra; O de praticante](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Eiserloh_Squirrel_JuicingYourCameras.pdf)
- Ajuste de grupo pode usar **posição ou rotação** e **dolly, zoom ou ambos**, com limites de distância e FOV. [Cinemachine 3.1, Group Framing — P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineGroupFraming.html)

### Inferences
- **[I] Dead zone em um eixo:** com erro `e=posiçãoNaTela−posiçãoDesejada` e meia-largura `z`, use `fora = sinal(e)·max(abs(e)−z,0)`. A câmera só corrige `fora`. Reduza a inclinação perto da borda para evitar tranco; um hard limit independente evita perder o alvo. Meça após mudar FOV, resolução e barras pretas.
- **[I] Look-ahead:** prefira direção **intencional**, com magnitude saturada: `lookAhead = direção·Lmax·clamp(velocidade/Vref,0,1)`. Use entrada e saída com limites diferentes. Quando a direção inverter, escolha uma regra testada: segurar, centralizar e então avançar, ou mudar rapidamente para mostrar o perigo.
- **[I] Platform snapping:** `referênciaY` muda ao pousar ou sair da janela vertical. Se cair abaixo do limite, siga já; não espere pousar. Para elevadores, use a velocidade da plataforma. Degraus e coyote time exigem chão estabilizado para não alternar o modo.
- **[I] Regiões:** use entrada e saída separadas, prioridade explícita e desempate estável. O blend deve preservar a velocidade ao trocar objetivos. Se regiões se sobrepõem, use seleção ou pesos normalizados, **não os dois sem regra**. Salve e restaure após respawn, streaming ou troca de fase.
- **[I] Clamp da fase, vista ortográfica alinhada:** com meia-largura visível `w=meiaAltura·a`, `x=clamp(x,min+w,max−w)`. Se a região for menor que a tela, **centralize**. Se a perspectiva ou a câmera girar, calcule a área real do frustum no plano de gameplay.
- **[C] Vista oblíqua ortográfica:** com pitch `p` abaixo do horizonte, distâncias no chão na direção da tela são multiplicadas por `sin(p)` e alturas por `cos(p)`. Vista de cima favorece chão; mais rasa, altura. Isométrica verdadeira tem `p=atan(1/√2)≈35,264°`; a proporção de chão 2:1 a 45° de yaw usa 30° e é **dimétrica**. Em perspectiva, a escala muda com a profundidade.
- **[I] Top-down/RTS:** use zoom ao cursor só se isso ajudar a tarefa, guardando o ponto de chão sob ele antes e depois. Pan precisa de limite da fase e velocidade compatível com o zoom. Dê alternativa a edge scroll e opção de desligar. Salve posições. Seleção e mira precisam definir andar, altura e objeto oculto, pois a tela não mostra profundidade sozinha.
- **[I] Câmera fixa:** teste a entrada por todos os lados. Antes do corte, mostre a saída e um landmark comum; depois, preserve a referência do input. Volumes sobrepostos precisam de histerese para o jogador não entrar em ping-pong.
- **[I] Pixel art:** escolha **uma** grade para sprites, tiles e câmera ou um render virtual com deslocamento subpixel da imagem final. Arredondar só a saída, nunca o estado simulado. Veja movimento lento, escala não inteira e parallax em várias resoluções.
- **[I] Zoom mínimo legível:** converta o tamanho do personagem, telegraph e plataforma para pixels no **menor viewport**. Se não couber antes desse limite, separe os jogadores ou reprojete a fase. Em competição, teste quem controla zoom, centro e borda.

### Gaps
- Faltam fontes primárias fortes sobre câmera de RTS/ARPG, edge scroll, zoom ao cursor e navegação por andares. Essas recomendações são inferência.
- Não achei estudo que compare shared-screen, Voronoi e split fixo em desempenho, justiça ou conforto. Um dev num fórum preferiu split fixo, mas não abri o relato e não o uso.

## Colisão e oclusão

### Takeaway
Trate **colisão** (a câmera cabe?) e **oclusão** (o jogador vê?) como problemas diferentes. Um volume impede clipping; sondas antecipam e fades preservam a visão. Em obstáculos relevantes, segurança é imediata e o retorno é suave, mas suavizar **depois** da colisão exige nova verificação.

### Cited Findings
**Detecção**
- Um raio é simples, mas passa por frestas. Vários raios, volume e collision mesh de câmera reduzem o problema. Use também histórico, filtragem por material e testes distribuídos ao longo dos quadros, se a latência permitir. [Haigh-Hutchinson, trecho de Real-Time Cameras, 2009 — P](https://www.gamedeveloper.com/design/real-time-cameras---navigation-and-occlusion)
- O raio da esfera deve ser pouco maior que a distância do near plane e, idealmente, cobrir **seus quatro cantos**. Um cilindro pode bastar quando não há risco com piso ou teto. Geometria visível fora da física ainda vaza. [Haigh-Hutchinson, trecho de Real-Time Cameras, 2009 — P](https://www.gamedeveloper.com/design/real-time-cameras---navigation-and-occlusion)
- Martel usou flags separadas: câmera pode ignorar um poste e folhagem pode causar oclusão sem bloquear a câmera. Ele deu volume à câmera, mas depois avaliou que **aumentar o near clip** teria sido mais simples **naquele jogo**. Isso contradiz em parte a solução por volume. [Martel, Game AI Pro, cap. 47 — P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf) Aumentar o near pode recortar mãos, rosto ou objetos próximos.
- *Uncharted 3* usa **dois leques de sphere casts**, horizontal e vertical, e reposiciona ou reorienta a câmera para onde há espaço. [Gregory e McIntosh, The Cameras of Uncharted 3, 2011 — P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf) Os *colliders* de Haigh-Hutchinson ficam em volta da câmera, limitados pelo ambiente, e influenciam o objetivo segundo distância, posição e velocidade. [Haigh-Hutchinson, trecho de Real-Time Cameras, 2009 — P](https://www.gamedeveloper.com/design/real-time-cameras---navigation-and-occlusion)
- *Whiskers* detectam obstáculos antes que cubram o personagem e giram a órbita aos poucos. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/) A Daedalic configura alcance, intervalo angular e velocidade. Cada obstáculo responde por **aproximar** ou **contornar**, não pelos dois. [Pruehs/Daedalic, Six ingredients, 2018 — P, protótipo](https://www.unrealengine.com/tech-blog/six-ingredients-for-a-dynamic-third-person-camera)

**Resposta**
- Se o jogador gira **para** o obstáculo, Nesky mantém o input e aproxima a câmera antes do contato. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/) Martel faz o mesmo ao colidir. Na navegação automática, gira na direção da normal se isso aproximar a distância ideal. [Martel, Game AI Pro, cap. 47 — P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)
- Martel deixa o jogador causar oclusão e não a corrige nesse caso. [Martel, Game AI Pro, cap. 47 — P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf) Haigh-Hutchinson diz que a manipulação não deve permitir ocultar o personagem. [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929) A resposta depende da escolha entre autonomia e leitura garantida.
- Colunas finas podem passar por um instante na frente do personagem. Evite desviar por elas, mas **não** deixe a câmera intersectá-las. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/) Um tempo mínimo de oclusão filtra passagens curtas; um tempo de permanência reduz movimento entre vários obstáculos. A documentação separa amortecimento ao entrar e ao voltar. [Cinemachine 3.1, Deoccluder — P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineDeoccluder.html)
- Colinas pedem movimento vertical, não desvio lateral; classifique pela normal. Parede atrás da câmera pede sonda para trás e aproximação, porque ir para os lados pode não ajudar. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/)
- A posição corrigida oscila. *Uncharted 3* usa mola crítica após a colisão, mais firme em combate. [Gregory e McIntosh, The Cameras of Uncharted 3, 2011 — P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf) Como colisão era resolvida por câmera, um **blend entre câmeras válidas podia intersectar geometria**; os devs propunham uma verificação final. Shake era aplicado após a colisão e, se grande, podia reabrir o problema. [Gregory e McIntosh, The Cameras of Uncharted 3, 2011 — P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf)
- *God of War* clássico não usava colisão de câmera, por causa dos trancos. Dependia de câmeras autorais e, em animações de risco, usava a posição segura da câmera ambiental, girava ao alvo e ajustava o FOV. [Wilkins, câmera dinâmica de God of War — P, espelho](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970) Isso não vale diretamente para uma câmera livre.
- Um dev critica aproximar a câmera por distrair, tapar a visão e ainda errar obstáculos; prefere distância fixa e outlines. [The Curse of the Camera — O de dev](https://gamedeveloper.com/design/the-curse-of-the-camera) *A Hat in Time* combina fade e silhueta. [Vice, com Nesky e Kaerlev — S](https://www.vice.com/en/article/lights-camera-distraction-the-problem-with-virtual-camera-systems) Nenhuma fonte prova uma solução universal.
- Geometria pode ficar transparente ou ser removida perto da câmera. [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929) Se a câmera atravessa algo que cobre toda a imagem (exemplo: cascata de areia), Nesky usa corte. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/)
- Campos e atratores ajudam em portas, mas forças opostas oscilam em corredores. Só aplique quando a direção fizer sentido; molas suaves evitam restrições bruscas. Uma porta que fecha pode separar câmera e jogador e exige fail-safe. [Haigh-Hutchinson, trecho de Real-Time Cameras, 2009 — P](https://www.gamedeveloper.com/design/real-time-cameras---navigation-and-occlusion)
- Um método de pesquisa com GPU prevê oclusões de um ou mais alvos no Toric Space e move a câmera usando um mapa temporal. É alternativa avançada, não requisito. [Burg, Lino e Christie, 2020 — E, só abstract](https://diglib.eg.org/handle/10.1111/cgf13949)

### Inferences
- **[C] Raio até o canto do near plane**, com frustum simétrico: `r = n·sqrt(1 + tan²(v/2)·(1+a²))`, mais uma margem validada. Em 16:9, o resultado é **1,522n** com `v=58,7°` e **2,272n** com `v=90°`. Recalcule em ADS, sprint, split-screen e projeções diferentes. A esfera é conservadora e pode aproximar a câmera demais; uma box orientada ou pontos extras podem servir melhor.
- **[I] Algoritmo mínimo:**

```text
ideal = calcularRig()
pivot = moverPivotComVolume(pontoSeguroDoPersonagem, pivotDesejado)
se não houver pivot seguro: usar plano B (ponto seguro, câmera autoral, fade ou corte)

direção, comprimento = direção e tamanho de ideal − pivot
// direção nula e início sobreposto têm tratamento próprio
L = sweep(pivot, direção, raio, comprimento, máscaraColisão)
L = consultar sobreposição no resultado; reduzir ou usar plano B se ainda sobrepõe

se L < atual: atual = L; tempoLivre = 0             // segurança
senão:
    tempoLivre += dt
    se tempoLivre ≥ espera: atual = aproximar(atual, L, taxaRetorno, dt)
candidata = pivot + direção × min(atual, L)

// Após TODO smoothing, blend e efeito que muda posição ou projeção:
final = validarCaminhoEVolume(pivot, candidata, câmeraAnterior)
se final ainda for inválida: plano B; nunca aceitar em silêncio
```

Essa é a defesa contra parede. Aproximar em um único quadro causa pulo, então **reduza o objetivo antes do contato** com leques, whiskers ou predição de movimento. Se o limite rígido ainda atuar, segurança vence. Use uma margem por superfície; compensar com `epsilon` grande produz pulsação. Sweep começando dentro de uma parede pode retornar um resultado diferente em cada engine. Faça teste de sobreposição.
- **[I] Occlusion score:** teste cabeça, tronco, pés ou **silhueta relevante**. Combine porcentagem visível, duração, importância e conteúdo: personagem, mira, atacante, plataforma. Só o centro não basta. Corrija rotação proativa somente sem input contrário.
- **[I] Whiskers:** use pesos que caem com o ângulo e o tempo estimado até a oclusão, limite a velocidade de yaw e mantenha histerese no **lado escolhido**. Se os dois lados estiverem bloqueados, aproxime ou use fade em vez de alternar. Salte ou distribua sondas baratas ao longo do tempo, **nunca** a verificação rígida.
- **[I] Objetos finos e frestas:** raio único causa on/off. Use área no frame, quantidade de amostras bloqueadas e permanência. Para objetos pequenos que podem entrar no near plane, use fade individual ou collider dedicado; "thin → ignorar" não garante segurança. Em grades ou folhagem, agrupe objetos para não fazer centenas de fades.
- **[I] Fade/cutaway:** histerese por objeto, transição contínua e volta suave. Preserve contato com o chão, paredes úteis e interação. Dither pode cintilar e transparência pode ter problemas de ordenação. Nunca esconda cobertura se isso enganar o jogador sobre colisão. Em PvP, fade e outline podem revelar posições, então filtre no servidor quando houver informação secreta.
- **[I] Inimigos, aliados e dinâmica:** câmera batendo em cada personagem causa vibração. Normalmente, use fade ou espaço pessoal para pequenos e collider simplificado para grandes. Plataformas e portas móveis exigem colisão no estado exibido. Se a porta fechar, volte ao lado do jogador; teleporte e streaming exigem reposicionamento validado e reset do histórico.

### Gaps
- Raio, número de raios/sondas, taxa de retorno, tempo de oclusão e custo não têm defaults universais nas fontes.
- Não achei comparação controlada de pull-in, fade e whiskers entre jogadores. Também não achei garantia universal de API para sweeps já sobrepostos ou rápidos: teste na engine.

## Enquadramento, composição, pontos de interesse e controle do jogador

### Takeaway
Separe alvo obrigatório, alvo secundário e "seria bom mostrar". Corrija primeiro na tela, com limites e pesos estáveis. Só tire o controle quando o ganho for claro e sempre devolva com a referência de input preservada.

### Cited Findings
- Mostre também chão próximo, destino e pontos de referência, não só o personagem. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/) Em movimento, centralizar sempre o personagem desperdiça espaço útil. [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)
- **Dead zone**: alvo se move sem a câmera reagir. **Soft zone**: câmera volta ao dead zone com damping. **Hard limits**: alvo não pode sair. O composer de rotação **só gira**; o de posição **só move**. As páginas oficiais se contradizem sobre as bordas da tela (±0,5 ou ±1). Confirme a convenção na versão usada. [Cinemachine 3.1, Rotation Composer — P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineRotationComposer.html) [Cinemachine 3.1, Position Composer — P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachinePositionComposer.html)
- Martel usa um *sweet spot*, que desativa e recentraliza ao girar a câmera. Em combate, ordena os `n` inimigos mais próximos e faz o menor ajuste para cada um; termina pelo personagem para garantir sua visibilidade. [Martel, Game AI Pro, cap. 47 — P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf)
- *God of War* primeiro usou médias ponderadas. A média perde o tamanho e a separação do grupo e não garante o herói no frame. A versão seguinte trata alvos como **esferas**, faz ajustes mínimos da menor para a maior prioridade e depois afasta ou aproxima a câmera. [Wilkins, câmera dinâmica de God of War — P, espelho](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970)
- Para evitar pop, um alvo novo entra a partir do alvo mais importante, interpolando posição **e tamanho**. Um alvo que passa atrás da câmera pode alternar entre +180° e −180°; limitar sua posição lógica à frente resolveu. [Wilkins, câmera dinâmica de God of War — P, espelho](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970)
- Ossos animados vibram: a solução foi zona livre interna, correção progressiva e limite externo sem atraso. O herói usa ponto da cápsula, cerca de **1,5 m acima da base em um volume de 2,25 m**, sem filtro extra porque a lógica do jogador já filtra. São medidas **desse jogo**. [Wilkins, câmera dinâmica de God of War — P, espelho](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970)
- Restrições podem se opor, oscilar e gerar feedback. Afrouxar restrições rígidas resolveu casos: passar de **0° para 5°** às vezes mudou o resultado no jogo de Wilkins. Distâncias com smoothing em cascata também podem oscilar. [Wilkins, câmera dinâmica de God of War — P, espelho](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970)
- Pontos **obrigatórios** ficam visíveis; secundários, se possível; pontos de interesse influenciam aos poucos. Eiserloh usa `peso = proximidade × importância`, com proximidade suavizada entre dois raios. [Eiserloh, GDC 2016, slides — P da palestra; O de praticante](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Eiserloh_Squirrel_JuicingYourCameras.pdf)
- Para algo **próximo**, deslocar a câmera costuma desorientar menos; para algo **distante**, mover quase não muda a posição na tela, então gire. Se o personagem cobrir o alvo, desloque-o ou incline um pouco a câmera. [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/)
- Câmera totalmente procedural não sabe o que importa no design. Dicas autorais funcionam melhor em lugares apertados. [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/) A prioridade de *Uncharted 3* era comuns < designer < especiais (mira, morte). Os pedidos do designer persistem e podem ser desativados. [Gregory e McIntosh, The Cameras of Uncharted 3, 2011 — P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf)
- Dar e depois tirar o controle frustra. Uma dica não pode começar assim que o jogador solta o stick nem bloquear exploração repetida. [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/) Se for tirar o controle, mostre logo o que importa. [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/) Grandes rotações automáticas precisam de limite e, após um corte, de tempo para entender a nova vista. [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)
- Com rail, cutscene, corte ou fim de animação, preserve informação espacial e o frame de controle. Cortar também pode quebrar o senso de direção, mesmo que o input se recupere. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/)
- Toric Space: dois ou três alvos podem ter solução exata; com mais de três, em geral não há, então priorize dois e reduza o erro dos demais. A página confirma isso, mas não abri o paper completo. [Lino, Toric Space — P, página do autor](https://sites.google.com/site/christophelino/research/toric-space) O survey de controle automático organiza cálculo de vista, movimento, restrições, otimização e oclusão. Só li o abstract. [Christie et al., 2008 — S, survey, só abstract via OpenAlex](https://api.openalex.org/works/doi:10.1111/j.1467-8659.2008.01181.x)
- Nesky alerta contra um algoritmo opaco que tenta otimizar tudo: dificulta prever e iterar. [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/) Isso não invalida restrições e otimização; exige resultado explicável, pesos visíveis e fallback.

### Inferences
- **[I] Modelo de decisão:**

```text
obrigatórios: personagem, chão necessário, alvo de uma ação crítica
secundários: atacante atual, objetivo, segundo jogador
opcionais: paisagem, loot, pista narrativa

objetivo = baseDoModo
para secundários e opcionais válidos: influência com peso suave e limite total
limitar mudança de objetivo e aplicar primeiro o menor reenquadramento útil
aplicar obrigatórios por último; se impossível, usar fallback comunicado
```

- **[C] Encaixar uma esfera:** para centro `(x,z)` no espaço da câmera, raio `r` e meia-abertura útil `t`, é preciso `z ≥ (abs(x)+r/cos(t))/tan(t)`. Para recuar em linha reta e encaixar vários alvos, calcule `recuo=max((abs(x_i)+r_i/cos(t))/tan(t)−z_i)` em cada eixo; use zero se tudo couber e o maior valor. Se a **safe area** for assimétrica, use a tangente de cada lado. Assume base fixa, recuo no eixo óptico e toda a esfera à frente do near. Confira após girar, deslocar ou colidir.
- **[I] Ordem de correção:** offset pequeno → recuo permitido → FOV permitido → rotação assistida → alternativa. Mude a ordem se a paisagem está distante (gire) ou em ADS (posição do centro é prioridade). Ao atingir um limite, **não** faça dolly e zoom disputarem.
- **[I] Conflito de smoothing:** cada camada e parâmetro deve ter um dono. `SmoothPosition → CompositionDamping → CollisionDamping` acumula atraso e pode desfazer a validação. Mostre alvo bruto, objetivo, saída filtrada, colisão e câmera final.
- **[I] Takeover:** faça só se (a) há informação nova e necessária, (b) o jogador está seguro ou o tempo parou de forma justa, (c) som, luz ou composição não resolvem e (d) há skip ou interrupção quando possível. Devolva a câmera sem trocar a direção do movimento. Se precisar mudar, use o frame antigo até soltar ou reorientar o input. Inclua timeout, interrupção por dano/multiplayer e limpeza de estado.

### Gaps
- Não há pesos, safe areas ou tempos que sirvam a qualquer jogo. Automação por otimização não é prova de melhor experiência. Christie só por abstract; Halper, Lino e Christie não foram lidos na íntegra.

## Lock-on: escolher, trocar, romper, enquadrar e mover

### Takeaway
Lock-on junta **seleção, câmera, orientação e movimento**; mantenha os quatro separados. Elimine alvos inválidos, pontue os demais, exija vantagem para trocar e use o mesmo alvo nas ações. O enquadramento precisa de fallback perto, no alto e atrás de obstáculos.

### Cited Findings
**Seleção e troca**
- *Psychonauts 2* combina **condições** (tipo, tela, distância, linha de visão) e notas com pesos. Para pegar objetos, o exemplo usa peso 1 na tela, 3 na distância e **0 na linha de visão**: ela **bloqueia**, mas não dá pontos. Para outro modo, a tela pesa mais. A nota de distância é `1−distância/máxima`. [Double Fine, Psychonauts 2, 2024 — P](https://www.doublefine.com/news/devin-target-search)
- Condições opcionais ajustam prioridades; itens de objetivo ganham peso alto. Debug mostra alcance, área na tela, notas e **motivo da rejeição**. O jogo usou cerca de 70 buscas e 90 condições, escala desse projeto. [Double Fine, Psychonauts 2, 2024 — P](https://www.doublefine.com/news/devin-target-search)
- Um devlog de estúdio indie usa direção do stick relativa à câmera, cone, distância normalizada e pesos, com direção acima de distância. Se o stick está parado, **não troca**. Exige `nota nova + margem < nota atual` (nota menor é melhor) e um cooldown. [Ravenwhisp, seleção direcional, 2026 — P](https://ravenwhisp.github.io/Ravenwhisp/blog/implementing-directional-target-selection-for-player-combat) Cooldown longo pode impedir troca urgente **[I]**.
- O resumo do reboot de *God of War* relata mistura de direção de movimento e câmera, pesos, regra contra selecionar fora da tela e prioridade a um alvo válido sobre golpe no vazio. Pesos e valores não aparecem. [Video Highlight, Sheth 2019 — S, resumo automático](https://videohighlight.com/v/hE5tWF-Ou2k)
- Nesse relato, o hard lock veio tarde, após playtests. Ele reutiliza o alvo de melee, e um **flick** direcional troca de alvo. Cada sistema pode precisar de uma definição própria de "na tela". [Video Highlight, Sheth 2019 — S, resumo automático](https://videohighlight.com/v/hE5tWF-Ou2k) Ver o alvo e validar um ataque são testes diferentes **[I]**.

**Movimento, grupo e fora da tela**
- *Ocarina of Time* usou movimento circular em torno do alvo, aproximação ao avançar e um marcador. Os demais inimigos esperavam enquanto um lutava; depois a trava ia ao próximo. O lock-on funcionava **com** a IA do grupo. [Iwata Asks, Ocarina of Time 3D — P](https://www.nintendo.co.uk/Iwata-Asks/Iwata-Asks-The-Legend-of-Zelda-Ocarina-of-Time-3D/Vol-2-Original-Development-Staff-Part-1/3-Let-s-Go-to-Toei-Kyoto-Studio-Park-/3-Let-s-Go-to-Toei-Kyoto-Studio-Park--231680.html) É a explicação retrospectiva dos devs, não prova de que todo jogo deve limitar a um atacante.
- O resumo de Sheth relata agressores numa área visível, posições estáveis no mundo, setas fora da tela e prevenção de entradas inesperadas. A seta vermelha indica ataque e a branca, inimigo parado. Também relata câmera de strafe, sucção ao alvo menor em ângulos amplos e assistência que mantém o inimigo atingido na tela. [Video Highlight, Sheth 2019 — S, resumo automático](https://videohighlight.com/v/hE5tWF-Ou2k) **Não houve acesso à palestra completa.**
- Em *Armored Core VI*, *Target Assist* alinha câmera e mecha e ajuda a observar sinais e distância, mas o alinhamento das armas tem atraso. Pode ser desligado. [One More Game, entrevista com diretor e produtor de AC VI — P](https://onemoregame.ph/armored-core-vi-interview-fromsoftware/) Portanto, "câmera travada" não significa "tiro acerta".
- Atirar em outro alvo sem perder o alvo principal e a movimentação orbital aparecem em descrição de patente da Nintendo. Segundo o Google Patents, **US 8.834.245 está ativa até 2031-04-27**. [US 8.834.245 — P; situação segundo o Google Patents](https://patents.google.com/patent/US8834245B2/en)
- Outra patente trata de câmera e troca de ombro para não esconder alvo e personagem, e **US 9.327.191 aparece ativa até 2033-10-06**. [US 9.327.191 — P; situação segundo o Google Patents](https://patents.google.com/patent/US9327191B2/en) Os dados podem mudar ou estar incompletos. **Não copie o fluxo reivindicado; faça revisão jurídica conforme o país e a implementação. Isto não é parecer jurídico.**

**Alvos grandes e altura**
- Em *Skyward Sword*, a equipe cita o conflito direto entre uma câmera fácil para lutar e um boss enorme. A fase espiral permite ver de cima a subida do boss, e o programador de câmera criou uma solução própria. Arena e câmera foram tratadas juntas. [Iwata Asks, Skyward Sword — P](https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-The-Legend-of-Zelda-Skyward-Sword/Vol-2-The-Dense-Forest/3-Making-Huge-Bosses-and-Stages/3-Making-Huge-Bosses-and-Stages-216733.html)
- Um artigo de problemas cita a câmera de *Dark Souls III* presa às pernas de inimigos enormes. É **análise do autor, não declaração da FromSoftware**. [Artigo sobre problemas de câmera em 3ª pessoa — S/O](https://www.gamedeveloper.com/design/third-person-camera-view-in-games---a-record-of-the-most-common-problems-in-modern-games-solutions-taken-from-new-and-retro-games)
- Para luta, enquadre um ponto entre os oponentes e use áreas abertas. [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929) A média simples pode perder o herói; a solução por prioridade evita isso. [Wilkins, câmera dinâmica de God of War — P, espelho](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970)

### Inferences
- **[I] Estados:** `Livre`, `Adquirindo`, `Travado`, `Oculto` (com tempo de tolerância), `Trocando` e `Liberando`. Guarde ID **estável**, último ponto visto, motivo, tempo, input e câmera anterior. Morte, despawn, fase de boss, teleporte, troca de cena, cutscene, mudança de time e respawn têm saída explícita. Nunca guarde só uma referência que possa apontar para um ator reciclado.
- **[I] Seleção transparente:**

```text
para cada alvo possível:
    validar ID, vivo, facção, alcance, fase e política de visibilidade
    validar ponto alternativo quando o principal não servir (se permitido)
    tela = proximidade ao foco na tela          // 0..1; exige z positivo
    direção = alinhamento com intenção           // separada de "tela"
    distância = 1 − clamp(dist/alcance, 0, 1)
    nota = soma(pesoDoModo_i × valor_i)
    registrar motivos e parcelas
se nenhum válido: aplicar política clara, sem manter ID antigo por acidente
escolher desempate estável (nota, depois ID) e aplicar margem contra o atual
```

Use **uma escala de nota** e combine sinais dependentes com cuidado: alinhamento e centro da tela podem contar a mesma intenção duas vezes. Ajuste para teclado, mouse e gamepad. Mire com uma direção **livre da rotação provocada pela seleção**, para não criar feedback.
- **[I] Travar ≠ continuar travado.** Use `alcanceDeSaída > alcanceDeEntrada`, histerese na tela e tolerância de visão após oclusão. Não exija que o alvo fique no centro. Uma coluna fina não deve romper imediatamente; parede que muda as regras pode bloquear o ataque **sem** tirar a referência da câmera.
- **[I] Trocar:** um flick conta ao cruzar um limite e só volta a valer após retornar a uma zona neutra **menor**. Projete os candidatos no espaço da tela **no momento do input**, considere apenas o semiplano pedido e prefira o ângulo próximo, depois a distância e a prioridade. Se não houver candidato, mantenha o alvo e dê feedback. Só complete o círculo se isso for regra explícita. Troca manual vence a margem automática; um pequeno buffer pode cobrir eventos em quadros diferentes.
- **[I] Romper:** teste comando, alvo inválido, distância, oclusão e conflito com o modo. Quando o alvo **morre**, escolha: soltar, aguardar ou trocar automaticamente. Só troque sozinho se a próxima ameaça for clara e a mudança de câmera pequena ou opcional. Após soltar manualmente, não readquira no mesmo input.
- **[I] Framing de dois:** proteja personagem, chão e área do ataque; depois inclua os pontos **funcionais** do inimigo. Calcule a inclinação com `pitch=atan2(altura, distânciaHorizontal)`, depois limite pitch, velocidade angular e área visível. A base, distância e ombro podem mudar, mas precisam passar pela colisão.
- **[C] Muito perto:** com velocidade relativa lateral `s` a distância horizontal `d`, a direção gira a `s/d`. A 6 m/s e 1 m, são 6 rad/s, cerca de 344°/s. **Não gire a câmera com força até o alvo**: abaixo de uma zona de proximidade, segure ou reduza a influência de yaw; saia dela em distância maior. Permita input manual e faça blend. O corpo pode olhar para o alvo mesmo com yaw de câmera limitado.
- **[I] Boss e voo:** use pontos como cabeça, tronco e ponto fraco. Cada um tem peso, visibilidade e histerese. Antes do limite de altura, abra distância **se houver espaço**; depois enquadre ataque e chão, mostre indicador e deixe o resto do corpo sair da tela. Não coloque todo o boss na tela se personagem e telegraph ficarem ilegíveis. Para alvo quase diretamente acima, mantenha o último yaw estável. Ao descer ou trocar ponto, interpole o foco sem mudar a hitbox.
- **[I] Grupo:** o alvo travado não deve apagar ameaças. Combine coordenação da IA, setas, som e tempo de reação; não gire para todas. Em multiplayer competitivo, orçamento de atacantes, aim assist e indicadores são regras de equilíbrio. Filtre no servidor o que não pode ser revelado.
- **[I] Movimento:** defina se esquerda/direita usam **câmera** ou **tangente ao alvo**. `direçãoRadial = normalizar(alvo−jogador)` no plano do chão; a tangente é perpendicular. Perto de zero, preserve a direção anterior ou volte à câmera. A órbita por passos em linha reta aumenta o raio, então corrija o erro radial **com limite**, sem puxar através de parede ou cancelar recuo. Salto, esquiva, root motion e rede precisam definir quando a referência fica fixa.
- **[I]** Separe `visualLock`, `attackTarget` e `softAimHint`. Eles podem ser iguais, mas o jogador precisa saber quando não são. A autoridade verifica alvo, linha de visão, alcance e tempo; a câmera do cliente não é prova de acerto.

### Gaps
- Faltam fonte primária aberta com pesos completos de um lock-on de action game AAA e estudo controlado de flick, cooldown, hard/soft lock ou saída. Sheth só por resumo automático (a Vault confirmou apenas a sessão).
- Encontrei evidência primária limitada para boss gigante, mas não algoritmo comprovado para voo ou diferença extrema de altura. O protocolo é inferência. Uma suposta fala de Miyazaki era **paródia de 1º de abril** e foi descartada.

## Smoothing, molas, ângulos, ordem de atualização e jitter

### Takeaway
Input direto quase sempre deve dispensar filtro; suavize alvo, composição e retorno. **Uma fórmula exponencial correta só é igual em qualquer FPS se o alvo fica constante dentro do passo.** Se ele se move, trate também esse movimento, senão um `dt` irregular muda o atraso e cria jitter.

### Cited Findings
- `x=lerp(x,alvo,0.1)` por quadro muda com o FPS; `lerp(x,alvo,taxa·dt)` ainda é aproximação e pode passar de 1. Use decaimento exponencial. [Holden, Spring-Roll-Call — P do método, lido por extrator](https://theorangeduck.com/page/spring-roll-call) [Driscoll, damping, 2016 — O técnica](https://www.rorydriscoll.com/2016/03/07/frame-rate-independent-damping-using-lerp/)
- Eiserloh descreve pesos de 0,01, 0,1 e 0,5 **a 60 FPS** como lento, rápido e muito rápido, com ajustes por eixo. [Eiserloh, GDC 2016, slides — P da palestra; O de praticante](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Eiserloh_Squirrel_JuicingYourCameras.pdf) **Não reutilize esses números por quadro em FPS variável.** Multiplicar pelo time scale resolve pausa e câmera lenta, mas não iguala FPS; para isso, use a forma exponencial **[I]**.
- Uma câmera deve evitar mudança brusca de velocidade, acelerar quando o alvo se afasta e manter o comportamento entre FPS. Juckett usa molas em distância, yaw e pitch. [Juckett, Damped Springs, 2012 — P/O técnica](https://www.ryanjuckett.com/damped-springs/)
- Holden mostra fórmulas exatas para molas sub, críticas e superamortecidas e outras variações. O half-life da mola é aproximado: depende da velocidade, e o fator 4 da conversão é um ajuste prático. Consultei essa página por um extrator e revisei por conta a forma crítica. [Holden, Spring-Roll-Call — P do método, lido por extrator](https://theorangeduck.com/page/spring-roll-call)
- *Uncharted 3* escolhe mola crítica para evitar oscilação. [Gregory e McIntosh, The Cameras of Uncharted 3, 2011 — P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf) Isso vale sem uma velocidade inicial que cruze o alvo; a mola crítica **também pode ultrapassá-lo** com velocidade suficiente **[I]**. Holden também alerta para overshoot na inertialization. [Holden, Spring-Roll-Call — P do método, lido por extrator](https://theorangeduck.com/page/spring-roll-call)
- Wilkins interpola yaw como **vetor 2D unitário**. Se o vetor somado fica muito curto, as direções se opõem e o resultado é frágil; um aviso expõe o caso. Euler evita roll indesejado nos blends dele, mas não resolve wrap nem gimbal. [Wilkins, câmera dinâmica de God of War — P, espelho](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970) Para outros casos, documentação oficial oferece quaternions, imunes ao gimbal lock, mas com um damping único. [Cinemachine 3.1, Orbital Follow — P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineOrbitalFollow.html)
- Um fixed timestep tem tempo restante entre passos. O render pode interpolar o estado anterior e atual com `alpha=acumulador/dtFixo`. [Fiedler, Fix Your Timestep — O técnica](https://gafferongames.com/post/fix_your_timestep/) Isso causa atraso; em troca, o deslocamento temporal é constante. Outra opção é simular adiante e interpolar, e extrapolar pode errar em aceleração alta. [Jitternator — O técnica, experiência do autor](https://github.com/huwb/jitternator)
- Jitter nasce ao misturar posições de instantes diferentes ou atualizar câmera e alvo em ritmos diferentes. Mostre um gráfico com **timestamp** e teste um FPS irregular. Teste isoladamente câmera, alvo, física e animação. [Jitternator — O técnica, experiência do autor](https://github.com/huwb/jitternator)
- Há atualização normal e de física, além de um modo que escolhe conforme o alvo. A atualização manual vem **após** mover o alvo. Cortes também precisam resetar efeitos temporais. Esses nomes são específicos do Cinemachine; os princípios valem para outras ferramentas. [Cinemachine 3.1, Brain — P](https://docs.unity3d.com/Packages/com.unity.cinemachine@3.1/manual/CinemachineBrain.html)
- Latência: 8 jogadores habilidosos em condições próximas de **25/55/85 ms** e com 4 taxas de atualização. Menos latência melhorou o tempo da tarefa; a taxa teve efeito menor quando a latência foi controlada. A amostra é pequena e competitiva. [Spjut et al., NVIDIA, 2019 — E](https://research.nvidia.com/sites/default/files/pubs/2019-11_Latency-of-30/FPS_Tasks_sa2019_AuthorVersion.pdf) Outro estudo, com 39 pessoas em um jogo próprio com bots e pistola, testou latência local de **25–100 ms** e latência total de **25–200 ms**. O tempo de seleção foi cerca de 60% menor a 25 ms que a 200 ms, e a experiência caiu cerca de 0,4 ponto (escala de 5) a cada 100 ms. Os autores alertam que isso pode não valer para outros FPS. [Liu e Claypool, 2023 — E](https://web.cs.wpi.edu/~claypool/papers/3d-selection-23/paper.pdf) **Nenhum isolou smoothing de câmera em terceira pessoa.**

### Inferences
**Exponencial de primeira ordem [C]**
- Com taxa `λ` (1/s): `x1 = g + (x0−g)·exp(−λ·dt)`. Half-life: `λ=ln(2)/meiaVida`. Constante de tempo: `τ=1/λ`; após `τ`, resta cerca de 36,8%. Sem alvo móvel, dividir `dt` em vários passos não altera o resultado.
- Após 0,5 s com lerp 0,1 **por quadro**, resta 20,59% a 30 FPS, 4,24% a 60 e 0,05% a 144. Com half-life de 0,1 s e alvo fixo, sobra **3,125% nos três**.
- Para alvo em linha reta de `g0` a `g1` durante o passo, com `u=(g1−g0)/dt`, use:

```text
x1 = g1 − u/λ + (x0 − g0 + u/λ)·exp(−λ·dt)
```

O atraso em velocidade constante é `u/λ`. Não some velocidade para "zerar" o atraso sem perceber que isso é **predição** e pode amplificar ruído.

**Mola crítica [C]**
- Equação com alvo fixo: `x'' = ω²(g−x) − 2ωx'`. Para `d0=x0−g` e `j=v0+ω·d0`:

```text
E = exp(−ω·dt)
x1 = g + (d0 + j·dt)·E
v1 = (v0 − ω·j·dt)·E
```

`ω` usa **1/s (rad/s)**, não Hz. Partindo do repouso, resta `(1+ωt)·exp(−ωt)`: 50% em `ωt≈1,678`, 10% em 3,890 e 1% em 6,638. Com a conversão de Holden, `ω=2ln(2)/halfLife`; o tempo **real** para chegar à metade a partir do repouso é cerca de **1,21 × halfLife**.
- Para alvo em velocidade constante, atraso é `2u/ω`. Para integrar esse movimento no passo, use `u=(g1−g0)/dt`, `e0=x0−(g0−2u/ω)`, `w0=v0−u` e `j=w0+ω·e0`:

```text
E = exp(−ω·dt)
x1 = g1 − 2u/ω + (e0 + j·dt)·E
v1 = u + (w0 − ω·j·dt)·E
```

- **Teste do alvo em movimento [C]:** velocidade 5 u/s, `dt` sorteado entre 1/120, 1/60 e 1/30 s, `λ=10/s`, `ω=20/s`, após o transiente.

| Filtro | Faixa do atraso, em unidades |
|---|---:|
| Exponencial só com a posição **final** do alvo | 0,423–0,465 |
| Exponencial com trajeto linear no passo | **0,500 constante** |
| Mola crítica só com a posição **final** | 0,418–0,466 |
| Mola crítica com trajeto linear no passo | **0,500 constante** |

O resultado vale para movimento **reto e constante no passo**, com `dt` alinhado aos instantes. Curva, aceleração, timestamp errado e velocidade que muda sem ser amostrada ainda geram erro. Se `dt≤0`, não divida nem avance o estado. Corte, respawn, origem deslocada ou salto inválido exige **reset ou tradução conjunta** de posição, velocidade e histórico. Uma trava de hitch deve usar o mesmo tempo no alvo e no filtro; não esconda diferenças com clamp isolado.
- **Escolha:** exponencial é simples, mas muda a velocidade bruscamente se o alvo saltar; mola preserva a própria velocidade, mas custa mais atraso. Para mesmo atraso em rampa, `ω=2λ`. Parâmetros por **movimento na tela** (e eixo) geralmente importam mais que valores brutos de distância. Ajuste horizontal, vertical, entrada e saída separadamente; assimetria pode introduzir histerese.
- **Clamp sem windup:** se a câmera passa do erro máximo, projete-a no limite e remova **só** a velocidade relativa que aumenta o erro. Saturar posição e manter velocidade para fora causa vibração ao sair do limite.

**Ângulos [C/I]**
- Menor delta: `delta=atan2(sin(alvo−atual), cos(alvo−atual))`. Mantenha yaw contínuo na mola: use `alvoLocal=atual+delta`, filtre e só normalize o ângulo final se a velocidade continuar equivalente. Se o delta for quase ±180°, mantenha o lado anterior com histerese.
- Para blend ponderado de yaw, some `peso·(cos yaw, sin yaw)` e use `atan2`. Se o comprimento ficar baixo, **não confie no resultado**: mantenha direção, use rota explícita ou corte. Com quaternion, troque `q` por `−q` se o produto escalar for negativo e controle roll. Nenhum método substitui a decisão sobre rota de 180°.

**Ordem recomendada [I]**
1. Leia input e timestamps; aplique `yaw/pitch` de controle para o personagem usar a direção atual no mesmo quadro.
2. Simule gameplay e física. Conserve estado anterior e atual dos fixos; a rede usa sua política própria.
3. Gere o estado visual no **instante de render**, com a mesma interpolação para plataforma, corpo e âncora da câmera.
4. Avalie animação básica e plataforma móvel. Pegue um pivot **estável**; não dependa de um osso alterado por aim IK.
5. Calcule rig, alvo e composição; depois colisão, oclusão e limites.
6. Calcule o ponto de mira; aplique IK e pose. Se o IK mudar o pivot da câmera, há ciclo: remova a dependência ou defina atraso/iteração explícita. O tiro mecânico não deve mudar se o IK visual falhar.
7. Aplique efeitos opcionais, revalide near plane e colisão, atualize o ponto de mira **se mudou** e congele a câmera final. Retículo, marcadores no mundo, tiro e render usam dados coerentes ou convertidos entre tempos de forma explícita.
8. Renderize. No corte, reinicie histórico de motion blur, TAA e efeitos temporais.
- Não resolva todo jitter pondo câmera no "fim do frame": um dado de física ainda pode pertencer a outro instante. Interpolação física e filtro de câmera são funções **diferentes**. Evite smoothing em cascata.
- **Latência vs smoothing:** `1/λ` e `2/ω` medem atraso de **seguimento em rampa**, não motion-to-photon. Input direto pode ter resposta imediata mesmo com o pivot filtrado. Meça as partes: dispositivo, espera, simulação, interpolação, filtro, render e tela. Não somamos esses números às cegas. Priorize suavizar o foco e o retorno, não a entrada de mira. Um mínimo de smoothing só vale se melhorar a tarefa, testada com FPS irregular e comandos rápidos.

### Gaps
- Não encontrei estudo que dê um limite universal de damping, velocidade, aceleração ou latência para todas as câmeras. Os exemplos competitivos não calibram uma câmera cinematográfica.
- A página de springs foi lida por extração; as equações críticas acima foram conferidas por simulação, e as outras formas não. Não abri *Game Programming Gems*.
- Correção de rede e câmera exigem testes do netcode. Não há evidência geral aqui para escolher um tempo de correção.

## Conforto e acessibilidade: estudos, prática e opções

### Takeaway
Movimento na tela, sensibilidade individual, tela, controle e duração interagem; **não há uma câmera "segura" para todos**. Ofereça ajustes separados e desligáveis, e trate diretrizes como boas práticas, não garantia médica.

### Cited Findings
**O que a pesquisa mostra, e até onde**
- VIMS 2007: 20 pessoas, desenho incompleto e 15 por condição. Elas **assistiram** a um passeio gerado com Source por até 50 min, com balanço irregular. A combinação de FOV interno e externo **diferentes** causou menos enjoo, ao contrário da hipótese: F(3,35)=12,3, p<0,0001 no MISC máximo. O FOV absoluto não foi claramente diferente. 8 pessoas interromperam 12 sessões. Houve habituação entre sessões. [de Vries et al., VIMS 2007 — E](https://www.ieda.ust.hk/dfaculty/so/pdf/Pages89-95-VIMS2007.pdf)
- O abstract de 2010 relata a mesma direção inesperada e especula que diferenças **grandes** tenham causado isso. [Bos et al., 2010 — E, só abstract](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1016/j.apergo.2009.11.007&resultType=core&format=json) Os textos têm autores em comum e podem compartilhar dados: **não conte como confirmações independentes sem ler o artigo completo**. Não prova que aumentar a diferença reduz enjoo em jogos ativos.
- **Alerta de qualidade [C]:** as medidas impressas no VIMS 2007 não fecham. Para a tela de 1,46 × 1,09 m, 203 cm corresponde a **39,6°H/30,1°V**, não 49,6°H; 58 cm, a **103,1°H/86,4°V**, não 60°V. 60°V exigiria cerca de 94 cm. O paper também escreve tamanhos em "cm", o que é implausível. **Não calcule proporção ideal de FOV com essas condições.** Pode ser erro de impressão; o setup real é desconhecido.
- Diels e Howarth, 24 pessoas e 20 min por exposição: para oscilação **linear frente–trás** de 0,025 a 1,6 Hz em pontos aleatórios, os sintomas foram piores entre **0,2 e 0,4 Hz**. Só li o abstract. [Diels e Howarth, 2013 — E, só abstract](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1177/0018720812469046&resultType=core&format=json) **Não aplique como corte universal a bob vertical, shake rotacional ou qualquer jogo.**
- Guo: 12 pessoas no primeiro teste e 7 no segundo, *Mirror's Edge*, 27" a 50 cm. Assistir gerou mais náusea média que jogar (2,2 vs 1,7; p<0,01), e em 30 min (3,5 vs 2,7; p<0,05). Não houve diferença significativa no SSQ final nem no subgrupo mais sensível. O abstract chama de **preliminares** tanto o resultado ativo/passivo quanto o de fixação ocular; as duas amostras são pequenas. [Guo et al., 2013 — E](https://www.ieda.ust.hk/dfaculty/so/pdf/Guo-et-al-2013-EHF2013.pdf) A falta de controle pode pesar, mas isso não prova que toda autocâmera cause enjoo **[I]**.
- So, Ho e Lo combinaram velocidade e frequência espacial da cena em uma métrica de movimento, associada a sintomas em dados de **VR**. Cenários e velocidade podem interagir; não é previsão pronta para desktop. [So, Ho e Lo, 2001 — E, VR](https://www.ieda.ust.hk/dfaculty/so/pdf/So-et-al-2001-Presence.pdf)
- Motion blur: cinco experimentos com **68 pessoas no total**, *Split/Second*, 29,97 FPS, tela de 52" a 1,6 m. Os jogadores percebiam o blur, mas desempenho e experiência não mudaram. [Sharan et al., MIG 2013 — E](https://people.csail.mit.edu/lavanya/PDF/sharanetal13_MIG.pdf) Na busca textual do paper completo, não achei medição de náusea. A introdução diz que o blur reduz a náusea de alguns jogadores abaixo de 30 FPS, mas isso é contexto, não resultado; o estudo não serve como prova **contra ou a favor** de enjoo. O estudo usa FPS baixo e corrida; não concluímos que todo blur seja inútil.
- Revisão de 44 artigos sobre oscilação ao andar em **VR**: benefício para vection, menos evidência para presença e sensação de andar, e resultados **conflitantes** sobre cybersickness. Só li o abstract. [Revisão de oscilações em VR, 2024 — S, revisão sistemática, só abstract](https://doi.org/10.1109/tvcg.2024.3436858) Outro estudo também aumentou a vection em tela externa e HMD sem detectar mais enjoo naquele caso. [Palmisano e Riecke, 2018 — E, só abstract](https://doi.org/10.1371/journal.pone.0195886) Portanto, "todo head bob causa enjoo" vai além das evidências, mas opção individual ainda faz sentido.
- VR, só para limitar a generalização: giro em passos de 22,5° reduziu cerca de 40% o SSQ em **12 pessoas** num FPS com HMD. [Farmani e Teather, 2018 — E, VR](https://www.csit.carleton.ca/~rteather/pdfs/GI_2018_viewpoint_snapping.pdf) **Não autoriza snap automático em monitor.**

**Práticas e diretrizes**
- Shake: Eiserloh usa `trauma` de 0 a 1, que sobe em saltos por evento (exemplos dele: +0,2 ou +0,5) e cai linearmente; intensidade `trauma²` ou `trauma³`. A 0,3/0,6/0,9, o cubo dá cerca de 3/22/73%. Prefere ruído contínuo e reproduzível, translação com rotação em 2D e só **rotação** em 3D. Aplique o shake a uma cópia, sem alterar a câmera base. Pede cuidado especial em VR. [Eiserloh, GDC 2016, slides — P da palestra; O de praticante](http://www.mathforgameprogrammers.com/gdc2016/GDC2016_Eiserloh_Squirrel_JuicingYourCameras.pdf)
- *Uncharted 3* usa animações aditivas de **translação e rotação**. Considera movimentos pequenos e lentos mais legíveis; grandes ou rápidos parecem bug ou queda de FPS. [Gregory e McIntosh, The Cameras of Uncharted 3, 2011 — P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf) Isso contradiz uma regra fixa de "só rotação em 3D". "Lento" não traz uma frequência e **não significa confortável** **[I]**. Teste leitura **e** conforto.
- XAG 117 (página atualizada em **2026-11-13**) recomenda ajuste ou desligamento de shake, bob, blur e sway; FOV; sensibilidade por eixo; desligar autocâmera; e escolha entre primeira/terceira pessoa. [XAG 117, Microsoft — D](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117) Para muitos jogos, duas perspectivas significam reprojetar o jogo. Trate como recomendação e ofereça outras reduções se uma vista não for viável **[I]**.
- GAG recomenda evitar diferenças entre comando e câmera: bob, smoothing, blur, aberração cromática, inclinação, shake ou rotação não pedida, todos com opção. [GAG, comando e câmera — D](https://gameaccessibilityguidelines.com/avoid-or-provide-option-to-disable-any-difference-between-controller-movement-and-camera-movement/)
- Nesky pede controle invertido, alternativas a giroscópio e testes com pessoas menos experientes. Ele também recomenda perguntar sobre náusea, pois muita gente não conta por conta própria. [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/)

### Inferences
- **[I] Opções, uma por efeito:** FOV mundo; FOV/escala da arma; variação de FOV no sprint/ADS; shake geral e combate/ambiente; head bob; weapon bob/sway; recoil **visual** separado do mecânico; motion blur de câmera e objetos; inclinação; smoothing; recenter (desligado, espera, velocidade); autocâmera/cutscene; sensibilidade X/Y; inversão X/Y; mira alternar/segurar; lock-on e troca assistida; tamanho/opacidade do retículo e outline. Mostre prévia e valor e aplique na hora quando possível. **Intensidade zero desliga inclusive efeitos escondidos em animação.**
- **[I]** Um preset "conforto" é atalho, não diagnóstico: permita mudar cada item, acessar antes da primeira cena, pausar e persistir. Ative blur/bob/shake só com motivo ou use primeiro uso com escolha clara. Não coloque informação necessária **só** em shake. Compense com som, forma, vibração opcional e HUD.
- **[I]** Separe movimento por velocidade angular, aceleração angular e frequência. Dois movimentos com a mesma velocidade podem parecer muito diferentes. Não confunda reduzir motion blur com reduzir movimento. Em cada redução, **verifique de novo** mira, landmarks e perigos. FOV alto pode dificultar alvos distantes; baixo, o entorno.
- **[I]** Roll automático em caminhada raramente é necessário. Em veículos, ofereça horizonte estável ou câmera com roll limitado, se a mecânica permitir. VR exige conhecimento do tópico específico.

### Gaps
- Não achei prova forte para: limiar seguro de FOV, limite universal de yaw/aceleração, melhor curva de bob, desligar blur para todos, ou efeito de shake em jogos desktop. Só abstracts de Bos 2010 e Diels; o paper *Displays* 2011 não foi aberto.
- Estudos pequenos, passivos, de VR ou antigos não substituem testes do jogo. Esta nota não oferece orientação médica.

## Diagnóstico, métricas e playtest

### Takeaway
Grave dados antes de mexer no damping e desligue **uma camada por vez**. Software mede clipping, tempo, atraso e visibilidade; pessoas precisam avaliar compreensão, controle e conforto.

### Cited Findings
- Mostre câmera ativa, estado, FOV, blends, causas e testes de colisão. Uma câmera de debug externa e formas persistentes na tela facilitam achar meshes e colliders diferentes. [Martel, Game AI Pro, cap. 47 — P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf) Para seleção, mostre também notas e rejeições. [Double Fine, Psychonauts 2, 2024 — P](https://www.doublefine.com/news/devin-target-search)
- Sequência de testes: marcador estável no espaço da câmera → objeto com velocidade constante → câmera simples com movimento conhecido → personagem → animação. Faça tudo em FPS irregular. [Jitternator — O técnica, experiência do autor](https://github.com/huwb/jitternator)
- Blends também falham quando cada câmera sozinha é segura. A queda de visibilidade ou de colisão no meio do caminho precisa de teste. [Gregory e McIntosh, The Cameras of Uncharted 3, 2011 — P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf) Yaw médio quase oposto merece aviso próprio. [Wilkins, câmera dinâmica de God of War — P, espelho](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970)
- Avalie cantos, colinas, obstáculos finos, quedas, transições, limite de pitch e reversões. [Nesky, GDC 2014, parte 1 — S, tradução da palestra primária](https://habr.com/en/articles/272401/) [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/) Evite mudar por último coisas simples, como o tempo de abertura da porta: isso pode separar câmera e jogador. [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929)
- Usar várias sessões altera o resultado, porque os participantes se habituam. No VIMS 2007, o sintoma diminuiu entre a primeira e a terceira. [de Vries et al., VIMS 2007 — E](https://www.ieda.ust.hk/dfaculty/so/pdf/Pages89-95-VIMS2007.pdf) Pergunte ativamente sobre mal-estar e inclua novos jogadores. [Nesky, GDC 2014, parte 2 — S, tradução da palestra primária](https://habr.com/en/articles/272825/)

### Inferences
**Tabela de diagnóstico [I, usando também os testes citados acima]:**

| Sintoma | Causas possíveis | Teste que separa as causas | Primeira correção |
|---|---|---|---|
| Só personagem treme; mundo estável | corpo em fixed step, animação ou rede | siga objeto controlado por tempo; desligue animação; compare estados bruto e interpolado | interpolar e usar o mesmo tempo |
| Mundo e personagem tremem juntos | câmera, shake, FOV ou colisão | congele rotação, distância, FOV, colisão e shake, um de cada vez | corrigir a camada que varia |
| Marcador no espaço da câmera também treme | transformação ou render atrasado, debug incorreto, aliasing/pacing | valide o debug; compare matriz da câmera e frame capturado | corrigir o debug/render antes de usar como referência |
| Jitter só com smoothing e velocidade | `dt`, tempos diferentes ou endpoint como alvo fixo | gráfico com velocidade constante e `dt` irregular; compare filtro com rampa | tempo certo e integração da rampa |
| Trancos em intervalos regulares | batida entre simulação e render, GC ou streaming | correlacione tempo, passos físicos e eventos | corrigir pacing/interpolação, não esconder com smoothing |
| Salta para frente e volta perto da parede | raio on/off, pivot na parede, margem ou smoothing pós-colisão | mostre sweep, hit, início sobreposto e cada posição | volume, pivot seguro, histerese e verificação final |
| Vê o interior da parede | near, raio, mesh fora do collider, blend ou shake final | mostre cantos, near e colliders; desligue blend e shake | volume calculado e teste após efeitos |
| Câmera alterna esquerda/direita | whiskers ou regras iguais, yaw ±180° | mostre notas, lado e delta de yaw | um dono, histerese ou rota explícita |
| Vira sozinha depois do stick | recenter/dica sem espera ou dois donos | gráfico de input, dono e yaw; desligue assistências | espera, cancelamento e prioridade manual |
| Olhar parece pesado | smoothing de input, FPS, deadzone, cap ou latência total | meça input bruto, yaw, quadro e tela; desligue smoothing | cortar atraso desnecessário e ajustar curva |
| Volta ou inverte rumo após corte | frame de input muda | segure o stick durante o corte | manter ou interpolar o frame anterior |
| Tiro bate na cobertura, mas o retículo está livre | parallax, cano na parede, filtro ou origem | mostre câmera→alvo, mão→cano e cano→alvo | regra e aviso de bloqueio, trace limitado se fizer sentido |
| Tiro acerta algo atrás do personagem | trace da câmera começa muito atrás | desenhe impacto e plano do personagem | início seguro e validação próxima |
| Alvo troca sem querer | notas quase iguais, stick oscila, lista instável | congele input; mostre notas, validade, IDs e cooldown | margem, zona neutra, desempate estável |
| Lock-on gira rápido ao lado do alvo | `d→0` e ponto animado | gráfico de distância e yaw; troque por ponto fixo | zona próxima, limite de yaw e foco estável |
| Boss ocupa tudo ou some | foco no centro, pitch no limite ou arena apertada | mostre esferas, pés, safe area e limites; teste sem colisão | pontos funcionais, recuo com limite, mudar arena e indicador |
| Zoom "respira" | FOV, distância e grupo disputam | gráfico de FOV, distância, tamanho e alvos | um dono e parâmetros acoplados |
| Grupo salta quando alguém morre | peso ou alvo some em um quadro | mostre pesos e IDs no evento | remover com fade; definir política |
| Shimmer só em pixel art | grades diferentes, escala ou subpixel | congele a câmera; mova devagar em escalas diferentes | uma grade e saída subpixel coerente |
| Mal-estar sem falha numérica | FOV, aceleração, bob, blur, exposição, tela, sensibilidade | compare **uma** mudança em ordem variada e sessões separadas, com consentimento | opções e redução da causa provável; não culpar o jogador |

**Pacote de evidência [I]:** quadro e tempos, `dt`, passos, input bruto/processado, câmera ativa, dono de cada parâmetro, alvo e pivot (bruto e visual), yaw/pitch/distância/FOV antes e depois, ponto na tela, sweep/hit, visibilidade, peso e ID de lock-on, e motivo da transição. Grave também vídeo com **o mesmo timestamp**. Faça replay reproduzível quando possível. Se o debug altera o frame pacing, registre também uma versão sem desenhos.

**Métricas objetivas [I]:**
- **Segurança:** quadros e duração com near plane ou volume inválido; maior penetração; casos no plano B. Meça por cenário, não só média.
- **Visibilidade:** porcentagem visível e maior duração oculta de personagem, alvo, telegraph, plataforma ou zona de pouso; alvo fora da safe area e tamanho mínimo em **pixels do viewport**.
- **Movimento:** velocidade, aceleração e jerk de yaw/pitch; deslocamento na tela; mudança de FOV e distância; inversões/s e espectro. Separe input direto, automação e efeito. Um valor baixo não prova conforto. Derivadas precisam de timestamps válidos e limpeza sem esconder trancos.
- **Resposta:** tempo do comando ao yaw, atraso do pivot em rampa, e tempo do clique ao pixel com método de tela adequado. Reporte mediana, p95 e piores casos; p95 sozinho não explica uma falha rara. Grave frame time e variação.
- **Transições e lock-on:** maior salto, input invertido, trocas por minuto **com e sem intenção**, precisão de flick, tempo de aquisição, perdas por visão e bloqueios de mira.
- **Recursos:** CPU/GPU, raycasts, sweeps e fades, na menor plataforma. Um teste espalhado por frames deve mostrar a idade dos dados.

**Matriz de testes automáticos [I]:** FPS fixo nos limites da plataforma, FPS irregular, pausa, câmera lenta, frame longo e troca de FPS; parado, velocidade constante/aceleração, reversão, salto, queda, dash, teleporte e plataforma móvel; rotação livre no limite, atravessando ±180° e segurando input no corte; canto, porta que fecha, corredor, coluna, teto, colina, água, objeto fino, parede móvel e início sobreposto; cada aspect ratio, resolução, FOV, safe area e split-screen; inimigo próximo, acima, voando, gigante, atrás de obstáculo, grupos, mortes e troca de time; ADS em cobertura, troca de ombro, projétil e parede junto ao cano; todas as opções, remap, perfis e intensidade zero. Invariantes: valores finitos, quaternion normalizado (se houver), FOV e clip planes válidos, limites obrigatórios e **um dono por parâmetro**. Em caso impossível, o teste espera um **plano B explícito**, não "nenhuma falha".

**Playtest [I]:** combine novatos, especialistas, pessoas com sensibilidade a movimento e vários dispositivos. Recrute com consentimento, avise sobre possíveis sintomas, permita parar a qualquer momento e interrompa se houver mal-estar. **Não exponha alguém até vomitar nem incentive a aguentar.** Use ordem balanceada, pausa e sessões separadas; registre experiência, distância/tamanho da tela, FOV, opções, duração e sintomas antes/durante/depois. Não compare A e B só por uma sessão, pois a habituação confunde. SSQ e escala de sintomas ajudam, mas exigem versão, instrução, pontuação e plano de análise adequados. Para tamanho de amostra, efeitos raros ou alegações de saúde, consulte especialista.
- **Tarefas:** achar a ameaça, prever pouso, voltar pela rota, trocar alvo, acertar perto da parede, sair de um cerco e explicar o que aconteceu. Meça erros, tempo, ajustes de câmera e perda de alvo. Pergunte: "O que tentou olhar?", "Quando a câmera agiu por você?" e "Sentiu algum desconforto?". Gravação e telemetria mostram **quando**; a conversa ajuda a entender **por quê**.
- **Critério de aprovação:** defina antes, para cada jogo, e compare com uma base. Não aprove por ausência de reclamações, média boa ou só opinião da equipe, que já está acostumada. Separe bug, balanceamento e preferência.

### Gaps
- Não há limites de aprovação universais. Telemetria não mede sozinha compreensão, sensação de controle, composição, estilo ou enjoo. Não fiz playtest; as métricas e matriz são propostas, não resultados.
- As simulações confirmam algumas equações, **não** uma câmera numa engine, desempenho ou conforto.

## Checklist de cobertura, fontes não abertas e confiança

### Takeaway
Todos os tópicos foram tratados. "Coberto" significa que há orientação utilizável; "parcial" indica que parte depende de inferência ou fonte limitada, com gap explícito.

### Cited Findings

| Item | Estado | Evidência e gap |
|---|---|---|
| Função da câmera e escolha do tipo | **Coberto** | HF, Nesky e Keren; falta estudo comparando todos os tipos |
| Custo em fase, combate, animação e UI | **Coberto, parcial** | devs e Hazelight; tabela é inferência, sem fórmula de espaço |
| 1ª pessoa: FOV H/V, aspect ratio e distância da tela | **Coberto** | fórmulas, GAG/XAG e estudos; não há limiar universal |
| 1ª pessoa: view model e FOV próprio | **Coberto, parcial** | documentação e geometria; falta estudo com jogadores |
| 1ª pessoa: bob, sway, pouso e conforto | **Coberto, parcial** | diretrizes e VR; sway/pouso sem bom estudo de desktop |
| 3ª pessoa: orbit, pivot, ombro, distância e pitch | **Coberto** | Nesky, Martel, U3 e documentação; sem defaults universais |
| 3ª pessoa: recenter, sprint e combate | **Coberto, parcial** | U3, XAG e outras; valores e sprint exigem tuning |
| 3ª pessoa: transições, espaços estreitos e input | **Coberto** | Martel, Wilkins, HF; espaços também têm inferência |
| 3ª pessoa: ombro, retículo, cano e parallax | **Coberto** | Forrest Smith, documentação, Martel e geometria |
| Lateral: dead zone, look-ahead, plataforma, regiões, rails, âncoras e zoom | **Coberto** | Keren, documentação, Martel |
| Top-down | **Coberto, parcial** | visão geral e oclusão; pouca fonte primária de RTS/ARPG |
| Isométrica | **Coberto, parcial** | devs e geometria; andares, zoom e cursor exigem teste |
| Câmeras fixas | **Coberto** | Nesky, Martel, HF e Wilkins |
| Múltiplos alvos, shared-screen e split-screen | **Coberto, parcial** | Eiserloh, Keren, Wilkins, Hazelight; sem comparação controlada |
| Colisão: raio, esfera, sondas, near plane, whiskers e retorno | **Coberto** | HO, Martel, Nesky, U3 e documentação; parâmetros abertos |
| Oclusão, fade, cutaway, objetos finos e jitter | **Coberto, parcial** | fontes e algoritmo; falta teste controlado de fades |
| Framing: composição, posição na tela, soft zone, look-at, blend e interesse | **Coberto** | Keren, Wilkins, Martel, Eiserloh e documentação |
| Quando tirar o controle | **Coberto** | Nesky e HF; regras de takeover são inferência |
| Lock-on: seleção, score e troca | **Coberto, parcial** | Double Fine e Ravenwhisp; sem pesos completos de AAA |
| Lock-on: saída, visão, framing e movimento | **Coberto, parcial** | fontes e protocolo; detalhes de saída são inferência |
| Lock-on: grupos, boss, voo e grandes alturas | **Coberto, parcial** | IO, SK, AC6 e resumo; voo/altura são principalmente inferência |
| Damping, mola crítica e independência de FPS | **Coberto** | Holden, Juckett, Driscoll e simulação, com limite para alvos móveis |
| Wrap, ordem de update, fixed timestep, jitter e latência | **Coberto** | Wilkins, jitternator, Fiedler e estudos; pipeline tem inferência |
| Enjoo, shake, bob, blur, aceleração e opções | **Coberto, parcial** | estudos têm limites; aceleração e shake desktop são gaps |
| VR somente como limite | **Coberto** | estudos identificados; outro tópico cobre VR |
| Sintomas, testes, métricas e playtest | **Coberto** | protocolo acionável; sem execução numa engine ou com jogadores |

- **Fontes que sustentam mais pontos:** Martel [Martel, Game AI Pro, cap. 47 — P](http://www.gameaipro.com/GameAIPro/GameAIPro_Chapter47_Tips_and_Tricks_for_a_Robust_Third-Person_Camera_System.pdf); notas de *God of War* clássico [Wilkins, câmera dinâmica de God of War — P, espelho](https://api.sambuz.com/doc/iterating-on-a-dynamic-camera-system-ppt-presentation-854970); slides de *Uncharted 3* [Gregory e McIntosh, The Cameras of Uncharted 3, 2011 — P](https://www.gameenginebook.com/resources/gameconn2011-final.pdf); taxonomia de Keren [Keren, Scroll Back, 2015 — P sobre Mushroom 11; O sobre outros jogos](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers); dois textos de Haigh-Hutchinson [Haigh-Hutchinson, "Fundamentals", GDC 2005 — P, espelho](https://www.sambuz.com/doc/fundamentals-of-real-time-camera-design-pdf-document-728929) [Haigh-Hutchinson, trecho de Real-Time Cameras, 2009 — P](https://www.gamedeveloper.com/design/real-time-cameras---navigation-and-occlusion); e jitternator [Jitternator — O técnica, experiência do autor](https://github.com/huwb/jitternator). São relatos profissionais fortes sobre seus contextos, **não experimentos universais**.

### Inferences
- **[I] Confiança alta:** geometria de FOV/near plane/parallax, equações conferidas e mecanismos claros como relógios diferentes. **Média:** padrões relatados por mais de um dev. **Baixa:** valores sensoriais sem teste, lock-on extremo, top-down/RTS e custo em hardware sem medição. Transforme valores em faixas **do projeto**, testadas e documentadas.
- **[I] A skill futura deve:** perguntar gênero, perspectiva, escala, inputs, tela/plataforma, velocidade, espaços, combate e multiplayer; começar pela falha ou informação necessária; medir antes de corrigir; testar uma mudança; distinguir regra, hipótese e preferência; e nunca prometer conforto universal ou copiar a solução completa de um jogo.

### Gaps
- **Não abertos ou incompletos:** vídeo de Nesky (usei a tradução russa; [Vice, com Nesky e Kaerlev — S](https://www.vice.com/en/article/lights-camera-distraction-the-problem-with-virtual-camera-systems) cita um conselho da palestra e [Pruehs/Daedalic, Six ingredients, 2018 — P, protótipo](https://www.unrealengine.com/tech-blog/six-ingredients-for-a-dynamic-third-person-camera) se baseia nela, mas nenhum valida a tradução inteira); palestra completa de Sheth (só a descrição e resumo automático); livro *Real-Time Cameras* além do trecho oficial; *Game Programming Gems*; PDFs completos de Christie 2008, Bos 2010, Diels 2013, Palmisano 2018, da revisão de 2024 e de Burg 2020; Halper 2001; Lino e Christie 2015; e o paper *Displays* 2011. O doc da Unreal sobre spring arm baixou praticamente vazio, então não foi usado.
- **Acesso e proveniência:** "Fundamentals" e Wilkins vieram de um espelho com o texto dos slides. Os PDFs de Iwata não foram necessários: abri páginas oficiais da Nintendo. A busca atribuía o capítulo de *Game AI Pro* ao editor; o **PDF e o índice oficial confirmam Eric Martel**. Parte das consultas ao OpenAlex teve limite de acesso (429), então não concluo que não existam outros estudos.
- **Antigas ou disputadas:** a advertência de 2005 sobre cerca de 90° e o relato de armas de 2011 são antigos. FOV, pull-in, shake 3D, colisão por volume e controle automático têm divergências reais, mantidas acima. Patentes precisam de verificação jurídica atual.
