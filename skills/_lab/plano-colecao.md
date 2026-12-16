# Plano provisório da coleção

Feito em 30/11/2026, antes da pesquisa dos tópicos. **É uma hipótese, não a lista final.** O número de skills não é uma meta. Ao fim de cada tópico, junte as que atendem aos mesmos pedidos e separe as que têm pedidos ou resultados diferentes. Antes de mudar o plano, atualize o destino em `cobertura.md`.

Cada skill tem um núcleo para qualquer engine e, quando se aplicar, `references/roblox.md`.

## Regra do usuário, 02/12/2026: base + especializações

> "ideal que cada coisa tenha sua skill p ficar bem poderoso exemplo iluminacao ter iluminacao mundo iluminacao carvenas dungeons pq querendo ou nao cada uma se trabalha de um jeito usando tecnicas diferentes e se quer passar feelings diferentes nao deixe generico"

1. As linhas da tabela abaixo passam a ser **áreas**, não skills finais. Cada área tem uma **skill base** com fundamentos, ferramentas e diagnóstico comuns e **skills especializadas** para cada contexto em que a técnica **ou** a sensação mudarem.
2. Toda especialização tem uma seção **sensação → técnicas**: que sensação o contexto busca, como cada técnica a produz, o que a quebra e como testar com jogadores.
3. Uma especialização não repete a base. Ela começa pelo que muda no contexto e indica a base para os fundamentos. Uma referência compartilhada por várias skills deve ser copiada só se for curta; senão, fica na base.
4. **Só crie uma especialização com evidência pesquisada.** Se a pesquisa do tópico não cobrir o contexto, faça uma pesquisa extra para ele. Não preencha com suposições.
5. Os prompts de pesquisa dos próximos tópicos pedem, para cada subtópico, os **contextos** que usam técnicas diferentes e a **sensação** que cada um busca.
6. **Risco de lista grande:** muitas skills podem cortar descrições. Cada descrição deve nomear o contexto com as palavras do pedido, como "caverna" ou "obby", e excluir os contextos vizinhos. Conferir a lista real antes de instalar.

### Candidatos a especialização (hipótese; confirmar com a pesquisa)

| Área | Base | Especializações candidatas |
|---|---|---|
| Câmera (5.2) | camera-base | camera-primeira-pessoa, camera-terceira-pessoa, camera-lock-on, camera-2d-lateral, camera-top-down-isometrica, camera-fixa-trilho |
| Movimento (5.1, 5.4) | player-movement | traversal 3D (escalada, mantle, wall run), natação, voo e planar, veículos; criar só com pesquisa extra |
| Iluminação (14.1, 14.2) | iluminacao-base | mundo aberto e dia/noite, cavernas, dungeons e interiores, terror, cidade noturna, hubs e lobbies |
| Level design (6) | level-design | obby, arena PvP, dungeon, mundo aberto, fase de terror, hub/lobby, tycoon, tower defense |
| Gameplay e gêneros (2.13) | gameplay-design | um por gênero relevante para o Roblox: obby, tycoon, simulator, tower defense, terror, roleplay, battle royale, RPG de ação |
| Som (17) | sound-design | ambientes (cavernas, florestas, cidades), combate, UI, terror |
| Música (17.3, 17.4) | game-music | exploração, combate e chefes, terror, menus e lobbies |
| Ambientes (13.7) | environment-art | natureza, cavernas, dungeons, cidades e interiores |
| VFX (14.3) | game-vfx | combate e habilidades, ambiente e clima, magia, UI |
| Combate (4) | combat-design | melee, tiro, magia e habilidades, chefes |
| Narrativa (8) | game-narrative | terror, ambiental, personagens e diálogos, mistério |
| UI (9) | game-ui | HUD de ação, menus e lojas, inventário, mobile |

| # | Skill | Trabalho | Subtópicos |
|---|---|---|---|
| 1 | game-concept | Transformar uma ideia em conceito, loops, protótipo, escopo e documento | 2.1, 2.2, 2.14, 33.2, 33.5, 1.6 |
| 2 | game-analysis | Analisar um jogo ou diagnosticar um design com frameworks e evidências | 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8 |
| 3 | gameplay-design | Criar ou corrigir regras, escolhas, desafio, falha, ritmo e mecânicas de gênero | 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 2.10, 2.11, 2.13, 3.10, 3.12, 3.13 |
| 4 | game-onboarding | Criar ou corrigir tutorial e primeiros minutos | 2.12 |
| 5 | game-economy | Projetar recursos, progressão, itens e crafting | 3.1, 3.2, 3.3, 3.5, 3.6 |
| 6 | game-balance | Balancear números, classes, builds e metagame | 1.9, 3.4, 3.7 |
| 7 | quest-design | Criar quests e sistemas de relação e facção | 3.8, 3.11 |
| 8 | puzzle-design | Criar e testar puzzles | 3.9 |
| 9 | combat-design | Projetar armas, golpes, habilidades e status | 4.1, 4.2, 4.3, 4.4 |
| 10 | encounter-design | Criar inimigos, chefes, ondas e ritmo dos combates | 4.5, 4.6, 4.7, 22.7 |
| 11 | player-movement | Criar, ajustar ou diagnosticar a movimentação e suas assistências | 5.1, 5.4 |
| 12 | camera-base (+ 6 especializações) | Criar, ajustar ou diagnosticar a câmera durante o jogo | 5.2 |
| 13 | game-controls (+ gamepad, mouse-teclado, toque, gyro, aim-assist) | Criar, ajustar ou diagnosticar controles e resposta em cada dispositivo | 5.3 |
| 14 | game-juice | Dar impacto e feedback às ações sem perder clareza | 5.5 |
| 15 | level-design | Planejar, montar e testar fases e mapas | 6.1, 6.2, 6.3, 6.4, 6.5, 6.6, 6.7, 6.8, 6.9, 6.10, 6.12 |
| 16 | worldbuilding | Criar um mundo coerente: lugares, povos, história e regras | 7.1, 7.2, 7.3, 7.4, 7.5 |
| 17 | world-structure | Organizar regiões, pontos de interesse e mundo vivo | 7.6, 7.7, 7.8 |
| 18 | game-narrative | Criar história, personagens e narrativa interativa | 8.1, 8.2, 8.3, 8.5, 8.6, 8.7, 8.8, 8.9 |
| 19 | game-dialogue | Escrever e revisar diálogos, escolhas e barks | 8.4 |
| 20 | game-ui | Criar ou corrigir HUD, menus e telas em cada dispositivo | 9.2, 9.3, 9.4, 9.5, 9.6, 9.7, 9.8, 29.1, 29.2, 29.3, 29.7 |
| 21 | game-accessibility | Planejar e verificar acessibilidade | 9.9, 9.10, 9.11, 9.12 |
| 22 | vr-game-design | Adaptar ou criar experiências em VR, AR e MR | 29.5 |
| 23 | multiplayer-design | Projetar modos, matchmaking, competição e vida social | 10.1, 10.2, 10.3, 10.4, 10.5 |
| 24 | ugc-systems | Criar sistemas para jogadores criarem, compartilharem ou modificarem conteúdo | 10.6, 21.8, 41.10 |
| 25 | art-direction | Definir a direção visual e manter a coerência | 11.1, 11.2, 11.3, 11.4 |
| 26 | concept-art | Desenvolver concepts prontos para produção | 11.5 |
| 27 | game-art-2d | Produzir sprites, cenários, ilustrações e arte gráfica | 12.1, 12.2, 12.3, 12.4, 12.5 |
| 28 | game-modeling-3d | Produzir modelos 3D, UVs, bakes e materiais | 13.1, 13.2, 13.3, 13.4, 13.5, 13.8, 13.9 |
| 29 | environment-art | Transformar espaços em ambientes finalizados | 13.7 |
| 30 | character-art | Criar personagens, roupas e customização | 13.6 |
| 31 | game-lighting | Iluminar cenas e ajustar a imagem final | 14.1, 14.2, 24.5, 24.8 |
| 32 | game-vfx | Criar e otimizar efeitos visuais | 14.3, 14.4 |
| 33 | game-cinematics | Planejar e montar cutscenes, storyboards e câmeras de cena | 11.6, 14.5, 14.6 |
| 34 | game-animation | Criar, limpar e revisar animações | 15.1, 15.2, 15.3, 15.5, 15.8 |
| 35 | character-rigging | Montar e corrigir rigs, deformações e simulações secundárias | 15.4, 15.8, 15.9 |
| 36 | animation-systems | Implementar estados, blends e animação procedural | 15.6, 15.7 |
| 37 | shader-techniques | Recriar técnicas de shader e renderização e medir seu custo | 16.1, 24.1, 24.4, 24.7, 24.9 |
| 38 | asset-pipeline | Automatizar importação, processamento e validação de assets | 16.2, 16.3, 28.3 |
| 39 | sound-design | Criar a identidade sonora, os efeitos e o uso do silêncio | 17.1, 17.2, 17.10 |
| 40 | game-music | Compor e planejar música e suas variações | 17.3, 17.4 |
| 41 | voice-production | Planejar, dirigir e editar vozes e dublagem | 17.5, 39.3 |
| 42 | audio-implementation | Integrar, espacializar, mixar e otimizar áudio | 17.6, 17.7, 17.8, 17.9 |
| 43 | game-architecture | Organizar, revisar e refatorar código de jogos | 18.2, 18.3, 18.4, 18.5, 20.4, 20.5, 20.6, 20.8 |
| 44 | gameplay-programming | Implementar regras, estados, conteúdo e tempo | 21.1, 21.2, 21.3, 21.5, 21.7 |
| 45 | ui-programming | Implementar UI ligada aos dados do jogo | 21.6 |
| 46 | game-math-physics | Resolver problemas de matemática, física, colisão e determinismo | 19.1, 19.2, 19.3, 19.4, 19.5, 19.6, 19.7, 19.8, 19.9, 19.10 |
| 47 | npc-ai | Implementar e depurar navegação, percepção e decisões de NPCs | 22.1, 22.2, 22.3, 22.4, 22.5 |
| 48 | strategy-ai | Criar IA para jogos de turnos, tabuleiro e estratégia | 22.6 |
| 49 | ml-for-games | Usar aprendizado de máquina ou IA generativa no jogo ou na produção | 22.8, 22.9 |
| 50 | procedural-generation | Gerar conteúdo com controle e validação | 23.1, 23.2, 23.3, 23.4, 23.5, 6.11, 16.4 |
| 51 | game-networking | Sincronizar o jogo e compensar a latência | 25.1, 25.3, 25.4, 25.5 |
| 52 | save-systems | Guardar, migrar e recuperar dados com segurança | 21.4 |
| 53 | online-services | Integrar e operar serviços, sessões e persistência online | 25.6, 25.7, 25.8, 25.9, 25.10 |
| 54 | game-security | Revisar o jogo contra exploits, fraude e abuso | 26.1, 26.2, 26.3, 26.4 |
| 55 | game-performance | Medir e corrigir travamentos, memória, CPU e GPU | 27.1, 27.2, 27.3, 27.4, 27.5, 27.6, 27.7, 16.5 |
| 56 | world-streaming | Carregar mundos grandes sem quebrar o jogo | 20.7 |
| 57 | game-dev-tools | Criar ferramentas internas, versionamento, builds e diagnóstico | 28.1, 28.2, 28.4, 28.5 |
| 58 | game-updates | Lançar e reverter atualizações com segurança | 28.6, 38.2 |
| 59 | game-qa | Planejar testes, automatizar e tratar bugs | 30.1, 30.2, 30.3, 30.4, 30.5 |
| 60 | playtesting | Planejar, conduzir e analisar testes com jogadores | 9.1, 31.1, 31.2, 31.3, 31.4 |
| 61 | game-analytics | Planejar telemetria, métricas e experimentos para decisões de design | 32.1, 32.2, 32.3, 32.4, 32.5 |
| 62 | game-monetization | Avaliar e projetar monetização pelo efeito no jogador | 36.1, 36.2, 36.5 |
| 63 | live-content | Planejar temporadas, eventos e retorno de jogadores | 38.1, 38.4 |
| 64 | game-localization | Preparar, traduzir, adaptar e testar idiomas | 39.1, 39.2, 39.4, 39.5 |
| 65 | serious-games | Criar jogos para educar, treinar, informar ou persuadir | 41.1, 41.2, 41.6 |
| 66 | gamification | Aplicar elementos de jogos fora dos jogos | 41.3 |
| 67 | tabletop-design | Criar jogos de tabuleiro, cartas e RPG de mesa | 41.4 |
| 68 | pervasive-games | Criar ARGs, escape rooms, LARPs e jogos em espaços físicos | 41.5 |
| 69 | kids-games | Adaptar ou revisar jogos para crianças | 41.7 |
| 70 | experimental-games | Desenvolver jogos artísticos e interfaces alternativas | 41.8 |
| 71 | blockchain-games | Avaliar ou projetar jogos com blockchain, seus riscos e as regras da plataforma | 41.9 |

## Limites do piloto (a confirmar com a pesquisa)

| Pedido | Skill | Vizinha mais parecida e limite |
|---|---|---|
| "O pulo está flutuante" | player-movement | game-controls: mexe na entrada, não na movimentação |
| "O botão de pular demora a responder" | game-controls para medir primeiro | player-movement, se a demora vier do movimento ou da animação |
| "A câmera treme perto da parede" | camera-base | game-juice: cuida só da tremida proposital |
| "O golpe parece fraco" | game-juice | combat-design: dano, frames e regras do golpe |
| "Faça a câmera da cutscene" | game-cinematics | camera-base: só durante o jogo |
| "Deixe os controles acessíveis" | game-accessibility | game-controls: esquema e ajuste gerais |
| "Programe um inventário" | gameplay-programming | Nenhuma skill do piloto |

## Riscos a conferir

- **Lista grande:** muitas skills podem cortar descrições e dificultar a escolha. Conferir a lista real e os limites de cada skill antes de instalar a coleção.
- **Tópico 5, após a regra de 02/12:** a câmera vira base + especializações. A `game-controls` também deve separar dispositivo e contexto quando a pesquisa mostrar técnicas diferentes, como mira com mouse, gamepad, toque e giroscópio.
- **Skills de um só subtópico:** criar só se forem um trabalho próprio. Se não, usar uma referência em outra skill, sem perder detalhes.
