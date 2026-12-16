# Tópicos do desenvolvimento de jogos

Numerei tudo para facilitar a referência depois (ex.: "3.4"). Alguns temas aparecem em mais de uma área porque são vistos de ângulos diferentes: IA, por exemplo, tem um lado de design e outro de programação.

## PARTE A: DESIGN

### 1. Fundamentos e teoria
- **1.1 Teoria dos jogos e do lúdico:** definições de jogo, círculo mágico, ludologia e narratologia, game studies
- **1.2 Frameworks:** MDA, DDE, tétrade elementar, lentes de design, atomic design, loops e arcos
- **1.3 Psicologia do jogador:** motivação intrínseca e extrínseca, autodeterminação, flow, recompensas, vieses cognitivos, carga cognitiva
- **1.4 Perfis de jogadores:** Bartle, Quantic Foundry, personas, casual, midcore e hardcore
- **1.5 Tipos de diversão:** 8 tipos de diversão (MDA), 4 Keys 2 Fun, teoria da diversão (Koster)
- **1.6 Gêneros e subgêneros:** convenções, hibridização, expectativas do público
- **1.7 História dos jogos:** gerações, marcos, movimentos, preservação
- **1.8 Análise crítica:** desconstrução, engenharia reversa de design, crítica
- **1.9 Teoria matemática dos jogos:** equilíbrio de Nash, dilemas, soma zero, estratégias dominantes

### 2. Game design geral
- **2.1 Ideação:** brainstorming, high concept, pilares, fantasia do jogador, USP, referências
- **2.2 Loops:** core loop, meta loop, loops de curto, médio e longo prazo
- **2.3 Regras e objetivos:** condições de vitória e derrota, restrições, conflito, metas explícitas e implícitas
- **2.4 Escolha e agência:** decisões significativas, risco e recompensa, trade-offs, consequências
- **2.5 Desafio:** curva de dificuldade, dificuldade dinâmica, modos de dificuldade, maestria
- **2.6 Falha e punição:** morte, checkpoints, permadeath, perda de progresso, frustração
- **2.7 Feedback e recompensa:** tipos, cronogramas, reforço
- **2.8 Aleatoriedade:** input e output randomness, pity systems, aleatoriedade percebida
- **2.9 Informação:** perfeita e imperfeita, oculta, fog of war, legibilidade
- **2.10 Emergência:** sistemas emergentes, sandbox, interações sistêmicas, immersive sim
- **2.11 Ritmo:** tensão e alívio, curva de interesse, duração de sessão
- **2.12 Onboarding:** tutoriais, FTUE, ensino implícito, introdução gradual de mecânicas
- **2.13 Rejogabilidade:** New Game+, variação, rotas, desafios, colecionáveis
- **2.14 Documentação:** one-pager, pitch doc, GDD, wiki, fluxogramas, especificação de features

### 3. Design de mecânicas e sistemas
- **3.1 Systems design:** recursos, fontes e drenos, loops de feedback positivos e negativos, dependências
- **3.2 Economia:** moedas, inflação, lojas, comércio, sinks e faucets, economia entre jogadores
- **3.3 Progressão:** XP, níveis, árvores de habilidades, desbloqueios, metaprogressão, prestígio
- **3.4 Balanceamento:** curvas de custo, DPS e TTK, intransitividade, counters, metagame, simulações, planilhas
- **3.5 Itens:** loot, drop tables, raridade, inventário, equipamentos, durabilidade, afixos
- **3.6 Crafting e construção:** receitas, coleta, upgrades, base building
- **3.7 Personagens e classes:** atributos, arquétipos, builds, sinergias, kits, customização
- **3.8 Quests:** principais, secundárias, procedurais, eventos dinâmicos, objetivos
- **3.9 Puzzles:** lógicos, espaciais, físicos, ambientais, dicas, momento "eureka"
- **3.10 Simulação:** sobrevivência, clima, ecossistemas, gestão, agricultura, reputação
- **3.11 Sistemas sociais:** relacionamentos, facções, moralidade, diálogo como mecânica
- **3.12 Furtividade e exploração:** percepção, visibilidade, ruído, descoberta, gating, fast travel
- **3.13 Mecânicas por gênero:** plataforma, corrida, esporte, ritmo, cartas e deckbuilding, tower defense, RTS, 4X, roguelike e roguelite, RPG, luta, FPS/TPS, terror, idle, visual novel, metroidvania, MOBA, battle royale, party, educativo

### 4. Combate e encontros
- **4.1 Combate corpo a corpo:** hitboxes e hurtboxes, frame data, combos, cancelamentos, parry, esquiva, stagger
- **4.2 Combate à distância:** gunplay, recuo, dispersão, hitscan e projéteis, aim assist
- **4.3 Combate por turnos e tático:** iniciativa, economia de ações, grid, posicionamento, cobertura
- **4.4 Habilidades e status:** cooldowns, buffs e debuffs, elementos, crowd control, aggro
- **4.5 Inimigos:** arquétipos, telegraphing, fraquezas, sinergia entre grupos
- **4.6 Chefes:** fases, padrões, arenas, clímax, teste de habilidades
- **4.7 Encontros:** composição, ondas, ritmo, espaço, spawns, dificuldade

### 5. Game feel e 3Cs
- **5.1 Personagem:** locomoção, aceleração, pulo, peso, gravidade
- **5.2 Câmera:** 1ª e 3ª pessoa, isométrica, lateral, top-down, colisão, enquadramento, lock-on
- **5.3 Controles:** mapeamento, responsividade, latência, zonas mortas, toque, gestos
- **5.4 Assistências:** coyote time, input buffering, correção de borda, magnetismo
- **5.5 Juice:** hit stop, screen shake, squash and stretch, partículas, som, vibração e háptica

### 6. Level design
- **6.1 Planejamento:** objetivos, beat charts, mapas no papel, bubble diagrams, métricas
- **6.2 Blockout:** greybox, escala, iteração, teste de fluxo
- **6.3 Layout:** linear, hub, aberto, não linear, loops, atalhos, lock and key, backtracking
- **6.4 Orientação:** landmarks, linhas de visão, iluminação, cor, affordances, sinalização
- **6.5 Composição espacial:** arquitetura, verticalidade, prospect-refuge, espaço negativo, enquadramento
- **6.6 Ritmo da fase:** introdução, desenvolvimento, variação e conclusão, picos e pausas
- **6.7 Fases multiplayer:** simetria, rotas, chokepoints, spawns, objetivos, equilíbrio
- **6.8 Narrativa ambiental:** storytelling por cenário, vinhetas, pistas
- **6.9 Scripting de fase:** gatilhos, eventos, portas, sequências, checkpoints
- **6.10 Segredos e recompensas:** colecionáveis, áreas ocultas, rotas opcionais
- **6.11 Level design procedural:** salas modulares, regras, seeds, validação
- **6.12 Finalização:** set dressing, passagem para a arte, colisão, otimização, softlocks

### 7. World design e worldbuilding
- **7.1 Geografia:** biomas, clima, topografia, cartografia, escala
- **7.2 Sociedade:** culturas, religiões, política, economia, idiomas, costumes
- **7.3 História e lore:** cronologia, mitologia, facções, conflitos, bíblia do mundo
- **7.4 Regras do mundo:** magia, tecnologia, física, limites, coerência
- **7.5 Ecologia:** fauna, flora, cadeias alimentares, recursos
- **7.6 Estrutura do mundo:** mundo aberto, hubs, regiões, interconexão, gating, densidade de conteúdo
- **7.7 Pontos de interesse:** cidades, masmorras, distribuição, distância, descoberta
- **7.8 Mundo vivo:** rotinas de NPCs, dia e noite, eventos, persistência, reação ao jogador

### 8. Narrative design e roteiro
- **8.1 Estrutura:** três atos, jornada do herói, kishōtenketsu, episódica, não linear
- **8.2 Narrativa interativa:** ramificações, branch and bottleneck, storylets, finais múltiplos, estado narrativo
- **8.3 Personagens:** arcos, motivações, voz, relações, antagonistas, companheiros
- **8.4 Diálogos:** árvores, barks, conversas sistêmicas, escolhas, tom
- **8.5 Gameplay e história:** dissonância ludonarrativa, narrativa emergente, mecânica como metáfora
- **8.6 Formatos de entrega:** cutscenes, documentos, áudio, descrições de itens, ambiente
- **8.7 Temas e tom:** premissa, gênero, humor, subtexto, simbolismo
- **8.8 Produção narrativa:** roteiro, storyboards, bíblia de personagens, revisão, consultoria cultural
- **8.9 Ferramentas:** Twine, ink, Yarn Spinner, articy:draft

### 9. UX, UI e acessibilidade
- **9.1 Pesquisa de UX:** personas, jornadas, testes de usabilidade, heurísticas, entrevistas
- **9.2 Arquitetura da informação:** menus, navegação, fluxos, hierarquia
- **9.3 UI visual:** layout, tipografia, ícones, cores, grids, sistema de design
- **9.4 HUD:** diegética, não diegética, espacial e meta, minimapa, indicadores, dano
- **9.5 Telas:** menu, pausa, inventário, loja, mapa, configurações, loading, créditos
- **9.6 Interação:** foco, navegação por gamepad, mouse e toque, estados, microinterações
- **9.7 Prototipagem:** wireframes, mockups, protótipos interativos, motion de UI
- **9.8 Adaptação:** resoluções, proporções, safe areas, escala, textos longos
- **9.9 Acessibilidade visual:** daltonismo, contraste, tamanho de texto, narração, leitor de tela
- **9.10 Acessibilidade auditiva:** legendas, closed captions, indicadores visuais, áudio mono
- **9.11 Acessibilidade motora:** remapeamento, hold e toggle, uma mão, controles adaptativos
- **9.12 Acessibilidade cognitiva e de segurança:** lembretes, simplificação, dificuldade, enjoo de movimento, fotossensibilidade

### 10. Multiplayer, social e competitivo (design)
- **10.1 Modos:** cooperativo, competitivo, assimétrico, assíncrono, local, online, massivo
- **10.2 Matchmaking:** MMR, Elo, Glicko, rankings, filas, party, bots
- **10.3 Social:** guildas, amigos, chat, pings, emotes, comércio, espectador
- **10.4 Competitivo:** ranqueadas, temporadas, esports, replays, integridade
- **10.5 Comportamento:** toxicidade, griefing, denúncias, moderação, incentivos pró-sociais
- **10.6 UGC:** editores, mods, compartilhamento, curadoria, economia de criadores

## PARTE B: ARTE, ANIMAÇÃO E ÁUDIO

### 11. Direção de arte e fundamentos visuais
- **11.1 Fundamentos:** desenho, anatomia, perspectiva, forma, valor, cor, luz, composição
- **11.2 Direção de arte:** pilares visuais, moodboards, style guide, coerência, legibilidade
- **11.3 Estilos:** realista, estilizado, pixel art, low poly, cel shading, voxel, pintura à mão, retrô
- **11.4 Linguagem visual:** shape language, silhuetas, contraste, paletas, semiótica
- **11.5 Concept art:** personagens, criaturas, ambientes, props, veículos, armas, key art, turnarounds
- **11.6 Storyboard e previs:** storyboards, color scripts, animatics

### 12. Arte 2D
- **12.1 Sprites:** pixel art, vetorial, pintura digital, sprite sheets, atlas
- **12.2 Cenários:** tilesets, autotiling, parallax, backgrounds, camadas
- **12.3 Ilustração:** retratos, cartas, splash art, capas
- **12.4 Arte para 2D dinâmico:** normal maps, luz 2D, partes para rig
- **12.5 Técnica:** resolução, pixels por unidade, filtragem, compressão, pixel perfect

### 13. Arte 3D
- **13.1 Modelagem:** poligonal, hard surface, orgânica, NURBS, CAD, modular, kitbashing
- **13.2 Escultura:** high poly, detalhes, criaturas, roupas
- **13.3 Otimização:** topologia, retopologia, orçamento de polígonos, LODs, malhas de colisão
- **13.4 UV e bake:** unwrap, densidade de texels, UDIM, trim sheets, atlas, baking de normal e AO
- **13.5 Texturas e materiais:** PBR, materiais procedurais, pintura à mão, decals, tileables
- **13.6 Personagens:** corpo, rosto, cabelo, roupas, customização, blend shapes
- **13.7 Ambientes:** terreno, vegetação, arquitetura, props, skybox, set dressing
- **13.8 Veículos e armas:** peças móveis, interiores, visão em 1ª pessoa, danos
- **13.9 Captura:** fotogrametria, escaneamento 3D, limpeza, gaussian splatting

### 14. Iluminação, VFX e cinematografia
- **14.1 Iluminação:** direta, indireta, baked, em tempo real, volumétrica, atmosfera, orientação
- **14.2 Pós-processamento:** color grading, bloom, exposição, profundidade de campo, motion blur
- **14.3 VFX:** partículas, flipbooks, malhas, trails, shaders, simulações
- **14.4 Categorias de VFX:** combate, magia, clima, fogo, fumaça, água, destruição, UI
- **14.5 Cinematografia:** enquadramento, lentes, movimento, edição, continuidade
- **14.6 Cutscenes:** em tempo real, pré-renderizadas, sequenciadores, QTEs, transições

### 15. Animação e rigging
- **15.1 Princípios:** 12 princípios, timing, spacing, poses, peso, antecipação
- **15.2 Animação 2D:** quadro a quadro, esquelética, cutout, deformação
- **15.3 Animação 3D:** keyframe, ciclos, ataques, criaturas, 1ª pessoa, veículos
- **15.4 Rigging:** esqueleto, skinning, controles, IK e FK, rig facial, retargeting
- **15.5 Captura:** mocap corporal, facial e de mãos, performance capture, limpeza
- **15.6 Animação em jogo:** máquinas de estado, blend trees, camadas, root motion, eventos
- **15.7 Técnicas avançadas:** motion matching, motion warping, animação procedural, active ragdoll, full-body IK
- **15.8 Animação facial:** lip sync, expressões, olhar
- **15.9 Simulação secundária:** roupas, cabelo, jiggle, corpos moles

### 16. Arte técnica
- **16.1 Shaders:** HLSL, GLSL, shader graphs, vertex, fragment e compute
- **16.2 Pipeline de arte:** importação, exportação, nomenclatura, validação, automação
- **16.3 Ferramentas:** scripts para DCC, plugins, ferramentas no editor
- **16.4 Conteúdo procedural:** Houdini, geometry nodes, scattering, geradores
- **16.5 Desempenho visual:** draw calls, overdraw, memória, instancing, custo de shaders

### 17. Áudio
- **17.1 Direção de áudio:** identidade sonora, pilares, referências, spotting
- **17.2 Sound design:** síntese, foley, gravação de campo, camadas, ambiências, UI, armas, criaturas
- **17.3 Música:** composição, harmonia, temas, leitmotifs, orquestração, produção
- **17.4 Música adaptativa:** camadas verticais, sequenciamento horizontal, stingers, transições
- **17.5 Voz:** elenco, direção, gravação, edição, diálogos, barks, locução localizada
- **17.6 Implementação:** Wwise, FMOD, áudio da engine, eventos, parâmetros, buses
- **17.7 Espacialização:** atenuação, oclusão, obstrução, reverb, HRTF, surround, ambisonics
- **17.8 Mixagem e masterização:** ducking, HDR audio, loudness, faixa dinâmica
- **17.9 Programação de áudio:** DSP, áudio procedural, streaming, vozes, latência
- **17.10 Silêncio e significado:** feedback, tensão, legibilidade, foco

## PARTE C: PROGRAMAÇÃO E TECNOLOGIA

### 18. Fundamentos de computação
- **18.1 Linguagens:** C++, C#, GDScript, Lua, Python, Rust, JavaScript e TypeScript, Java, Kotlin, Swift, scripting visual
- **18.2 Algoritmos e estruturas de dados:** complexidade, grafos, árvores, hash, ordenação, particionamento espacial
- **18.3 Paradigmas:** orientado a objetos, funcional, orientado a dados, orientado a eventos
- **18.4 Sistemas:** memória, cache, CPU, GPU, threads, sincronização, sistemas operacionais
- **18.5 Boas práticas:** código limpo, SOLID, refatoração, revisão, depuração, documentação

### 19. Matemática e física
- **19.1 Álgebra linear:** vetores, matrizes, produto escalar e vetorial, transformações
- **19.2 Rotação:** ângulos de Euler, quaternions, gimbal lock, slerp
- **19.3 Geometria e trigonometria:** interseções, raycasting, espaços de coordenadas, projeções
- **19.4 Curvas:** Bézier, splines, easing, interpolação
- **19.5 Cálculo e métodos numéricos:** integração, Euler, Verlet, Runge-Kutta, ponto flutuante
- **19.6 Probabilidade e estatística:** distribuições, RNG, seeds, ruído, simulação
- **19.7 Física:** cinemática, dinâmica, forças, atrito, colisões, impulsos
- **19.8 Colisão:** AABB, OBB, SAT, GJK, EPA, broad e narrow phase, detecção contínua, camadas
- **19.9 Simulações:** corpos rígidos e moles, juntas, ragdolls, veículos, fluidos, tecidos, destruição
- **19.10 Determinismo:** fixed timestep, ponto fixo, reprodutibilidade

### 20. Engines e arquitetura
- **20.1 Engines e frameworks:** Unity, Unreal, Godot, GameMaker, Construct, Defold, Bevy, MonoGame, LÖVE, Phaser, raylib, SDL
- **20.2 Escolha da engine:** licenças, plataformas, equipe, custo, necessidades
- **20.3 Desenvolvimento de engine:** game loop, plataforma, renderer, áudio, input, física, editor
- **20.4 Objetos e cenas:** scene graph, entidades, componentes, ECS, prefabs, ciclo de vida
- **20.5 Padrões:** state, observer, command, factory, object pool, service locator, event bus, injeção de dependência
- **20.6 Dados e recursos:** data-driven design, serialização, carregamento assíncrono, referências, hot reload
- **20.7 Streaming:** níveis, mundos grandes, floating origin, chunks
- **20.8 Estrutura do projeto:** módulos, plugins, convenções, separação entre lógica e apresentação

### 21. Programação de gameplay e sistemas
- **21.1 Gameplay:** controladores, câmera, combate, habilidades, interações, armas, veículos
- **21.2 Estados:** FSM, HSM, statecharts, gerenciamento de partida
- **21.3 Input:** dispositivos, ações, buffering, remapeamento, hot-plug, gestos
- **21.4 Save e load:** formatos, versionamento, migração, autosave, nuvem, corrupção
- **21.5 Sistemas de conteúdo:** inventário, quests, diálogos, crafting, estatísticas, conquistas
- **21.6 UI:** binding, MVC e MVVM, layout, localização, virtualização de listas
- **21.7 Tempo:** delta time, pausa, câmera lenta, timers, rewind, replay
- **21.8 Scripting e modding:** linguagens embarcadas, APIs, sandboxing, carregamento de mods

### 22. Inteligência artificial
- **22.1 Navegação:** A*, Dijkstra, navmesh, flow fields, waypoints, desvio de obstáculos
- **22.2 Movimento:** steering, flocking, formações, multidões
- **22.3 Decisão:** FSM, behavior trees, utility AI, GOAP, HTN
- **22.4 Percepção e memória:** visão, audição, blackboards, conhecimento compartilhado
- **22.5 IA tática:** cobertura, influence maps, esquadrões, coordenação, consultas espaciais
- **22.6 IA para jogos de tabuleiro e estratégia:** minimax, poda alfa-beta, MCTS, planejamento econômico
- **22.7 IA diretora:** ritmo, spawns, dificuldade adaptativa
- **22.8 Aprendizado de máquina:** aprendizado por reforço e por imitação, redes neurais, bots de teste
- **22.9 IA generativa:** diálogo, assets, código, NPCs, controle de qualidade, direitos e ética

### 23. Geração procedural
- **23.1 Ruído e terreno:** Perlin, simplex, Worley, fractais, erosão, biomas
- **23.2 Masmorras e mapas:** BSP, autômatos celulares, random walk, grafos, Voronoi
- **23.3 Restrições e gramáticas:** Wave Function Collapse, L-systems, shape grammars, constraint solving
- **23.4 Conteúdo:** itens, inimigos, quests, histórias, cidades, vegetação, música
- **23.5 Controle:** seeds, autoria, métricas, variedade, validação de jogabilidade

### 24. Computação gráfica
- **24.1 Pipeline:** rasterização, estágios da GPU, buffers, depth, stencil, blending
- **24.2 APIs:** Direct3D, Vulkan, Metal, OpenGL, WebGL, WebGPU
- **24.3 Arquiteturas:** forward, forward+, deferred, tile-based, render graphs, GPU-driven
- **24.4 Materiais:** BRDF, PBR, subsurface scattering, transparência, renderização não fotorrealista
- **24.5 Luz e sombras:** shadow maps, cascatas, iluminação global, probes, lightmaps, AO, reflexos
- **24.6 Ray tracing:** path tracing, estruturas de aceleração, denoising, renderização híbrida
- **24.7 Geometria:** tessellation, mesh shaders, geometria virtualizada, LOD, instancing, culling
- **24.8 Imagem:** anti-aliasing, upscaling, frame generation, HDR, tone mapping
- **24.9 Técnicas especializadas:** água, céu, nuvens, terreno, cabelo, voxels, SDF, renderização 2D

### 25. Redes e backend
- **25.1 Fundamentos:** TCP, UDP, WebSocket, WebRTC, latência, jitter, perda de pacotes, NAT
- **25.2 Topologias:** P2P, listen server, servidor dedicado, relay
- **25.3 Sincronização:** replicação, RPCs, snapshots, lockstep, rollback, autoridade
- **25.4 Compensação:** predição, reconciliação, interpolação, extrapolação, lag compensation
- **25.5 Otimização:** tick rate, área de interesse, delta compression, quantização
- **25.6 Serviços:** autenticação, lobbies, matchmaking, leaderboards, inventário, chat, presença
- **25.7 Infraestrutura:** bancos de dados, APIs, nuvem, contêineres, escalonamento, regiões, monitoramento
- **25.8 MMO:** shards, instâncias, zonas, persistência, transações, concorrência
- **25.9 Plataforma cruzada:** crossplay, cross-save, contas vinculadas, compatibilidade de versões
- **25.10 Operação online:** testes de carga, filas, reconexão, recuperação de desastres, encerramento de serviços

### 26. Segurança
- **26.1 Anti-cheat:** validação no servidor, detecção, proteção do cliente, banimentos
- **26.2 Proteção:** criptografia, DRM, antipirataria, integridade de saves, ofuscação
- **26.3 Serviços:** autorização, segredos, mitigação de DDoS, rate limiting, correção de vulnerabilidades
- **26.4 Fraude:** bots, roubo de contas, duplicação de itens, chargebacks, RMT

### 27. Otimização
- **27.1 Profiling:** CPU, GPU, memória, frame time, gargalos, benchmarks
- **27.2 CPU:** cache, multithreading, job systems, SIMD, frequência de atualização
- **27.3 GPU:** batching, culling, fill rate, shaders, resolução dinâmica
- **27.4 Memória:** alocadores, pooling, garbage collection, vazamentos, fragmentação
- **27.5 Armazenamento:** loading, streaming, compressão, tamanho de build e patches
- **27.6 Estabilidade:** frame pacing, stutter, compilação de shaders, bateria, temperatura
- **27.7 Escalabilidade:** níveis de qualidade, requisitos mínimos, orçamentos por plataforma

### 28. Ferramentas, pipeline e DevOps
- **28.1 Ferramentas internas:** editores de fase, quests, diálogos e dados, consoles de debug, cheats
- **28.2 Controle de versão:** Git, Git LFS, Perforce, Unity Version Control, branches, file locking
- **28.3 Pipeline de assets:** importação, processamento, cooking, empacotamento, validação, cache
- **28.4 CI/CD:** builds automáticas, testes, assinatura, distribuição, versionamento
- **28.5 Diagnóstico:** logs, crash reports, símbolos, telemetria técnica
- **28.6 Atualizações:** patches, DLC, hotfixes, feature flags, configuração remota, rollback

### 29. Plataformas
- **29.1 PC:** Windows, Linux, macOS, variedade de hardware, launchers, PCs portáteis
- **29.2 Consoles:** devkits, SDKs, certificação, requisitos técnicos, conquistas, suspensão
- **29.3 Mobile:** Android, iOS, toque, bateria, fragmentação, notificações, interrupções
- **29.4 Web:** HTML5, WebAssembly, navegadores, carregamento, portais
- **29.5 VR, AR e MR:** locomoção, conforto, rastreamento, mãos, áreas físicas, computação espacial
- **29.6 Outras:** cloud gaming, arcade, smart TVs, jogos em redes sociais, wearables, hardware retrô, controles alternativos
- **29.7 Portabilidade:** abstrações, adaptação de controles e UI, desempenho, recursos de cada plataforma

## PARTE D: QUALIDADE, PESQUISA E DADOS

### 30. QA e testes
- **30.1 Planejamento:** estratégia, planos, casos, matriz de dispositivos, critérios de aceite
- **30.2 Testes manuais:** funcional, exploratório, regressão, smoke, ad hoc, destrutivo
- **30.3 Testes automatizados:** unitários, integração, ponta a ponta, visuais, bots, soak tests
- **30.4 Testes especializados:** compatibilidade, desempenho, rede, localização, acessibilidade, segurança, saves, compras
- **30.5 Bugs:** reprodução, severidade, prioridade, triagem, rastreamento, verificação
- **30.6 Certificação:** conformidade, requisitos das lojas, submissão, correção de reprovações

### 31. Playtests e pesquisa com jogadores
- **31.1 Formatos:** interno, kleenex, presencial, remoto, alfa e beta fechados e abertos
- **31.2 Métodos:** observação, think-aloud, entrevistas, questionários, diários, biometria, eye tracking
- **31.3 Condução:** recrutamento, roteiro, hipóteses, vieses, consentimento, confidencialidade
- **31.4 Análise:** padrões, priorização, recomendações, nova iteração

### 32. Analytics
- **32.1 Telemetria:** eventos, taxonomia, coleta, qualidade, privacidade
- **32.2 Métricas:** DAU, MAU, retenção, churn, duração de sessão, conversão, ARPU, ARPDAU, LTV, CPI, ROAS
- **32.3 Análises:** funis, coortes, segmentação, heatmaps, progressão, economia, previsão
- **32.4 Experimentos:** testes A/B, significância, causalidade, métricas de segurança
- **32.5 Comunicação:** dashboards, relatórios, decisões, limites dos dados, uso ético

## PARTE E: PRODUÇÃO E EQUIPE

### 33. Produção e gestão
- **33.1 Etapas:** conceito, pré-produção, produção, alfa, beta, gold, lançamento, pós-lançamento
- **33.2 Prototipagem:** papel, digital, hipóteses, vertical slice, horizontal slice, MVP, game jams
- **33.3 Métodos:** Scrum, Kanban, waterfall, híbridos, milestones, stage gates
- **33.4 Planejamento:** roadmap, backlog, estimativas, dependências, cronograma, capacidade
- **33.5 Escopo:** priorização, cortes, feature creep, definição de pronto
- **33.6 Riscos e orçamento:** custos, contingência, burn rate, dívida técnica, cancelamento
- **33.7 Terceirização:** briefing, contratos, revisão de assets, co-desenvolvimento, integração
- **33.8 Comunicação:** documentação, reuniões, aprovações, ferramentas, retrospectivas, post-mortems

### 34. Equipe, liderança e carreira
- **34.1 Funções:** design, programação, arte, animação, áudio, narrativa, produção, QA, dados, marketing, operações
- **34.2 Liderança:** visão criativa, feedback, delegação, decisões, conflitos, mentoria
- **34.3 Pessoas:** contratação, onboarding, avaliação, cultura, diversidade e inclusão, trabalho remoto
- **34.4 Saúde e trabalho:** crunch, burnout, ergonomia, direitos trabalhistas, sindicatos
- **34.5 Carreira:** portfólio, currículo, entrevistas, networking, especialização, freelancing, desenvolvimento solo
- **34.6 Aprendizado:** cursos, comunidades, game jams, conferências, pesquisa acadêmica

## PARTE F: NEGÓCIOS, LANÇAMENTO E OPERAÇÃO

### 35. Negócios e publicação
- **35.1 Mercado:** público, concorrentes, tendências, posicionamento, projeção de vendas, viabilidade
- **35.2 Estúdio:** modelo de negócio, formalização, finanças, contabilidade, impostos, seguros, sociedade
- **35.3 Financiamento:** recursos próprios, editais, incentivos, investidores, publishers, crowdfunding, acordos com plataformas
- **35.4 Pitch:** deck, demo, orçamento, negociação, reuniões
- **35.5 Publicação:** publisher ou autopublicação, divisão de receita, recoup, marcos, exclusividade
- **35.6 Distribuição:** Steam, Epic, GOG, itch.io, lojas mobile e de consoles, assinaturas, mídia física
- **35.7 Licenciamento:** franquias, merchandising, adaptações, parcerias, transmídia

### 36. Monetização
- **36.1 Modelos:** premium, free-to-play, freemium, assinatura, acesso antecipado, arcade
- **36.2 Produtos:** DLC, expansões, cosméticos, moedas, passes, pacotes, loot boxes, gacha
- **36.3 Publicidade:** recompensada, intersticial, banners, in-game, mediação
- **36.4 Preço:** preços regionais, descontos, bundles, elasticidade, reembolsos
- **36.5 Ética:** dark patterns, pay-to-win, transparência, gastos excessivos, proteção de menores

### 37. Marketing e comunidade
- **37.1 Estratégia:** posicionamento, marca, público, mensagem, calendário, orçamento
- **37.2 Página da loja:** capsule art, screenshots, descrição, tags, ASO, wishlists, conversão
- **37.3 Materiais:** trailers, GIFs, key art, demos, press kit, site, devlogs
- **37.4 Divulgação:** imprensa, criadores, redes sociais, e-mail, eventos, festivais, premiações
- **37.5 Aquisição paga:** campanhas, criativos, segmentação, atribuição, soft launch
- **37.6 Comunidade:** Discord, fóruns, moderação, feedback, embaixadores, gestão de crises
- **37.7 Lançamento:** data, embargo, chaves, preço, checklist, plantão, análise de resultados

### 38. Live ops e pós-lançamento
- **38.1 Conteúdo:** temporadas, eventos, desafios, colaborações, cadência
- **38.2 Manutenção:** patches, balanceamento, compatibilidade, patch notes, incidentes
- **38.3 Atendimento:** suporte, FAQ, reembolsos, recuperação de contas, avaliações
- **38.4 Retenção:** CRM, notificações, reativação, recompensas, programas de fidelidade
- **38.5 Ciclo de vida:** expansões, ports, remasters, remakes, sequências, sunset, preservação

### 39. Localização e culturalização
- **39.1 Internacionalização:** Unicode, fontes, plurais, gênero, variáveis, escrita RTL, formatos regionais
- **39.2 Tradução:** glossário, contexto, guia de estilo, memória de tradução, transcriação
- **39.3 Áudio:** legendas, dublagem, sincronização, direção
- **39.4 Culturalização:** símbolos, história, humor, sensibilidades, censura
- **39.5 LQA:** revisão linguística, funcional e visual, pseudolocalização

### 40. Direito, regulação e ética
- **40.1 Propriedade intelectual:** direitos autorais, marcas, patentes, segredos comerciais, registro
- **40.2 Contratos:** cessão de direitos, NDA, freelancers, publishers, músicos, atores
- **40.3 Licenças:** engines, middleware, fontes, assets, música, código aberto, Creative Commons
- **40.4 Termos:** EULA, termos de uso, política de privacidade, regras de UGC e streaming
- **40.5 Privacidade:** LGPD, GDPR, COPPA, consentimento, retenção e exclusão de dados
- **40.6 Classificação indicativa:** ClassInd, IARC, ESRB, PEGI, CERO, USK
- **40.7 Regulação:** direito do consumidor, ECA e proteção de menores, loot boxes, apostas, publicidade, acessibilidade, exportação
- **40.8 Ética:** representação, violência, vício, uso de dados, IA, impacto psicológico
- **40.9 Sustentabilidade:** consumo de energia, hardware, servidores, mídia física

## PARTE G: ÁREAS ESPECIALIZADAS

### 41. Jogos com finalidades ou formatos específicos
- **41.1 Serious games:** treinamento, simulação, saúde, defesa, pesquisa
- **41.2 Educação:** objetivos pedagógicos, avaliação, aprendizagem baseada em jogos
- **41.3 Gamificação:** motivação, sistemas de pontos, aplicações fora dos jogos
- **41.4 Jogos analógicos:** tabuleiro, cartas, RPG de mesa, manuais, componentes, impressão, print and play
- **41.5 Jogos físicos e pervasivos:** ARG, geolocalização, escape rooms, LARP, instalações
- **41.6 Advergames e newsgames:** marcas, jornalismo, persuasão, impacto social
- **41.7 Jogos infantis:** desenvolvimento cognitivo, segurança, controles, participação dos responsáveis
- **41.8 Jogos artísticos e experimentais:** autoria, expressão, interfaces alternativas, jogos poéticos
- **41.9 Jogos baseados em blockchain:** ativos digitais, carteiras, economia, riscos, regulação
- **41.10 Fan games, mods e emulação:** comunidades, ferramentas, preservação, limites legais

---

São **41 áreas** com centenas de subtópicos. Nenhuma lista consegue ser literalmente completa, porque a área não tem fronteiras fixas e quase todo item pode ser subdividido, mas esta cobre as principais disciplinas, da ideia ao pós-lançamento.

**Qual é o próximo passo?** Se a ideia for levar isso para o GitHub, posso usar essa numeração como estrutura de pastas.
