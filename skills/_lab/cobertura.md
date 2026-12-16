# Cobertura dos 260 subtópicos

O texto completo de cada subtópico está em `pesquisa/notas/Escopo das skills de jogos para Roblox.md`.

- **Destino:** skill ou referência (pode ter mais de um), ou "a IA já faz bem", só com teste.
- **Provisório:** hipótese de `plano-colecao.md`, feita antes da pesquisa. Trocar pelo destino real depois de ler as notas.
- **Evidência:** arquivo de notas e seção. Se algo não foi encontrado, escrever a lacuna.
- **Estado:** a pesquisar → pesquisado → escrito → verificado. Use **lacuna** se faltar algo.

## 1. Fundamentos e jogador

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 1.1 Teoria dos jogos e do lúdico | provisório: game-analysis | | a pesquisar |
| 1.2 Frameworks | provisório: game-analysis | | a pesquisar |
| 1.3 Psicologia do jogador | provisório: game-analysis | | a pesquisar |
| 1.4 Perfis de jogadores | provisório: game-analysis | | a pesquisar |
| 1.5 Tipos de diversão | provisório: game-analysis | | a pesquisar |
| 1.6 Gêneros e subgêneros | provisório: game-concept, game-analysis | | a pesquisar |
| 1.7 História dos jogos | provisório: game-analysis | | a pesquisar |
| 1.8 Análise crítica | provisório: game-analysis | | a pesquisar |

## 2. Game design, protótipo e escopo

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 2.1 Ideação | provisório: game-concept | | a pesquisar |
| 2.2 Loops | provisório: game-concept | | a pesquisar |
| 2.3 Regras e objetivos | provisório: gameplay-design | | a pesquisar |
| 2.4 Escolha e agência | provisório: gameplay-design | | a pesquisar |
| 2.5 Desafio | provisório: gameplay-design | | a pesquisar |
| 2.6 Falha e punição | provisório: gameplay-design | | a pesquisar |
| 2.7 Feedback e recompensa | provisório: gameplay-design | | a pesquisar |
| 2.8 Aleatoriedade | provisório: gameplay-design | | a pesquisar |
| 2.9 Informação | provisório: gameplay-design | | a pesquisar |
| 2.10 Emergência | provisório: gameplay-design | | a pesquisar |
| 2.11 Ritmo | provisório: gameplay-design | | a pesquisar |
| 2.12 Onboarding | provisório: game-onboarding | | a pesquisar |
| 2.13 Rejogabilidade | provisório: gameplay-design | | a pesquisar |
| 2.14 Documentação | provisório: game-concept | | a pesquisar |
| 33.2 Prototipagem | provisório: game-concept | | a pesquisar |
| 33.5 Escopo | provisório: game-concept | | a pesquisar |

## 3. Mecânicas, sistemas e balanceamento

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 1.9 Teoria matemática dos jogos | provisório: game-balance | | a pesquisar |
| 3.1 Systems design | provisório: game-economy | | a pesquisar |
| 3.2 Economia | provisório: game-economy | | a pesquisar |
| 3.3 Progressão | provisório: game-economy | | a pesquisar |
| 3.4 Balanceamento | provisório: game-balance | | a pesquisar |
| 3.5 Itens | provisório: game-economy | | a pesquisar |
| 3.6 Crafting e construção | provisório: game-economy | | a pesquisar |
| 3.7 Personagens e classes | provisório: game-balance | | a pesquisar |
| 3.8 Quests | provisório: quest-design | | a pesquisar |
| 3.9 Puzzles | provisório: puzzle-design | | a pesquisar |
| 3.10 Simulação | provisório: gameplay-design | | a pesquisar |
| 3.11 Sistemas sociais | provisório: quest-design | | a pesquisar |
| 3.12 Furtividade e exploração | provisório: gameplay-design | | a pesquisar |
| 3.13 Mecânicas por gênero | provisório: gameplay-design | | a pesquisar |

## 4. Combate e encontros

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 4.1 Combate corpo a corpo | provisório: combat-design | | a pesquisar |
| 4.2 Combate à distância | provisório: combat-design | | a pesquisar |
| 4.3 Combate por turnos e tático | provisório: combat-design | | a pesquisar |
| 4.4 Habilidades e status | provisório: combat-design | | a pesquisar |
| 4.5 Inimigos | provisório: encounter-design | | a pesquisar |
| 4.6 Chefes | provisório: encounter-design | | a pesquisar |
| 4.7 Encontros | provisório: encounter-design | | a pesquisar |

## 5. Game feel, câmera e controles

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 5.1 Personagem | player-movement (base, com mapa sensação → técnicas e contextos de combate, stealth, terror e cozy como hipóteses) + movimento-plataforma-3d, movimento-traversal e movimento-competitivo | Notas 01, 05, 07 e 09. Lacunas: combate (tópico 4), stealth 3D, cozy, wall run e mantle no Roblox | rascunho conferido em 04/12 (sem teste com modelos ou no Studio) |
| 5.2 Câmera | camera-base + camera-primeira-pessoa, camera-terceira-pessoa, camera-lock-on, camera-2d-lateral, camera-top-down-isometrica e camera-fixa-trilho, cada uma com sensação → técnicas e `roblox.md` | Notas 02, 05, 06 e 09. Lacunas: lock-on de soulslike, câmera 2D de precisão e metroidvania, comédia e cozy, números por gênero | rascunho conferido em 04/12 (sem teste com modelos ou no Studio) |
| 5.3 Controles | game-controls (base: mapeamento, latência, amostragem, diagnóstico) + controles-gamepad, controles-mouse-teclado, controles-toque e controles-gyro, cada uma com sensação → técnicas e `roblox.md` | Notas 01, 03, 05, 07 e 09. Lacunas: janelas validadas de tap/hold, limiar de jitter, comparação de sticks virtuais, mm no Roblox, fórmula da Deadzone do IAS, gyro independente | rascunho conferido em 04/12 (sem teste com modelos, Studio ou aparelhos) |
| 5.4 Assistências | player-movement (`assistencias-tempo`, `assistencias-espaco` e `roblox-pulo`); aim assist: `aim-assist` (fricção, arrasto, desvio, escolha de alvo, por dispositivo e PvP) | Notas 01, 03, 05 e 07 do tópico 5. Lacunas: duração ideal, valores de correção em 3D, força da atração, magnitudes de aim assist | verificado em player-movement; aim-assist em rascunho conferido em 04/12 |
| 5.5 Juice | game-juice (base, perfis de sensação, movimento e destruição como hipóteses) + juice-combate, juice-recompensas, juice-ui-compras, juice-horror-tensao e juice-falha-morte | Notas 04, 05, 08 e 09. Lacunas: destruição, calma e urgência, números por arma, DualSense | rascunho conferido em 04/12 (sem teste com modelos ou no Studio) |

## 6. Level design

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 6.1 Planejamento | provisório: level-design | | a pesquisar |
| 6.2 Blockout | provisório: level-design | | a pesquisar |
| 6.3 Layout | provisório: level-design | | a pesquisar |
| 6.4 Orientação | provisório: level-design | | a pesquisar |
| 6.5 Composição espacial | provisório: level-design | | a pesquisar |
| 6.6 Ritmo da fase | provisório: level-design | | a pesquisar |
| 6.7 Fases multiplayer | provisório: level-design | | a pesquisar |
| 6.8 Narrativa ambiental | provisório: level-design | | a pesquisar |
| 6.9 Scripting de fase | provisório: level-design | | a pesquisar |
| 6.10 Segredos e recompensas | provisório: level-design | | a pesquisar |
| 6.11 Level design procedural | provisório: procedural-generation | | a pesquisar |
| 6.12 Finalização | provisório: level-design | | a pesquisar |

## 7. World design

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 7.1 Geografia | provisório: worldbuilding | | a pesquisar |
| 7.2 Sociedade | provisório: worldbuilding | | a pesquisar |
| 7.3 História e lore | provisório: worldbuilding | | a pesquisar |
| 7.4 Regras do mundo | provisório: worldbuilding | | a pesquisar |
| 7.5 Ecologia | provisório: worldbuilding | | a pesquisar |
| 7.6 Estrutura do mundo | provisório: world-structure | | a pesquisar |
| 7.7 Pontos de interesse | provisório: world-structure | | a pesquisar |
| 7.8 Mundo vivo | provisório: world-structure | | a pesquisar |

## 8. Narrativa e roteiro

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 8.1 Estrutura | provisório: game-narrative | | a pesquisar |
| 8.2 Narrativa interativa | provisório: game-narrative | | a pesquisar |
| 8.3 Personagens | provisório: game-narrative | | a pesquisar |
| 8.4 Diálogos | provisório: game-dialogue | | a pesquisar |
| 8.5 Gameplay e história | provisório: game-narrative | | a pesquisar |
| 8.6 Formatos de entrega | provisório: game-narrative | | a pesquisar |
| 8.7 Temas e tom | provisório: game-narrative | | a pesquisar |
| 8.8 Produção narrativa | provisório: game-narrative | | a pesquisar |
| 8.9 Ferramentas | provisório: game-narrative | | a pesquisar |

## 9. UX, UI e acessibilidade

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 9.1 Pesquisa de UX | provisório: playtesting | | a pesquisar |
| 9.2 Arquitetura da informação | provisório: game-ui | | a pesquisar |
| 9.3 UI visual | provisório: game-ui | | a pesquisar |
| 9.4 HUD | provisório: game-ui | | a pesquisar |
| 9.5 Telas | provisório: game-ui | | a pesquisar |
| 9.6 Interação | provisório: game-ui | | a pesquisar |
| 9.7 Prototipagem | provisório: game-ui | | a pesquisar |
| 9.8 Adaptação | provisório: game-ui | | a pesquisar |
| 9.9 Acessibilidade visual | provisório: game-accessibility | | a pesquisar |
| 9.10 Acessibilidade auditiva | provisório: game-accessibility | | a pesquisar |
| 9.11 Acessibilidade motora | provisório: game-accessibility | | a pesquisar |
| 9.12 Acessibilidade cognitiva e de segurança | provisório: game-accessibility | | a pesquisar |
| 29.1 PC | provisório: game-ui | | a pesquisar |
| 29.2 Consoles | provisório: game-ui | | a pesquisar |
| 29.3 Mobile | provisório: game-ui | | a pesquisar |
| 29.5 VR, AR e MR | provisório: vr-game-design | | a pesquisar |
| 29.7 Portabilidade | provisório: game-ui | | a pesquisar |

## 10. Multiplayer e design social

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 10.1 Modos | provisório: multiplayer-design | | a pesquisar |
| 10.2 Matchmaking | provisório: multiplayer-design | | a pesquisar |
| 10.3 Social | provisório: multiplayer-design | | a pesquisar |
| 10.4 Competitivo | provisório: multiplayer-design | | a pesquisar |
| 10.5 Comportamento | provisório: multiplayer-design | | a pesquisar |
| 10.6 UGC | provisório: ugc-systems | | a pesquisar |

## 11. Direção de arte

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 11.1 Fundamentos | provisório: art-direction | | a pesquisar |
| 11.2 Direção de arte | provisório: art-direction | | a pesquisar |
| 11.3 Estilos | provisório: art-direction | | a pesquisar |
| 11.4 Linguagem visual | provisório: art-direction | | a pesquisar |
| 11.5 Concept art | provisório: concept-art | | a pesquisar |

## 12. Arte 2D e gráfica

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 12.1 Sprites | provisório: game-art-2d | | a pesquisar |
| 12.2 Cenários | provisório: game-art-2d | | a pesquisar |
| 12.3 Ilustração | provisório: game-art-2d | | a pesquisar |
| 12.4 Arte para 2D dinâmico | provisório: game-art-2d | | a pesquisar |
| 12.5 Técnica | provisório: game-art-2d | | a pesquisar |

## 13. Modelagem 3D, texturas e materiais

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 13.1 Modelagem | provisório: game-modeling-3d | | a pesquisar |
| 13.2 Escultura | provisório: game-modeling-3d | | a pesquisar |
| 13.3 Otimização | provisório: game-modeling-3d | | a pesquisar |
| 13.4 UV e bake | provisório: game-modeling-3d | | a pesquisar |
| 13.5 Texturas e materiais | provisório: game-modeling-3d | | a pesquisar |
| 13.8 Veículos e armas | provisório: game-modeling-3d | | a pesquisar |
| 13.9 Captura | provisório: game-modeling-3d | | a pesquisar |

## 14. Arte de ambientes

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 13.7 Ambientes | provisório: environment-art | | a pesquisar |

## 15. Personagens, criaturas e avatares

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 13.6 Personagens | provisório: character-art | | a pesquisar |

## 16. Iluminação e atmosfera

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 14.1 Iluminação | provisório: game-lighting | | a pesquisar |
| 14.2 Pós-processamento | provisório: game-lighting | | a pesquisar |
| 24.5 Luz e sombras | provisório: game-lighting | | a pesquisar |
| 24.8 Imagem | provisório: game-lighting | | a pesquisar |

## 17. VFX

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 14.3 VFX | provisório: game-vfx | | a pesquisar |
| 14.4 Categorias de VFX | provisório: game-vfx | | a pesquisar |

## 18. Cinematografia e cutscenes

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 11.6 Storyboard e previs | provisório: game-cinematics | | a pesquisar |
| 14.5 Cinematografia | provisório: game-cinematics | | a pesquisar |
| 14.6 Cutscenes | provisório: game-cinematics | | a pesquisar |

## 19. Animação e rigging

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 15.1 Princípios | provisório: game-animation | | a pesquisar |
| 15.2 Animação 2D | provisório: game-animation | | a pesquisar |
| 15.3 Animação 3D | provisório: game-animation | | a pesquisar |
| 15.4 Rigging | provisório: character-rigging | | a pesquisar |
| 15.5 Captura | provisório: game-animation | | a pesquisar |
| 15.6 Animação em jogo | provisório: animation-systems | | a pesquisar |
| 15.7 Técnicas avançadas | provisório: animation-systems | | a pesquisar |
| 15.8 Animação facial | provisório: game-animation, character-rigging | | a pesquisar |
| 15.9 Simulação secundária | provisório: character-rigging | | a pesquisar |

## 20. Arte técnica

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 16.1 Shaders | provisório: shader-techniques | | a pesquisar |
| 16.2 Pipeline de arte | provisório: asset-pipeline | | a pesquisar |
| 16.3 Ferramentas | provisório: asset-pipeline | | a pesquisar |
| 16.4 Conteúdo procedural | provisório: procedural-generation | | a pesquisar |
| 16.5 Desempenho visual | provisório: game-performance | | a pesquisar |
| 24.1 Pipeline | provisório: shader-techniques | | a pesquisar |
| 24.4 Materiais | provisório: shader-techniques | | a pesquisar |
| 24.7 Geometria | provisório: shader-techniques | | a pesquisar |
| 24.9 Técnicas especializadas | provisório: shader-techniques | | a pesquisar |

## 21. Áudio e música

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 17.1 Direção de áudio | provisório: sound-design | | a pesquisar |
| 17.2 Sound design | provisório: sound-design | | a pesquisar |
| 17.3 Música | provisório: game-music | | a pesquisar |
| 17.4 Música adaptativa | provisório: game-music | | a pesquisar |
| 17.5 Voz | provisório: voice-production | | a pesquisar |
| 17.6 Implementação | provisório: audio-implementation | | a pesquisar |
| 17.7 Espacialização | provisório: audio-implementation | | a pesquisar |
| 17.8 Mixagem e masterização | provisório: audio-implementation | | a pesquisar |
| 17.9 Programação de áudio | provisório: audio-implementation | | a pesquisar |
| 17.10 Silêncio e significado | provisório: sound-design | | a pesquisar |

## 22. Boas práticas e arquitetura de código

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 18.2 Algoritmos e estruturas de dados | provisório: game-architecture | | a pesquisar |
| 18.3 Paradigmas | provisório: game-architecture | | a pesquisar |
| 18.4 Sistemas | provisório: game-architecture | | a pesquisar |
| 18.5 Boas práticas | provisório: game-architecture | | a pesquisar |
| 20.4 Objetos e cenas | provisório: game-architecture | | a pesquisar |
| 20.5 Padrões | provisório: game-architecture | | a pesquisar |
| 20.6 Dados e recursos | provisório: game-architecture | | a pesquisar |
| 20.8 Estrutura do projeto | provisório: game-architecture | | a pesquisar |

## 23. Programação de gameplay

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 21.1 Gameplay | provisório: gameplay-programming | | a pesquisar |
| 21.2 Estados | provisório: gameplay-programming | | a pesquisar |
| 21.3 Input | provisório: gameplay-programming | | a pesquisar |
| 21.5 Sistemas de conteúdo | provisório: gameplay-programming | | a pesquisar |
| 21.6 UI | provisório: ui-programming | | a pesquisar |
| 21.7 Tempo | provisório: gameplay-programming | | a pesquisar |
| 21.8 Scripting e modding | provisório: ugc-systems | | a pesquisar |

## 24. Matemática, física e colisão aplicadas

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 19.1 Álgebra linear | provisório: game-math-physics | | a pesquisar |
| 19.2 Rotação | provisório: game-math-physics | | a pesquisar |
| 19.3 Geometria e trigonometria | provisório: game-math-physics | | a pesquisar |
| 19.4 Curvas | provisório: game-math-physics | | a pesquisar |
| 19.5 Cálculo e métodos numéricos | provisório: game-math-physics | | a pesquisar |
| 19.6 Probabilidade e estatística | provisório: game-math-physics | | a pesquisar |
| 19.7 Física | provisório: game-math-physics | | a pesquisar |
| 19.8 Colisão | provisório: game-math-physics | | a pesquisar |
| 19.9 Simulações | provisório: game-math-physics | | a pesquisar |
| 19.10 Determinismo | provisório: game-math-physics | | a pesquisar |

## 25. IA de NPCs

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 22.1 Navegação | provisório: npc-ai | | a pesquisar |
| 22.2 Movimento | provisório: npc-ai | | a pesquisar |
| 22.3 Decisão | provisório: npc-ai | | a pesquisar |
| 22.4 Percepção e memória | provisório: npc-ai | | a pesquisar |
| 22.5 IA tática | provisório: npc-ai | | a pesquisar |
| 22.6 IA para jogos de tabuleiro e estratégia | provisório: strategy-ai | | a pesquisar |
| 22.7 IA diretora | provisório: encounter-design | | a pesquisar |
| 22.8 Aprendizado de máquina | provisório: ml-for-games | | a pesquisar |
| 22.9 IA generativa | provisório: ml-for-games | | a pesquisar |

## 26. Geração procedural

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 23.1 Ruído e terreno | provisório: procedural-generation | | a pesquisar |
| 23.2 Masmorras e mapas | provisório: procedural-generation | | a pesquisar |
| 23.3 Restrições e gramáticas | provisório: procedural-generation | | a pesquisar |
| 23.4 Conteúdo | provisório: procedural-generation | | a pesquisar |
| 23.5 Controle | provisório: procedural-generation | | a pesquisar |

## 27. Rede e replicação

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 25.1 Fundamentos | provisório: game-networking | | a pesquisar |
| 25.3 Sincronização | provisório: game-networking | | a pesquisar |
| 25.4 Compensação | provisório: game-networking | | a pesquisar |
| 25.5 Otimização | provisório: game-networking | | a pesquisar |

## 28. Dados, saves e serviços

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 21.4 Save e load | provisório: save-systems | | a pesquisar |
| 25.6 Serviços | provisório: online-services | | a pesquisar |
| 25.7 Infraestrutura | provisório: online-services | | a pesquisar |
| 25.8 MMO | provisório: online-services | | a pesquisar |
| 25.9 Plataforma cruzada | provisório: online-services | | a pesquisar |
| 25.10 Operação online | provisório: online-services | | a pesquisar |

## 29. Segurança e anti-exploit

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 26.1 Anti-cheat | provisório: game-security | | a pesquisar |
| 26.2 Proteção | provisório: game-security | | a pesquisar |
| 26.3 Serviços | provisório: game-security | | a pesquisar |
| 26.4 Fraude | provisório: game-security | | a pesquisar |

## 30. Desempenho e streaming

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 20.7 Streaming | provisório: world-streaming | | a pesquisar |
| 27.1 Profiling | provisório: game-performance | | a pesquisar |
| 27.2 CPU | provisório: game-performance | | a pesquisar |
| 27.3 GPU | provisório: game-performance | | a pesquisar |
| 27.4 Memória | provisório: game-performance | | a pesquisar |
| 27.5 Armazenamento | provisório: game-performance | | a pesquisar |
| 27.6 Estabilidade | provisório: game-performance | | a pesquisar |
| 27.7 Escalabilidade | provisório: game-performance | | a pesquisar |

## 31. Ferramentas e pipeline

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 28.1 Ferramentas internas | provisório: game-dev-tools | | a pesquisar |
| 28.2 Controle de versão | provisório: game-dev-tools | | a pesquisar |
| 28.3 Pipeline de assets | provisório: asset-pipeline | | a pesquisar |
| 28.4 CI/CD | provisório: game-dev-tools | | a pesquisar |
| 28.5 Diagnóstico | provisório: game-dev-tools | | a pesquisar |
| 28.6 Atualizações | provisório: game-updates | | a pesquisar |

## 32. QA e testes

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 30.1 Planejamento | provisório: game-qa | | a pesquisar |
| 30.2 Testes manuais | provisório: game-qa | | a pesquisar |
| 30.3 Testes automatizados | provisório: game-qa | | a pesquisar |
| 30.4 Testes especializados | provisório: game-qa | | a pesquisar |
| 30.5 Bugs | provisório: game-qa | | a pesquisar |

## 33. Playtests e dados para o design

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 31.1 Formatos | provisório: playtesting | | a pesquisar |
| 31.2 Métodos | provisório: playtesting | | a pesquisar |
| 31.3 Condução | provisório: playtesting | | a pesquisar |
| 31.4 Análise | provisório: playtesting | | a pesquisar |
| 32.1 Telemetria | provisório: game-analytics | | a pesquisar |
| 32.2 Métricas | provisório: game-analytics | | a pesquisar |
| 32.3 Análises | provisório: game-analytics | | a pesquisar |
| 32.4 Experimentos | provisório: game-analytics | | a pesquisar |
| 32.5 Comunicação | provisório: game-analytics | | a pesquisar |

## 34. Retenção, monetização e atualizações

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 36.1 Modelos | provisório: game-monetization | | a pesquisar |
| 36.2 Produtos | provisório: game-monetization | | a pesquisar |
| 36.5 Ética | provisório: game-monetization | | a pesquisar |
| 38.1 Conteúdo | provisório: live-content | | a pesquisar |
| 38.2 Manutenção | provisório: game-updates | | a pesquisar |
| 38.4 Retenção | provisório: live-content | | a pesquisar |

## 35. Localização, tradução profissional e dublagem

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 39.1 Internacionalização | provisório: game-localization | | a pesquisar |
| 39.2 Tradução | provisório: game-localization | | a pesquisar |
| 39.3 Áudio | provisório: voice-production | | a pesquisar |
| 39.4 Culturalização | provisório: game-localization | | a pesquisar |
| 39.5 LQA | provisório: game-localization | | a pesquisar |

## 36. Formatos e finalidades específicas

| Subtópico | Destino | Evidência | Estado |
|---|---|---|---|
| 41.1 Serious games | provisório: serious-games | | a pesquisar |
| 41.2 Educação | provisório: serious-games | | a pesquisar |
| 41.3 Gamificação | provisório: gamification | | a pesquisar |
| 41.4 Jogos analógicos | provisório: tabletop-design | | a pesquisar |
| 41.5 Jogos físicos e pervasivos | provisório: pervasive-games | | a pesquisar |
| 41.6 Advergames e newsgames | provisório: serious-games | | a pesquisar |
| 41.7 Jogos infantis | provisório: kids-games | | a pesquisar |
| 41.8 Jogos artísticos e experimentais | provisório: experimental-games | | a pesquisar |
| 41.9 Jogos baseados em blockchain | provisório: blockchain-games | | a pesquisar |
| 41.10 Fan games, mods e emulação | provisório: ugc-systems | | a pesquisar |
