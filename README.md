<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="gamedev-skills, em desenvolvimento. Skills de desenvolvimento de jogos para o Claude, para qualquer gênero e qualquer engine." width="100%">
</picture>

<p align="center">
  <img alt="Em desenvolvimento" src="https://img.shields.io/badge/status-em_desenvolvimento-f2735f">
  <img alt="23 skills" src="https://img.shields.io/badge/skills-23-1f2328">
  <img alt="1 de 36 tópicos" src="https://img.shields.io/badge/tópicos-1_de_36-1f2328">
  <img alt="Licença MIT" src="https://img.shields.io/badge/licença-MIT-2da44e">
  <img alt="Claude Code" src="https://img.shields.io/badge/Claude_Code-D97757?logo=claude&logoColor=white">
  <img alt="Qualquer engine" src="https://img.shields.io/badge/engine-qualquer-1f2328">
</p>

<p align="center"><i>EN: Game development skills for Claude, researched topic by topic, for any genre and any engine: platformers, shooters, horror, action RPGs, strategy, cozy games and more. Work in progress: the first topic (game feel, camera and controls) is drafted as 23 skills; 35 more topics are planned.</i></p>

---

> [!WARNING]
> **Em desenvolvimento.** Só o primeiro dos 36 tópicos virou skills, e elas ainda são **rascunhos conferidos**: passam no verificador, mas não foram testadas com modelos, dentro de uma engine nem com jogadores. Os exemplos de código não foram executados. Nomes, divisões e conteúdo ainda podem mudar.

Skills de desenvolvimento de jogos para o Claude, feitas com a [skill-maker](https://github.com/ramonvibe/skill-maker) a partir de pesquisa aprofundada em cada tópico. Valem para **qualquer tipo de jogo**, de plataforma 2D a shooter competitivo, de terror a RPG de ação, estratégia e jogos cozy, e para **qualquer engine**: o conhecimento é de design e de técnica, com unidades, tempos e fórmulas que você leva para Unity, Godot, Unreal ou o motor que for.

As fontes vêm da indústria toda: palestras da GDC, postmortems, artigos acadêmicos, guias de acessibilidade (WCAG, Xbox) e documentação de plataformas, com o que foi conferido separado do que ainda é hipótese.

## Como as skills são divididas

Nada de skill genérica. Cada área tem uma **skill base**, com os fundamentos comuns, e **especializações** sempre que a técnica *ou a sensação* que o jogo quer passar mudam. Câmera de terror e câmera de shooter competitivo usam técnicas diferentes porque buscam sensações diferentes, então são skills diferentes.

Toda especialização tem uma seção **sensação → técnicas**: o que o contexto quer que o jogador sinta, como cada técnica produz isso, o que quebra a sensação e como testar. Especialização só existe com evidência pesquisada.

## O que já existe

| Área | Base | Especializações |
|---|---|---|
| **Câmera** | `camera-base` | `camera-primeira-pessoa` · `camera-terceira-pessoa` · `camera-lock-on` · `camera-2d-lateral` · `camera-top-down-isometrica` · `camera-fixa-trilho` |
| **Controles** | `game-controls` | `controles-gamepad` · `controles-mouse-teclado` · `controles-toque` · `controles-gyro` · `aim-assist` |
| **Movimento** | `player-movement` | `movimento-plataforma-3d` (obbies) · `movimento-traversal` · `movimento-competitivo` |
| **Juice e feedback** | `game-juice` | `juice-combate` · `juice-recompensas` · `juice-ui-compras` · `juice-horror-tensao` · `juice-falha-morte` |

<details>
<summary><b>O que cada base cobre</b></summary>

- **`camera-base`**: escolher a vista, separar camadas, dar um dono a cada parâmetro, enquadrar vários alvos, suavizar sem depender do FPS, ordem do frame, jitter e opções de conforto.
- **`game-controls`**: mapeamento de ações, botões contextuais, tap, hold, toggle e chords, latência do input até a tela, fixed timestep, SOCD, troca de dispositivo e remapeamento.
- **`player-movement`**: corrida, aceleração, freio, pulo, gravidade, pulo duplo, wall jump, dash, rampas, degraus e plataformas móveis, com assistências como coyote time e jump buffer.
- **`game-juice`**: hit stop, screen shake, squash and stretch, recoil, flashes, trails, partículas, som e vibração, com limites de conforto e de acessibilidade (WCAG para flashes).

</details>

## Camadas específicas por plataforma

O núcleo de cada skill não depende de engine. Quando uma plataforma tem APIs, limites ou armadilhas próprias, isso vai para uma referência separada dentro da skill, lida só quando o projeto usa aquela plataforma. Assim, dá para adicionar outra engine sem reescrever nada.

Hoje existe uma camada: **Roblox** (`references/roblox.md`), com Luau, APIs do Roblox, replicação e particularidades de mobile e console, porque é a plataforma do primeiro jogo feito com estas skills.

## Roteiro

Os 36 tópicos vêm de uma lista original de 41 áreas (`pesquisa/Lista original de 41 áreas.md`). O destino de cada um dos 260 subtópicos fica em `skills/_lab/cobertura.md`, para nenhum se perder no caminho.

| | Tópicos | Estado |
|---|---|---|
| ✅ | **5.** Game feel, câmera e controles | 9 notas de pesquisa, relatório e 23 skills em rascunho conferido |
| 🔄 | **1.** Fundamentos e jogador · **2.** Game design, protótipo e escopo · **3.** Mecânicas, sistemas e balanceamento | Pesquisa em andamento (notas em `pesquisa/notas/`) |
| ⏳ | **4.** Combate · **6.** Level design · **7.** World design | Planejado |
| ⏳ | **8.** Narrativa · **9.** UX, UI e acessibilidade · **10.** Multiplayer e design social | Planejado |
| ⏳ | **22.** Arquitetura de código · **23.** Programação de gameplay · **24.** Matemática, física e colisão | Planejado |
| ⏳ | **27.** Rede e replicação · **28.** Dados e saves · **29.** Segurança e anti-exploit | Planejado |
| ⏳ | **25.** IA de NPCs · **26.** Geração procedural · **30.** Desempenho e streaming | Planejado |
| ⏳ | **11.** Direção de arte · **12.** Arte 2D · **13.** Modelagem 3D, texturas e materiais | Planejado |
| ⏳ | **14.** Ambientes · **15.** Personagens e avatares · **16.** Iluminação e atmosfera | Planejado |
| ⏳ | **17.** VFX · **18.** Cinematografia e cutscenes · **19.** Animação e rigging | Planejado |
| ⏳ | **20.** Arte técnica · **21.** Áudio e música · **31.** Ferramentas e pipeline | Planejado |
| ⏳ | **32.** QA e testes · **33.** Playtests e dados · **34.** Retenção, monetização e atualizações | Planejado |
| ⏳ | **35.** Localização e dublagem · **36.** Formatos e finalidades específicas | Planejado |

Cada tópico segue o mesmo caminho: pesquisa profunda → leitura de todas as notas → definição das skills por trabalho → escrita com a skill-maker → verificação → atualização da cobertura.

## Instalar (para experimentar)

```bash
git clone https://github.com/ramonvibe/gamedev-skills.git
cd gamedev-skills
# só as skills de que você precisa, por exemplo:
ln -s "$PWD/skills/camera-base" "$PWD/skills/camera-terceira-pessoa" ~/.claude/skills/
```

Instale só o que for usar. Com muitas skills instaladas, o Claude Code pode cortar as descrições na lista e uma skill deixa de acionar. A pasta `skills/_lab/` não é skill: não a instale.

## Organização

```text
skills/
├── camera-base/            uma pasta por skill: SKILL.md + references/
├── …
└── _lab/                   fora das skills: contrato, fontes e versões de cada uma,
                            cobertura dos 260 subtópicos, plano da coleção e ferramentas
pesquisa/
├── notas/                  notas detalhadas de cada pesquisa, com fontes
└── *.md                    relatórios, escopo dos 36 tópicos e lista original
sincronizar.sh              copia a versão de trabalho para este repositório
```

## Limitações atuais

- Nenhuma skill foi testada com modelos, dentro de uma engine ou com jogadores. O verificador da skill-maker não aponta erros, mas isso não prova que elas melhoram o resultado.
- Os exemplos de código (incluindo Luau, da camada Roblox) não foram executados. Valores numéricos de exemplo não são recomendações de ajuste.
- Pontos da pesquisa que precisam de conferência na fonte estão marcados nas próprias referências e em `skills/_lab/*/fontes.md`.
- Licença [MIT](LICENSE): use, modifique e redistribua à vontade, mantendo o aviso de copyright.
