# Game feel, câmera, controles e feedback no Roblox

**Corte:** 2026-11-30. Verificado em 2026-11-30; as últimas consultas foram feitas em 2026-12-01 UTC e não mudam a data de referência. "Verificado" abaixo usa esse intervalo.

**Tipos de fonte.** **[DOC]** documentação oficial. Salvo indicação, foi lida na fonte Markdown/YAML do repositório [Roblox/creator-docs](https://github.com/Roblox/creator-docs), commit `47ec857d`, de 2026-11-25, e o link leva à página equivalente. Essa data é a do repositório, não a de cada página. **[ANÚNCIO]** post de equipe ou notas semanais oficiais. **[STAFF]** resposta cujo grupo no DevForum é `Roblox_Staff`. **[DUMP]** [Full API Dump oficial 0.748.0.7481526](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json), modificado em 2026-11-17. O dump mostra nomes, segurança e defaults de **classe**. Ele não prova anúncio, documentação nem valor de template. **[ESPELHO]** scripts da Roblox em [espelho comunitário](https://github.com/MaximumADHD/Roblox-Client-Tracker/tree/72ebd4e60e7f916751bc98209bf43ac35a2b35e3), v0.749.0.7491426, 2026-12-01 UTC. É fonte secundária: descreve código interno que pode mudar e depende de FFlags cujo valor ao vivo é desconhecido. **[COMUNIDADE]** relato sem confirmação. **[INFERÊNCIA]** conclusão minha.

**Status:** released, beta, announced, deprecated, removed ou não confirmado. Todo Luau abaixo é original e está **não executado no Studio**. Os números de game feel nos exemplos são pontos de partida para playtest, não recomendações da Roblox.

## Plataforma compartilhada: unidades, execução, rede e recursos recentes

### Takeaway

O caminho estável continua sendo Humanoid, ownership no cliente e o novo input (IAS). Server Authority (SA) foi lançado por completo em 2026-07-09 e é opt-in, mas depende de um sistema de replicação ainda em beta. A base da Character Controller Library (CCL) também está released. As custom abilities da CCL e a câmera ortográfica continuam em Studio Beta, e a ortográfica não funciona em jogos publicados.

### Cited Findings

#### Estado dos recursos novos

| Recurso | Status | Data e limite |
|---|---|---|
| Server Authority | **released, opt-in** | Full Release em 2026-07-09; [ANÚNCIO](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993) |
| Next Generation Replication (NGR), exigida por SA | **beta/early preview** | A ordem entre propriedades e remotes não é garantida; [DOC](https://create.roblox.com/docs/projects/server-authority) |
| Improved Physics Replication | **rollout; estado atual não confirmado** | O rollout de 05-04 foi revertido em 05-05. Outro foi anunciado em 06-09; [ANÚNCIO](https://devforum.roblox.com/t/heads-up-upcoming-rollout-of-improved-physics-replication/4618365) |
| `BindToSimulation` / timestep fixo | **documentado; usado pelo SA released** | Exige `UseFixedSimulation`; [DOC](https://create.roblox.com/docs/reference/engine/classes/RunService) |
| `BindToAnimation` e versões Parallel | **documentado; data de lançamento não encontrada** | [DOC](https://create.roblox.com/docs/reference/engine/classes/RunService) |
| CCL base | **released, opt-in** | 2026-04-08; [ANÚNCIO](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267) |
| Custom abilities, Sprint e Crouch da CCL (chamados de CCL2 nestas notas) | **Studio Beta** | 2026-09-10, com updates em 10-08 e 11-05. Não achei full release; [ANÚNCIO](https://devforum.roblox.com/t/studio-beta-expanding-the-character-controller-library-new-default-abilities-custom-abilities-api/4863739) |
| Input Action System (IAS) | **released** | 2026-06-11; [ANÚNCIO](https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416) |
| PlayerScripts sobre IAS | **fase 1 (opt-in)** | Fase 2 prevista para o início de 2027 e fase 3 para meados de 2027. São ETAs do mesmo anúncio |
| Input Action Manager | **released** | 2026-10-29; [ANÚNCIO](https://devforum.roblox.com/t/full-release-input-action-manager/4965021). A doc de 11-25 ainda o chama de beta |
| InputActionLabel | **beta segundo a doc de 11-25** | [DOC](https://create.roblox.com/docs/input/input-action-system). Não abri o [post do beta](https://devforum.roblox.com/t/studio-beta-no-code-hotkey-hints-with-inputactionlabel/4779420) |
| Avatar Joint Upgrade (AJU) | **fase 2 em rollout desde 2026-05-27** | Opt-out temporário. A meta da fase 3 (forçada) é o fim de 2026; [ANÚNCIO](https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414) |
| Câmera ortográfica | **Studio Beta; não funciona publicada** | 2026-10-30; [ANÚNCIO](https://devforum.roblox.com/t/studio-beta-build-2d-isometric-and-top-down-games-with-orthographic-camera/4966772) |
| Margin, SizeGradient e overrides em shapecasts | **released** | 2026-10-28, no Studio e em jogos publicados; [ANÚNCIO](https://devforum.roblox.com/t/upgrading-shapecasts-margins-size-gradients-optimizations-and-more/4963119) |
| Collision Summaries | **disponível; o anúncio não usa "beta"** | 2026-10-06; [ANÚNCIO](https://devforum.roblox.com/t/collision-summaries-api-detailed-collision-data-from-the-engine/4918568) |
| Frustum Streaming | **disponível, opt-in** | 2026-09-29; [ANÚNCIO](https://devforum.roblox.com/t/frustum-streaming-stream-what-your-players-see/4904553) |
| Device Simulator e Network Simulator | **conflito parcial** | O título diz Full Release. O update de 10-16 tira o **Device Simulator** do beta, mas o corpo original do post e a doc de 11-25 ainda chamam o Network Simulator de beta; [ANÚNCIO](https://devforum.roblox.com/t/full-release-new-device-simulator-toolbar-and-network-simulator/4861695), [DOC](https://create.roblox.com/docs/studio/network-simulator). Prefira o anúncio mais específico, mas confirme no Studio |
| Performance Simulator | **disponível no Studio** | 2026-11-06, atualizado em 11-18; [ANÚNCIO](https://devforum.roblox.com/t/test-graphics-and-memory-on-lower-end-devices-with-the-performance-simulator/4979313) |
| State machines e expressões em Animation Graphs | **released em jogos publicados** | 2026-11-19; [ANÚNCIO](https://devforum.roblox.com/t/full-release-state-machines-and-luau-expressions-in-animation-graphs/4997058). Suporte completo com SA não confirmado |
| Web Play | **beta/early access só para criadores** | 2026-10-29, em Chrome no macOS, Windows e Android; [ANÚNCIO](https://devforum.roblox.com/t/creators-can-test-games-on-the-web/4964592) |

#### Unidades e defaults

- [DOC] 1 stud = 28 cm, 1 RMU = 21,952 kg, 1 m/s ≈ 3,57 studs/s, 1 N ≈ 0,163 Rowton. A gravidade padrão é **196,2 studs/s²** (54,936 m/s²). A gravidade terrestre convertida dá cerca de 35 studs/s². A engine não converte suas grandezas sozinha. [Units](https://create.roblox.com/docs/physics/units).
- [DOC] **Conflito de escala em VR:** `Camera.HeadScale` diz que 1 stud aparece como `0.3 m / HeadScale`, não 0,28 m. Trate 28 cm como escala física e siga a regra da Camera para a escala em VR. [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera).
- [DOC] Limites físicos: densidade 0,0001–100, fricção 0–2, peso de fricção 0–100, elasticidade 0–1. [Units](https://create.roblox.com/docs/physics/units).
- [DUMP] Defaults da classe `Humanoid`: WalkSpeed **16 studs/s**, JumpHeight **7,2 studs**, JumpPower **50**, UseJumpPower **true**, MaxSlopeAngle **89°**, HipHeight **0**, AutoRotate **true**, AutoJumpEnabled **true**, AutomaticScalingEnabled **true**. Esse HipHeight é o da classe vazia, não o de um avatar R15. [Dump](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json).
- [DUMP] Defaults de `StarterPlayer`: WalkSpeed 16, JumpHeight 7,2, JumpPower 50, CharacterUseJumpPower **true**, MaxSlopeAngle 89, zoom 0,5–400, occlusion Zoom, EnableMouseLockOption true. [Dump](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json).
- [DOC] A página de `CharacterUseJumpPower` também diz que o default é `true`. JumpHeight só aparece no painel Properties quando ele é `false`. Mudar StarterPlayer só afeta personagens criados depois. [StarterPlayer](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer).
- [DOC] **Default não é template:** um tutorial manda **ligar** `CharacterUseJumpPower` e diz que, sem isso, JumpPower é ignorado. Isso indica que o ponto de partida do tutorial usa `false`, mas não prova o valor em cada template atual. [Tutorial](https://create.roblox.com/docs/tutorials/curriculums/core/scripting/script-an-upgrade-button).
- [DOC] Em R15, altura = `RootPart.Size.Y / 2 + HipHeight`; R6 inclui a perna. O HipHeight de R15 é pré-ajustado. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid).
- [DOC] Avatar Settings muda o gameplay. O preset Player Choice não altera o avatar, e **Consistent Gameplay** padroniza altura e box collider. A colisão Default usa OuterBox, Single Collider usa uma caixa de tamanho fixo, e Legacy usa InnerBox. Hits podem usar as partes ou o collider. [Avatar Settings](https://create.roblox.com/docs/studio/avatar-settings).

#### Ordem de execução e frequência

1. [DOC] Input e render: `PreRender` e `BindToRenderStep`, **antes** de o frame ser desenhado.
2. [DOC] `PreAnimation` → Animator.
3. [DOC] `PreSimulation` → aplicação em lote dos Transforms → passos de física.
4. [DOC] `PostSimulation` → `Heartbeat` → envio de replicação.

A sequência acima foi montada com [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService) e o [Task Scheduler](https://create.roblox.com/docs/performance-optimization/microprofiler/task-scheduler). Não consegui abrir o diagrama em SVG. [INFERÊNCIA] Com fixed simulation, pode haver vários passos, ou nenhum, por frame renderizado.

- [DOC] `PreRender` substitui `RenderStepped` e `PreSimulation` substitui `Stepped`. Os eventos antigos não têm tag Deprecated, mas as notas de migração mandam usar os novos. `Heartbeat` continua atual. [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService).
- [DOC] `RenderPriority`: First 0, Input 100, Camera 200, Character 300, Last 2000. A ordem entre prioridades iguais não é garantida. `BindToRenderStep` recebe um número, então use `.Value`. [RenderPriority](https://create.roblox.com/docs/reference/engine/enums/RenderPriority), [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService).
- [DOC] Com `SignalBehavior=Deferred`, handlers rodam em pontos de retomada. Não suponha que um handler rode dentro da atribuição que o disparou. [Deferred events](https://create.roblox.com/docs/scripting/events/deferred).
- [ANÚNCIO, 2023-03-28] O input passou a ser processado no início do frame e de novo depois de Heartbeat. Na época, valia para iOS, Xbox, Mac e Android, com outras plataformas depois. O autor não aparece no grupo `Roblox_Staff` no JSON, e não achei confirmação de que isso continue idêntico. [Update to Input Processing](https://devforum.roblox.com/t/update-to-input-processing/2232983).
- [DOC] O cliente tem cap padrão de 60 FPS, com opção de até 240 no Windows. O servidor tem cap de 60. [Identify](https://create.roblox.com/docs/performance-optimization/identify).
- [ANÚNCIO, 2024-05-30] O seletor saiu no Windows com 60, 120, 144 e 240, e Mac ficou para depois. Em VR, a taxa já podia ser mais alta. Por isso, use `dt` e teste também abaixo de 60 FPS. [Maximum Framerate](https://devforum.roblox.com/t/introducing-the-maximum-framerate-setting/2995965).
- [DOC] O solver usa 240, 120 ou 60 Hz. O enum diz que `PhysicsSteppingMethod.Default` hoje equivale a Adaptive. **Conflito:** o guia diz que o default é 240 Hz. Prefira a página da API, mas defina Fixed ou Adaptive explicitamente. Fixed usa 240 Hz e prioriza precisão. Adaptive pode ser até 2,5 vezes mais rápido. Objetos ligados a Humanoids não sofrem physics throttling. [Enum](https://create.roblox.com/docs/reference/engine/enums/PhysicsSteppingMethod), [Adaptive Timestepping](https://create.roblox.com/docs/physics/adaptive-timestepping).

| Trabalho | Onde colocar | Cuidado |
|---|---|---|
| Ler input contínuo para a câmera | `BindToRenderStep` em Input | Use `GetState()`; a ação pode ficar parada sem disparar evento |
| Câmera própria | `BindToRenderStep` em Camera | Atualize CFrame e Focus |
| Shake sobre a câmera padrão | Remova em Camera−1 e aplique em Camera+1 | Veja 5.2 e 5.5 |
| Forças e locomoção custom | `PreSimulation`; no SA, `BindToSimulation(..., Enum.StepFrequency.Hz60)` | Rode no network owner; no SA, aceite replay |
| Offset procedural de junta | `PreSimulation` | O Animator sobrescreve antes; confira `EvaluationThrottled` |
| Ler o resultado da física | `PostSimulation` | Não presuma que o estado já chegou aos outros peers |
| VFX, áudio e háptica | Cliente, separados da simulação | No SA, não dispare em resimulação |

#### Ownership e Server Authority

- [DOC] Partes ancoradas são do servidor. As demais podem passar automaticamente ao cliente, conforme distância e hardware. Só o servidor chama `SetNetworkOwner` ou `SetNetworkOwnershipAuto`. O cliente dono pode forjar física e `Touched`, então o servidor precisa validar. [Network ownership](https://create.roblox.com/docs/physics/network-ownership).
- [DOC] WalkSpeed alterado no cliente replica. O valor não serve como anti-cheat. Faça mudanças do Humanoid de um player no cliente desse player. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid).
- [ANÚNCIO/DOC] `Workspace.AuthorityMode=Server` configura NGR, PlayerScripts sobre IAS, SignalBehavior Deferred, StreamingEnabled e UseFixedSimulation. Automatic mantém o modelo distribuído. [Full Release](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993), [SA](https://create.roblox.com/docs/projects/server-authority). [STAFF, 2026-07-09] O modo continuará opcional e não serve para todo jogo; mesmo tópico.
- [DOC] O cliente prevê, recebe o estado autoritativo, faz rollback e resimula. A predição automática cobre BaseParts perto do personagem local, com raio que varia com a capacidade do device. `SetPredictionMode` só pode ser chamado no cliente. [SA](https://create.roblox.com/docs/projects/server-authority).
- [DOC] `BindToSimulation` usa **Hz30 por padrão**. Para locomoção, escolha Hz60. As opções são 60, 30, 15, 10, 5 e 1 Hz; prioridade padrão 2000, e números **menores rodam primeiro**. O callback roda nos dois lados e pode repetir. Use só membros com Simulation Access. [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService).
- [DOC] `BindToAnimation` roda antes dos Animators com fixed simulation. Sem ela, roda antes dos callbacks de BindToSimulation, sem garantir ordem antes da animação. O default também é Hz30, e o callback pode ser resimulado. As versões Parallel exigem Actor, rodam depois dos callbacks seriais e não garantem ordem entre VMs. [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService).
- [DOC] `RunService:IsResimulating()` existe para evitar, por exemplo, som duplicado. `RunService.Rollback(time)` dispara após o rollback e antes da resimulação, para restaurar estado próprio que o engine não reverte. `Misprediction` é para plugins/Open Cloud, não para jogos. [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService).
- [DOC] Guarde estado reversível em atributos de instâncias previstas e só escreva dentro da simulação. Apenas os primeiros 64 atributos por instância replicam; nomes e strings têm até 50 caracteres. Use `time()`, que acompanha o rollback, e não `os.clock()`. [SA](https://create.roblox.com/docs/projects/server-authority), [Técnicas](https://create.roblox.com/docs/projects/server-authority/techniques).
- [DOC] Para criar instâncias na simulação, use `Instance.new`, `Clone` ou `fromExisting` e defina o Parent no mesmo frame. Destroy e reparent de instâncias existentes não são permitidos ali; sinalize e limpe no PostSimulation do servidor. [Técnicas](https://create.roblox.com/docs/projects/server-authority/techniques). [ANÚNCIO] As [notas de 08-10](https://create.roblox.com/docs/updates/2026-08-10) dizem que instâncias sem stitching passaram a ser previstas automaticamente.
- [DOC] O input que altera a simulação usa InputActions em um InputContext que descende do Player, e o servidor ainda valida o input. UIS não serve como input central. Inputs de outros players não são encaminhados, então os personagens deles aparecem um pouco no passado. [SA](https://create.roblox.com/docs/projects/server-authority).
- [STAFF, DustMage1337, 2026-07-09] RemoteEvents ficam cerca de **40–50 ms** fora da timeline sincronizada. O suporte a server-side rewind estava em estudo. Isso não é latência de input de ponta a ponta. [SA Full Release](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993).
- [DOC] Há no máximo **8 tracks ativas por Animator**. Não guarde AnimationTrack entre frames; recupere com `GetTrackByAnimationId` ou `GetPlayingAnimationTracks`. [SA](https://create.roblox.com/docs/projects/server-authority). [STAFF] Em SA, atualize AnimationConstraints em BindToSimulation (07-10). Para animação só no cliente, desative a do servidor, ou ela pode sobrescrever a local (10-19). [SA Full Release](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993).
- **Conflito sobre Tools:** o anúncio de 07-09 diz que Tools/Backpack têm suporte completo. A doc de 11-25 diz que o suporte **não é completo** e proíbe EquipTool/UnequipTools na simulação. Prefira a doc mais nova. [Anúncio](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993), [DOC](https://create.roblox.com/docs/projects/server-authority).
- [STAFF] Havia jitter sob latência alta em investigação (08-06) e correções em andamento (08-17). A transição para ragdoll não era prevista (08-17). [SA Full Release](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993). Estado atual não confirmado.
- [COMUNIDADE, 07-29] Um usuário relata que, com 100 ms ou mais de ping, o atraso do input aumenta com mais jogadores e fica grave perto de 4. [STAFF] Welblander respondeu no mesmo dia que estava investigando. Não achei correção confirmada. [Relato](https://devforum.roblox.com/t/server-authority-input-delay-scales-with-player-count-at-high-ping/4763481).
- [DOC] Ctrl+Shift+F6 (Cmd no Mac) abre o visualizador de SA. Servidor abaixo de **59 FPS** indica que ele não acompanha a simulação. [SA](https://create.roblox.com/docs/projects/server-authority).

#### Queries espaciais

- [DOC] Raycast: até **15.000 studs**. Spherecast: raio ≤ **256**, distância ≤ **1024**. Blockcast: tamanho ≤ **512**, distância ≤ **1024**. Shapecast: distância ≤ **1024**. Casts de forma não detectam o que já está sobreposto no início, então faça também uma overlap query. [WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot).
- [DOC] `GetPartBoundsInRadius` testa bounding boxes; `GetPartsInPart` usa a geometria. [WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot).
- [DOC] Em `RaycastParams`, `ExcludeInstances` e `IncludeInstances` podem ser usados juntos, e a exclusão vence. `IncludeInstances={}` não inclui nada; nil inclui tudo. Há também CollisionGroup, IgnoreWater e RespectCanCollide. [RaycastParams](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams).
- [DOC] `Margin` ≥ 0 aumenta a forma, conta no limite de tamanho e pode fazer o cast gerar erro. Com Margin, um Raycast vira um spherecast. `SizeGradient` ≥ −1 leva a forma a `1 + SizeGradient` no fim. A margem não muda, exceto em Spherecast, onde raio e margem escalam juntos. [RaycastParams](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams).
- [ANÚNCIO, 10-28] Todos os casts antigos usam a nova implementação, agora com a geometria exata dos MeshParts. Reteste offsets antigos. O ganho de até 4,1 vezes vem do benchmark da Roblox. [Shapecasts](https://devforum.roblox.com/t/upgrading-shapecasts-margins-size-gradients-optimizations-and-more/4963119).
- [DOC] Queries no cliente enxergam apenas conteúdo já transmitido pelo streaming. Para uma resposta sobre o mundo inteiro, consulte o servidor. [Streaming techniques](https://create.roblox.com/docs/workspace/streaming/techniques).

### Inferences

Equações padrão de física, sem forças extras e com pouso na mesma altura. Considere `v`, `g` e `h` em studs:

`v = √(2gh)`; `h = v²/(2g)`; `tempo_até_ápice = v/g`; `tempo_no_ar = 2v/g`. Para projetar a partir da altura `H` e do tempo até o ápice `T`: `g = 2H/T²` e `v = 2H/T`.

| Modo, com g=196,2 | Velocidade | Ápice ideal | Até o ápice | No ar |
|---|---:|---:|---:|---:|
| JumpHeight = 7,2 | ≈53,15 studs/s | 7,2 studs | ≈0,271 s | ≈0,542 s |
| JumpPower = 50, **se** for velocidade inicial | 50 studs/s | ≈6,37 studs | ≈0,255 s | ≈0,510 s |

- A doc descreve JumpPower como força para cima, então a segunda linha depende dessa hipótese. Timestep, HipHeight e forças do controller mudam o resultado. Meça a trajetória.
- A gravidade global afeta todos os corpos. Para um só personagem, aplique para cima `massa × (Workspace.Gravity − g_desejada)`. Um resultado negativo empurra para baixo e deixa a queda mais pesada.
- Autoridade, rollback e efeitos únicos são problemas diferentes. Uma simulação repetível não garante que um efeito toque uma única vez.

### Gaps

- Não confirmei os valores salvos em cada template atual do Studio. Registre as propriedades do place em vez de confiar no nome do template.
- Não achei confirmação oficial do cap atual no Mac, celular ou console, nem uma API que informe a taxa de atualização da tela.
- Não confirmei o Simulation Access de cada membro de Humanoid, ControllerManager, constraints e queries. Verifique a página de cada um antes de usá-lo no SA.
- Não há nota semanal de 11-23 ou 11-30 nos URLs testados (404). Por isso, as mudanças dessa semana podem estar incompletas.

## 5.1 Personagem: locomoção, aceleração, pulo, peso e gravidade

### Takeaway

Humanoid oferece velocidade, pulo e estados robustos, mas não uma curva pública de aceleração ou de controle aéreo. Para esse controle, use CCL/ControllerManager ou um controller próprio. Escolha antes a autoridade da simulação, porque ela afeta toda a arquitetura.

### Cited Findings

#### Humanoid: released

- [DOC] WalkSpeed é a velocidade máxima, e um stick analógico pode pedir menos. O controle padrão sobrescreve `Humanoid:Move` a cada frame se você não o chamar continuamente. MoveDirection é direção em world space ou zero, não velocidade. `GetMoveVelocity` dá a velocidade pretendida. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid).
- [DUMP] Não há propriedade pública de aceleração ou air control em Humanoid. [Dump](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json).
- [DOC] `GetRelativeVelocityAtFloor()` mede a velocidade **real** relativa ao piso, já descontando a plataforma móvel. No ar, usa a última velocidade de piso guardada. É útil para sincronizar passos. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid).
- [DOC] `FloorMaterial` é somente leitura e fica Air fora do chão; o piso precisa colidir com o personagem. `FreeFalling(false)` **não prova pouso**. Use `StateChanged` e Landed. Jumping dispara `true` e depois `false` sem relação com o pouso. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid).
- [DOC] Jumping e Landed são breves; Jumping costuma ir para Landed ou Freefall. Physics não aplica forças nem transições automáticas. Ragdoll e RunningNoPhysics são deprecated. [HumanoidStateType](https://create.roblox.com/docs/reference/engine/enums/HumanoidStateType).
- [DOC] `SetStateEnabled` não replica, e `ChangeState` precisa rodar no network owner. Para PlatformStanding, use `PlatformStand`, pois a mudança de estado volta para Running. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid).
- [DOC] `EvaluateStateMachine=false` desliga forças, sensores, mudanças de colisão e transições automáticas. A aparência e as ligações com câmera e animação continuam. Serve de base para um controller próprio. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid).
- [DOC] Auto-jump só vale para o personagem do próprio jogador, com controles touch. MaxSlopeAngle aceita 0–89°. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid).

#### CCL, ControllerManager e sensores

- [ANÚNCIO] A CCL base usa ControllerManager. Ela conserva momentum no ar e usa a fricção do material no chão. Seu Shift Lock começa desligado. Para se aproximar do comportamento antigo, desligue `AirController.MaintainLinearMomentum` e `MaintainAngularMomentum`, e use Friction=2 e FrictionWeight=100 no GroundController. O post também pede `StarterPlayer.BreakJointsOnDeath=true`, mas o [dump](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json) chama essa propriedade de `CharacterBreakJointsOnDeath`. Os jogos existentes não migram sozinhos. [CCL base](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267).
- [ANÚNCIO] No lançamento, havia problemas com encostas íngremes, escadas para plataformas, adesão a paredes, trusses, água rasa inclinada, MoveTo, natação com Single Collider e transição para fora da 1ª pessoa. O estado de cada item hoje não foi confirmado. [CCL base](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267).
- [ANÚNCIO] O mesmo post diz que a conservação de momentum trata plataformas móveis. [COMUNIDADE] Uma pessoa citou uma resposta antiga de staff dizendo que ControllerManager não as suportava. Prefira o anúncio para a CCL, mas teste subida, rotação, aceleração e saída da plataforma. [CCL base](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267).
- [DUMP] GroundController começa com AccelerationTime=**0**, DecelerationTime=**0**, Friction=2, FrictionWeight=1, StandForce=10000 e StandSpeed=100. [DOC] Os tempos são lineares e limitados pela fricção. [GroundController](https://create.roblox.com/docs/reference/engine/classes/GroundController).
- [DUMP] AirController começa com MoveMaxForce=1000, TurnMaxTorque=10000 e as duas opções de momentum ativas. [AirController](https://create.roblox.com/docs/reference/engine/classes/AirController), [Dump](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json).
- [DUMP/DOC] `ControllerManager` começa com BaseMoveSpeed=16 e BaseTurnSpeed=8. `MovingDirection` usa magnitude 0–1. Também há FacingDirection, UpDirection, ActiveController, GroundSensor e ClimbSensor. [ControllerManager](https://create.roblox.com/docs/reference/engine/classes/ControllerManager). [STAFF, 09-10] Havia trabalho previsto para um problema conhecido de UpDirection. [CCL2](https://devforum.roblox.com/t/studio-beta-expanding-the-character-controller-library-new-default-abilities-custom-abilities-api/4863739).
- [DUMP/DOC] **`ControllerPartSensor.SearchDistance` começa em 0.** Configure antes de confiar na saída. Floor hoje sempre busca no eixo mundial para baixo, e Ladder usa o vetor à frente do Parent. As saídas são SensedPart, HitFrame, HitNormal e SensedMaterial, e podem ser definidas por um sensor em script. [ControllerPartSensor](https://create.roblox.com/docs/reference/engine/classes/ControllerPartSensor), [Dump](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json).
- [ANÚNCIO] Na CCL2, Sprint é alternado em 1,5x e Crouch em 0,5x. Ela exige PlayerScripts sobre IAS e recomenda SA. Com AuthorityMode.Automatic, Deferred é obrigatório, não há garantia de correção e as ações podem parar de responder depois do respawn. A Roblox não recomenda combiná-la com Tools, Inventory ou Health. [CCL2](https://devforum.roblox.com/t/studio-beta-expanding-the-character-controller-library-new-default-abilities-custom-abilities-api/4863739).
- [DOC/ANÚNCIO] `TimedLabels` guardam condições por um tempo. `abilityCtx.State` replica e sofre rollback; `Local`, não. Os callbacks devem ser determinísticos e nunca usar yield. [Custom abilities](https://create.roblox.com/docs/characters/character-controller-library/custom-abilities).
- **Conflito de API da CCL2:** o update do beta de 11-05 usa `Configuration`, `Input.StartCondition`, máscara de 128 labels, `AvatarAbilities.getAbilityManager(character)` e `:AddAbility()`. Ele marca `addAbilityForCharacter` e `removeAbilityForCharacter` como deprecated. A doc de 11-25 ainda mostra `Config`, 64 bits e a API anterior. Embora a doc seja mais nova, prefira o changelog, porque ela parece desatualizada, e confirme os tipos no pacote instalado. [CCL2](https://devforum.roblox.com/t/studio-beta-expanding-the-character-controller-library-new-default-abilities-custom-abilities-api/4863739), [DOC](https://create.roblox.com/docs/characters/character-controller-library/custom-abilities).
- [ANÚNCIO] Os benchmarks da própria Roblox vão da mesma velocidade do Humanoid até 2x (abril). Para a CCL2, ela informa 10–25% mais rápido em jogo ativo e até 1,5x em movimento estável. Não são testes independentes. [Base](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267), [CCL2](https://devforum.roblox.com/t/studio-beta-expanding-the-character-controller-library-new-default-abilities-custom-abilities-api/4863739).

#### Física, peso, rampas e plataformas

- [DOC] LinearVelocity mantém velocidade em linha, plano ou vetor. VectorForce aplica força constante. AlignPosition e AlignOrientation buscam posição e orientação. Os `BodyMover` são legados; a doc mapeia BodyPosition, BodyGyro e BodyVelocity para AlignPosition, AlignOrientation e LinearVelocity. [Mover constraints](https://create.roblox.com/docs/physics/mover-constraints).
- [DUMP] LinearVelocity começa com MaxForce=1000, ForceLimitsEnabled=true e ReactionForceEnabled=**true**. AlignPosition começa com MaxForce=10000, Responsiveness=10, RigidityEnabled=false e ReactionForceEnabled=false. [Dump](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json).
- [DOC] `AssemblyLinearVelocity` fica em studs/s. Escrever nela pode dar um movimento pouco realista. A doc prefere VectorForce para força contínua e ApplyImpulse para mudança instantânea. O efeito do impulso depende da massa. Se o servidor for dono da parte, altere-a no servidor. [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart).
- [ANÚNCIO] `BindToCollisionSummaries` entrega ponto, normal, área e velocidade relativa **antes** da resolução. Roda uma vez por frame, após a física, só no network owner, e não replica. CanCollide=false não gera summary, e partes não convexas podem gerar vários. [Collision Summaries](https://devforum.roblox.com/t/collision-summaries-api-detailed-collision-data-from-the-engine/4918568).
- [ANÚNCIO, 11-09] A correção da colisão de wedges estava **em rollout** e elimina wedge glides e flings. Não baseie locomoção nesses bugs. [Wedges](https://devforum.roblox.com/t/upcoming-fixes-for-wedge-part-collisions/4984595).

**Cliente: gravidade por personagem, só com ownership local (não para SA). Não executado no Studio.** Coloque em `StarterCharacterScripts`. O cliente controla o resultado, então isto não é segurança.

```lua
-- LocalScript
local RunService = game:GetService("RunService")
local root = script.Parent:WaitForChild("HumanoidRootPart") :: BasePart
local DESIRED_GRAVITY = 150 -- studs/s²

local attachment = Instance.new("Attachment")
attachment.Name = "GravityAttachment"
attachment.Parent = root

local force = Instance.new("VectorForce")
force.Attachment0 = attachment
force.RelativeTo = Enum.ActuatorRelativeTo.World
force.ApplyAtCenterOfMass = true
force.Force = Vector3.zero
force.Parent = root

RunService.PreSimulation:Connect(function()
	local difference = workspace.Gravity - DESIRED_GRAVITY
	force.Force = Vector3.yAxis * root.AssemblyMass * difference
end)
```

### Inferences

- **Escolha da base:** Humanoid serve quando a resposta padrão atende ao projeto. ControllerManager ou CCL permite calibrar aceleração e fricção. Um controller próprio dá mais controle, mas você passa a cuidar de rampas, degraus, plataformas, água, escadas, seats, respawn, streaming, animação e rede.
- Com ControllerManager, comece por AccelerationTime, DecelerationTime e fricção. Se a fricção for a trava, diminuir só o tempo não aumenta a aceleração. No ar, estime `a_max ≈ MoveMaxForce / AssemblyMass`. Roupas, Tools e peças soldadas podem mudar a massa; recalcule ou padronize o avatar.
- **LinearVelocity no plano** pode preservar a vertical, mas compete com as forças de Humanoid, CCL e outros movers. Use um dono de velocidade por eixo. Defina ForceLimits e ReactionForceEnabled explicitamente. AlignPosition é melhor para perseguir uma meta do que para locomoção comum.
- **Controller cinemático:** a cada passo, resolva sobreposições, faça sweeps, deslize pela normal, teste degrau acima, à frente e abaixo e confirme o piso andável com `normal:Dot(up)`. Um character ancorado fica com o servidor e não recebe a predição padrão do dono. Para resposta local sem SA, separe o corpo previsto da representação autoritativa; isso exige reconciliação. Não use TweenService como solver de colisão.
- **Plataformas:** para um controller próprio, obtenha a velocidade no ponto de contato com `floor:GetVelocityAtPosition(hit.Position)`. Combine-a uma só vez com a velocidade relativa e preserve-a na saída. Teste plataformas animadas por CFrame à parte, porque o deslocamento visual não garante velocidade física.
- **Degraus e rampas:** evite escadas visuais pequenas como colisão principal. Use uma rampa invisível com a mesma passagem. Um avatar alto ou baixo muda folgas e alcance; teste os extremos ou use Consistent Gameplay.
- **Peso percebido:** a massa sozinha não diferencia a queda. Combine g, velocidade terminal, tempos de aceleração e frenagem, pouso, câmera e áudio. Evite mudar Workspace.Gravity por personagem.
- `PivotTo` e CFrame são teletransportes, não um controle de força. Em teletransportes grandes, reinicie springs de câmera, solo, coyote e buffer.

### Gaps

- Não achei algoritmo, curva numérica de aceleração, degrau máximo ou contrato completo de plataformas móveis para Humanoid.
- Não confirmei se os bugs listados no lançamento da CCL ainda existem, nem o suporte exato da CCL2 a NPCs. Uma API para NPCs estava planejada em setembro.
- Não confirmei quais propriedades de ControllerManager e movers sofrem rollback completo no SA. O exemplo acima não deve ser portado sem essa verificação.

## 5.2 Câmera: perspectivas, colisão, enquadramento e lock-on

### Takeaway

A câmera Custom padrão já traz touch, gamepad, preferências, oclusão e VR. Uma câmera Scriptable atende a qualquer enquadramento, mas você precisa recriar esses comportamentos. Nunca acumule shake: o código interno lê a orientação do frame anterior, então o offset deve ser removido antes da atualização seguinte.

### Cited Findings

#### Propriedades e modos

- [DOC] `FieldOfView` é vertical, começa em **70°** e é limitado a **1–120°**. `FieldOfViewMode` escolhe qual FOV fica constante, com Vertical como padrão. `DiagonalFieldOfView` e `MaxAxisFieldOfView` são as alternativas. O FOV cobre a tela inteira, inclusive a área do notch. [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera).
- [DOC] CameraType inclui Custom, Scriptable, Fixed, Attach, Watch, Track, Follow e Orbital. CameraSubject não pode ser nil. Em Scriptable, atualize **CFrame e Focus** em cada frame. Focus orienta prioridades de detalhe e iluminação. [Customizing the camera](https://create.roblox.com/docs/workspace/camera), [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera).
- [DOC] `Camera:Interpolate` é deprecated. Use TweenService para cutscenes. `GetRenderCFrame()` inclui o movimento da cabeça em VR. [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera).
- [DOC] `TweenService:SmoothDamp(current, target, velocity, smoothTime, maxSpeed?, dt?)` devolve valor e velocidade. Aceita number, Vector2, Vector3 e CFrame. Passe a velocidade devolvida para a próxima chamada, sem alterá-la. [TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService).
- [DOC] StarterPlayer controla zoom, CameraMode, modos por device e oclusão. LockFirstPerson prende a 1ª pessoa e esconde o personagem, menos as Tools. O exemplo da doc de zoom usa Max=25 e Min=50, **na ordem errada**; mantenha Max ≥ Min. [Câmera](https://create.roblox.com/docs/workspace/camera).
- [DOC] `DevEnableMouseLock` só pode ser alterado no servidor e controla se o jogador pode usar Shift Lock. Com ele, o cursor fica no centro, o personagem acompanha a câmera e a visão vai para o ombro direito. O jogador também pode desligá-lo. [Player](https://create.roblox.com/docs/reference/engine/classes/Player).
- [DOC] MouseBehavior aceita Default, LockCenter e LockCurrentPosition. A doc recomenda MouseBehavior porque as APIs de Shift Lock caminham para a deprecation. [UserInputService](https://create.roblox.com/docs/reference/engine/classes/UserInputService).

#### Extensão da câmera padrão

- [ANÚNCIO] Para um fork do PlayerModule novo, ative `PlayerScriptsUseInputActionSystem` e desligue `CreateDefaultPlayerModule`. Evite funções internas como `GetControls()`, porque endpoints legados podem desaparecer. [IAS](https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416).
- [ANÚNCIO] As notas de 10-12 incluem `require("@rbx/PlayerModule")`, e as de 11-16 corrigem problemas relacionados. [10-12](https://create.roblox.com/docs/updates/2026-10-12), [11-16](https://create.roblox.com/docs/updates/2026-11-16). [ESPELHO] A superfície pública lida expõe `ControlModule.Enabled`, mas **nenhuma API de câmera**. [PlayerModule](https://github.com/MaximumADHD/Roblox-Client-Tracker/tree/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule).
- [ESPELHO] `BaseCamera:GetCameraLookVector()` lê `CurrentCamera.CFrame.LookVector`, e ClassicCamera parte do CFrame atual. Uma rotação de shake deixada no CFrame pode realimentar a câmera. [BaseCamera](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/BaseCamera.lua), [ClassicCamera](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/ClassicCamera.lua).
- [ESPELHO] A sensibilidade touch padrão cai até 25% perto do pitch vertical. [PlayerModule](https://github.com/MaximumADHD/Roblox-Client-Tracker/tree/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule).
- [DOC] `Humanoid.CameraOffset` é relativo à orientação do HumanoidRootPart, não à da câmera. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid).

#### Oclusão e transparência

- [DOC] **Zoom** aproxima a câmera, e **Invisicam** deixa obstáculos transparentes. A doc usa os limites de Transparency **<0,25** para Zoom e **<0,75** para Invisicam. [Câmera](https://create.roblox.com/docs/workspace/camera).
- [ESPELHO] Popper usa a projeção do near plane e FOV, respeita CanCollide, ignora água e exclui todos os personagens de jogadores. Poppercam também extrapola o movimento do Focus. Não li todo o algoritmo. [PlayerModule](https://github.com/MaximumADHD/Roblox-Client-Tracker/tree/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule).
- [DOC] `GetPartsObscuringTarget` devolve partes em ordem arbitrária e sem dados do hit. Terrain pode ocultar resultados. Não serve, sozinho, para achar a distância segura da câmera. [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera).
- [DOC] `LocalTransparencyModifier` só afeta o cliente. Opacidade final = `(1−Transparency)×(1−modificador)`, com a transparência limitada a 0–1. [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart). [ESPELHO] O TransparencyController padrão escreve nessa propriedade, pula Tools e pode disputar com scripts de braços em 1ª pessoa. [PlayerModule](https://github.com/MaximumADHD/Roblox-Client-Tracker/tree/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule).

#### Ortográfica, VR e streaming

- [ANÚNCIO] No beta ortográfico, `OrthographicSize` começa em **35** e aceita **0,001–100.000**. `OrthographicMode` aceita Vertical, Horizontal, Diagonal e MaxAxis. FieldOfView é ignorado, e aproximar a câmera não muda o tamanho aparente. [Ortográfica](https://devforum.roblox.com/t/studio-beta-build-2d-isometric-and-top-down-games-with-orthographic-camera/4966772).
- [ANÚNCIO] Limites conhecidos: sombras do sol incorretas, corte pelo near plane, specular/reflexos imprecisos e falta de suporte em VR. ViewportFrames continuam em perspectiva. O suporte por device ainda será informado. A antiga solução com FOV mínimo e grande distância causa z-fighting, falta de precisão e possível culling em hardware fraco. [Ortográfica](https://devforum.roblox.com/t/studio-beta-build-2d-isometric-and-top-down-games-with-orthographic-camera/4966772).
- [ANÚNCIO] `ViewStretch` (0,5–2, default 1) aparece no post desse beta e vale para perspectiva e ortográfica. O post sugere náusea ou tontura como efeitos, o que pede uma opção de movimento reduzido. Não confirmei se ele funciona em jogos publicados. [Ortográfica](https://devforum.roblox.com/t/studio-beta-build-2d-isometric-and-top-down-games-with-orthographic-camera/4966772).
- [DOC] Em VR, mantenha HeadLocked ligado por conforto e latência. Vignette, Stepped Rotation e 3rd Person Fixed Camera são opções do jogador; os scripts padrão as suportam, mas uma câmera própria deixa de receber atualizações. A meta da qualidade automática no Quest é 72 FPS. [VR guidelines](https://create.roblox.com/docs/production/publishing/vr-guidelines), [Camera](https://create.roblox.com/docs/reference/engine/classes/Camera).
- [DOC/ANÚNCIO] Frustum Streaming soma a região vista pela câmera ao streaming normal e pode aumentar uso de memória e CPU. Em Automatic, pode ativar com FOV estreito, movimento rápido na direção da câmera ou câmera distante. O modo é definido por player, no servidor. [Guia](https://create.roblox.com/docs/workspace/streaming/frustum), [ANÚNCIO](https://devforum.roblox.com/t/frustum-streaming-stream-what-your-players-see/4904553).
- [DOC] Para câmeras distantes, `AddReplicationFocus` e `RequestStreamAroundAsync` podem preparar a região. Use-os com moderação. Models Persistent ocupam memória de forma permanente. [Streaming techniques](https://create.roblox.com/docs/workspace/streaming/techniques).

### Inferences

| Câmera | Solução recomendada | Principal custo ou risco |
|---|---|---|
| 1ª pessoa | Custom com LockFirstPerson; braços locais presos à câmera | Transparência, clipping, sombras, VR e visão dos outros jogadores |
| 3ª pessoa | Custom e offset que sai antes do update seguinte | A interface interna pode mudar |
| Over-the-shoulder | CameraOffset para offsets simples; Scriptable para shoulder swap, mira e colisão | Reimplementar input e oclusão em Scriptable |
| Isométrica/top-down | Scriptable com perspectiva e FOV moderado; ortográfica só em protótipos no Studio | A perspectiva ainda altera tamanhos; o beta não publica |
| Lateral | Scriptable, eixo fixo, look-ahead e limites por região | Aspect ratio, profundidade e streaming |
| Lock-on | Escolha o alvo no cliente e mantenha a validade com histerese | Oclusão, multiplayer e mudança de alvo |

- **Câmera própria:** suavize pivot, look-ahead, zoom e ombro separadamente. Faça a colisão **depois**, com a pose desejada e o FOV final. Aproxime rápido ao achar um obstáculo e volte devagar quando o caminho abrir. Não suavize por trás da parede, porque isso atravessa geometria.
- Para o volume da colisão, calcule a metade do near plane com o FOV vertical e o aspect ratio. Use spherecast com raio e margem suficientes ou blockcast alinhado. Comece em um pivot seguro e faça um overlap query, porque um shapecast não vê sobreposição inicial. Se o pivot estiver preso, suba-o ou use a última pose válida. Limite casts e exclua o personagem local e os braços. Exclua outros personagens só por decisão de design.
- **Enquadramento:** a zona morta de tela reduz movimento em plataforma e câmera lateral. Use look-ahead com base na velocidade filtrada, nunca no input bruto. Limite separadamente os eixos horizontal, vertical e de profundidade. Ajuste o zoom ao espaço visível, e não só à resolução. Teste 4:3, 16:9, 21:9 e retrato, se houver suporte. Em retrato, talvez seja preciso reposicionar a câmera em vez de abrir o FOV.
- **Lock-on:** gere candidatos no cliente e pontue ângulo, distância e proximidade na tela. Exija linha de visão para entrar. Mantenha o alvo um pouco além do ângulo e distância de entrada, e tolere breves oclusões. Desfaça o lock ao morrer, sair do streaming, trocar de time ou por cancelamento. Mude de alvo com uma borda de input ou flick, não em todo frame. O servidor valida alvo, alcance e linha de visão; a câmera não autoriza dano.
- **Aim:** calcule o ponto de mira pela câmera estável, antes de shake e recoil visual. Depois confirme do muzzle ou origem de ataque até o ponto, para não atravessar paredes. A câmera não dá autoridade sobre um hit.
- Para **braços em 1ª pessoa**, use um modelo só local, sem colisão, query ou sombra quando não forem necessários. Exclua-o dos casts e mantenha o ataque visível para os outros jogadores em um modelo separado. O FOV de viewmodel separado não tem suporte confirmado; compense com modelo e distância, e teste clipping. ViewportFrame pode isolar a renderização, mas não é um equivalente direto e tem limites de iluminação e profundidade.
- Suavização independente de FPS: use SmoothDamp com `dt` ou `alpha = 1 - math.exp(-taxa * dt)`. Um `Lerp(alpha)` fixo em cada frame muda com a taxa de frames. Reinicie a velocidade de SmoothDamp em teletransporte, troca de alvo ou corte de câmera.
- A câmera padrão em VR deve ficar sem shake, roll e FOV animado. Não escreva no CFrame para simular movimento da cabeça. Pense em 3ª pessoa fixa, stepped turns e vinheta antes de suavizar rotações.

### Gaps

- Não achei contrato público para estender CameraModule, nem garantia de que os offsets em Camera−1/Camera+1 continuem compatíveis após updates. É uma técnica inferida do espelho. Teste todos os CameraTypes usados.
- Não li todo o Popper. Não confirmei número de casts, tratamento de Terrain ou custo na versão atual.
- Não confirmei quando a câmera ortográfica ou `ViewStretch` poderão ser usados em jogos publicados.
- Não achei FOV separado para viewmodels, e não confirmei paridade de iluminação ou profundidade de ViewportFrame.

## 5.3 Controles: mapeamento, responsividade, latência, zonas mortas e toque

### Takeaway

Use o IAS em projetos novos. O `MouseDelta` do IAS é uma **velocidade em pixels por segundo**, e um bug da doc o descreve como pixels. Já existe uma dead zone configurável no dump oficial (0,1–1), mas sem documentação. Não some uma segunda sem medir o resultado.

### Cited Findings

#### IAS, UIS e CAS

- [DOC] Um InputContext começa com Enabled=true, Priority=1000 e Sink=false. O guia usa Priority=2000 com Sink para agir antes dos contextos padrão do PlayerScripts. [IAS](https://create.roblox.com/docs/input/input-action-system), [InputContext](https://create.roblox.com/docs/reference/engine/classes/InputContext).
- [DOC] InputAction aceita Bool, Direction1D, Direction2D, Direction3D e ViewportPosition. **`StateChanged` não repete enquanto o stick fica parado fora do centro**; consulte `GetState()` por frame. Pressed e Released só existem em Bool. Desativar a ação limpa seu estado. `InputAction:Fire` é deprecated; use `InputBinding:Fire` com Type Scriptable. [InputAction](https://create.roblox.com/docs/reference/engine/classes/InputAction).
- [DOC/DUMP] InputBinding começa com PressedThreshold=0,5, ReleasedThreshold=0,2, ResponseCurve=1, Scale=1 e ClampMagnitudeToOne=true. A curva quadrática aceita 1–10 e só vale para thumbsticks em Direction2D. Os modificadores precisam ser pressionados antes da tecla principal. [InputBinding](https://create.roblox.com/docs/reference/engine/classes/InputBinding), [Dump](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json).
- [DOC] O enum diz que, no IAS, **MouseDelta e TouchDelta são pixels por segundo**, e TouchPinch é px/s em Direction1D. TouchPosition é a posição no viewport. [KeyCode](https://create.roblox.com/docs/reference/engine/enums/KeyCode). [ANÚNCIO] O post de junho também descreve velocidade. [IAS](https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416).
- **Conflito resolvido:** o [guia de IAS](https://create.roblox.com/docs/input/input-action-system) diz que MouseDelta está em pixels, com Scale=0,01. O enum, o anúncio e o `CameraInput` do espelho indicam taxa; o espelho calcula `GetState() * dt`. Prefira px/s e multiplique **uma vez** por `dt`. [CameraInput](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/CameraInput.lua). `UIS:GetMouseDelta()` é outra API: devolve deslocamento, não velocidade, e só funciona com o mouse travado. Ela já inclui a sensibilidade do jogador. [UIS](https://create.roblox.com/docs/reference/engine/classes/UserInputService).
- [DOC] UserInputService (UIS) segue atual para estado de device e eventos. A doc de ContextActionService (CAS) não recomenda `BindAction` e métodos relacionados em trabalhos novos e diz que há planos de deprecation. **CAS ainda não está deprecated.** [CAS](https://create.roblox.com/docs/reference/engine/classes/ContextActionService).
- [DOC] PreferredInput pode mudar durante a sessão. Os valores são KeyboardAndMouse, Gamepad, Touch e MicroGamepad. [UIS](https://create.roblox.com/docs/reference/engine/classes/UserInputService). MicroGamepad entrou nas [notas de 09-28](https://create.roblox.com/docs/updates/2026-09-28) [ANÚNCIO].
- [DOC] `gameProcessedEvent=true` informa que a engine já tratou o input, em geral na UI. Não é uma regra geral para ignorar releases. [UIS](https://create.roblox.com/docs/reference/engine/classes/UserInputService).
- [DOC] `GuiObject.InputSink` aceita None, Activate e All. O default é Activate em GuiButtons e None nos demais. [GuiObject](https://create.roblox.com/docs/reference/engine/classes/GuiObject). As [notas de 09-14](https://create.roblox.com/docs/updates/2026-09-14) dizem que isso permite deprecar `Active` [ANÚNCIO]; não achei tag Deprecated na página. Sink de UI e Sink de InputContext são controles diferentes.
- [ANÚNCIO/STAFF] Não há UI oficial de remapping para jogadores. O post de junho diz que a Roblox explora suporte nativo, e staff disse em 10-29 que pretende pesquisar o tema. [IAS](https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416), [IAM](https://devforum.roblox.com/t/full-release-input-action-manager/4965021). As propriedades dos bindings podem ser mudadas em runtime. [InputBinding](https://create.roblox.com/docs/reference/engine/classes/InputBinding).
- [DOC] As KeyCodes seguem a posição física da tecla. `GetStringForKeyCode` e `GetImageForKeyCode` fornecem o rótulo correto, e `PreferredBinding` ajuda nos prompts. [UIS](https://create.roblox.com/docs/reference/engine/classes/UserInputService), [InputAction](https://create.roblox.com/docs/reference/engine/classes/InputAction). As [notas de 08-17](https://create.roblox.com/docs/updates/2026-08-17) mencionam as posições físicas [ANÚNCIO].

#### Zonas mortas

- [STAFF, MetaVars, 2025-08-28] O IAS já aplicava dead zones, que seriam configuráveis no futuro. [Resposta](https://devforum.roblox.com/t/client-beta-input-action-system-is-now-available-to-publish-in-experiences/3890979/79). [COMUNIDADE] Um usuário relatou cerca de 12% em 08-26 no mesmo tópico; não é valor oficial.
- [DUMP] `InputBinding.Deadzone` é pública e sem restrição: `NumberRange`, default **0,1–1**. Ela aparece no [dump oficial de 11-17](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json). Não aparece na [página de InputBinding](https://create.roblox.com/docs/reference/engine/classes/InputBinding), atualizada em **2026-11-30T23:42:55Z**, nem no repositório de 11-25. Não achei anúncio. O nome e o default existem; a fórmula, a forma e o significado do segundo número **não foram confirmados**.
- [ESPELHO] O novo PlayerModule define o movimento como `NumberRange.new(0.2, 1)` sob a FFlag `UserPlayerScriptsMoveDeadzone`, cujo valor ao vivo é desconhecido. O Gamepad.lua legado usa 0,2. Esses valores não provam o tratamento do UIS nem o da câmera. [Espelho](https://github.com/MaximumADHD/Roblox-Client-Tracker/tree/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts).
- [ESPELHO] O ClassicThumbstick touch usa zona radial reescalada de 0,05. O DynamicThumbstick usa raio de 2 vezes um fator de escala. São detalhes internos. [Espelho](https://github.com/MaximumADHD/Roblox-Client-Tracker/tree/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/ControlModule).

#### Touch, tela e sensores

- [DOC] `DevTouchMovementMode` pode ser UserChoice, DynamicThumbstick, ClickToMove ou Scriptable. Thumbstick, DPad e Thumbpad são deprecated. [Enum](https://create.roblox.com/docs/reference/engine/enums/DevTouchMovementMode).
- [DOC] Botões touch próprios podem usar `InputBinding.UIButton`; UIModifier também existe. [InputBinding](https://create.roblox.com/docs/reference/engine/classes/InputBinding). As [notas de 08-03](https://create.roblox.com/docs/updates/2026-08-03) descrevem melhorias de multitouch [ANÚNCIO].
- [DOC] UIS oferece TouchTap, TouchTapInWorld, TouchLongPress, TouchPan, TouchPinch, TouchRotate, TouchSwipe, TouchStarted, TouchMoved e TouchEnded. Os gestos contínuos informam estado. Nas páginas lidas não há opções de limiar. [UIS](https://create.roblox.com/docs/reference/engine/classes/UserInputService).
- [ANÚNCIO, 04-30] O layout padrão do thumbstick e do botão de pulo mudou. O post cita cerca de 60 px das laterais. Revise a sobreposição de UI. [CCL base](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267). [ESPELHO] Com a CCL ativa, os botões da biblioteca substituem TouchJump. [ControlModule](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/ControlModule/init.lua).
- [DOC] `ScreenInsets=CoreUISafeInsets` é indicado para UI interativa. Há também None, DeviceSafeInsets e TopbarSafeInsets, e as APIs `GetInsetArea` e `TopbarInset`. [Enum ScreenInsets](https://create.roblox.com/docs/reference/engine/enums/ScreenInsets), [GuiService](https://create.roblox.com/docs/reference/engine/classes/GuiService).
- [DOC/DUMP] `ViewportDisplaySize` só informa Small, Medium ou Large. `ViewportSizeInMM` é restrito a RobloxScriptSecurity. Portanto, **não há API pública de tamanho físico/DPI entre as que encontrei**. `IsTenFootInterface()` é deprecated e não prova que o jogador usa um console. [GuiService](https://create.roblox.com/docs/reference/engine/classes/GuiService), [Dump](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json).
- [DOC] UIS informa GyroscopeEnabled, rotação do device e AccelerometerEnabled. `DeviceRotationChanged` só dispara com a janela em foco. [UIS](https://create.roblox.com/docs/reference/engine/classes/UserInputService). A lista de [KeyCode](https://create.roblox.com/docs/reference/engine/enums/KeyCode) consultada não inclui um input de giroscópio. O giroscópio de gamepad não foi confirmado.

#### Latência

- [DOC] A 60 FPS, um frame tem 16,67 ms. [INFERÊNCIA] Taxas altas reduzem o tempo até o próximo frame, mas não removem atraso do device, rede, tela ou áudio. [Identify](https://create.roblox.com/docs/performance-optimization/identify).
- [DOC] `Player:GetNetworkPing()` devolve o RTT da rede em **segundos**, sem incluir desserialização e processamento. Não mede latência de input até a tela. [Player](https://create.roblox.com/docs/reference/engine/classes/Player).

**Cliente: câmera ligada a uma ação IAS. Não executado no Studio.** Espera `ReplicatedStorage.Inputs.CameraContext.Look`, uma InputAction `Direction2D`. Este módulo calcula o giro, e sua câmera Scriptable deve consumi-lo. A escala do MouseDelta converte px/s em rad/s, e a do stick já é rad/s. Os dois são taxas e recebem `dt` uma vez.

```lua
-- ModuleScript exigido por um LocalScript
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local look = ReplicatedStorage.Inputs.CameraContext.Look :: InputAction
local yaw, pitch = 0, 0
local CameraLook = {}

function CameraLook.step(dt: number): CFrame
	local rate = look:GetState() :: Vector2 -- rad/s após Scale no binding
	yaw -= rate.X * dt
	pitch = math.clamp(pitch - rate.Y * dt, math.rad(-70), math.rad(75))
	return CFrame.fromOrientation(pitch, yaw, 0)
end

return CameraLook
```

Chame `CameraLook.step(dt)` uma vez por frame, em RenderPriority.Camera. Teste sinais e escala com cada device antes de expor inversão e sensibilidade.

### Inferences

- **Mapeamento:** crie ações pelo sentido ("Atacar"), com bindings separados por device. Uma tela de remapping deve detectar conflitos, preservar menu e acessibilidade, dividir os esquemas por device, oferecer restaurar padrão e atualizar prompts ao trocar PreferredInput. Salve KeyCodes como **nomes/valores validados**, nunca por instância, e valide de novo ao carregar.
- **Edges e continuidade:** use Pressed para tap, pulo e buffer. Use GetState para movimento, mira e hold. Ao abrir menu, perder foco, morrer ou desligar contexto, limpe holds e buffers.
- **Stick próprio:** se você usa UIS, e não IAS, uma zona radial reescalada evita o salto na borda: se `m <= inner`, retorne zero; senão, `direção × clamp((m-inner)/(outer-inner), 0, 1)`. Meça primeiro o valor bruto no device. No IAS, **não aplique outra por padrão**. Compare `GetState()` perto do centro, na diagonal e no máximo.
- Ajuste a câmera em três etapas: faixa do stick, curva e velocidade em rad/s. Mouse e touch precisam de escalas próprias. Ofereça inversão por eixo e sensibilidades separadas. Verifique 30, 60 e 120 FPS com o mesmo gesto físico; o giro total deve ser equivalente, salvo ruído do device.
- **Touch:** reserve o dedo que iniciou cada gesto e cancele em TouchEnded ou perda de foco. Separe joystick, olhar e botão por região, mas permita mudar tamanho e posição. Diferencie tap e arrasto por distância **e** tempo. Ofereça uma ação visível equivalente para cada swipe, pinch ou long press. Não use o tamanho em pixels como medida física.
- **Segurança e UI:** um botão dentro de safe area não garante conforto. Teste com mãos, capas, modo retrato e landscape, notch, teclado virtual e canhotos. Se `gameProcessedEvent` chega true no início, não inicie a ação do jogo. Ainda escute o release de ações já iniciadas para evitar input preso.
- **Latência percebida:** responda no frame do input com pose, som e efeito locais. Mantenha as confirmações autoritativas separadas. Evite `task.wait`, remote ou carregamento no caminho crítico. Faça preload e mostre logo um estado "tentando" quando uma ação depender do servidor.
- O giroscópio mobile pode somar pequenos movimentos à mira. Precisa de opt-in, calibração, limite de velocidade, pausa sem foco e controle alternativo. A conversão de eixos muda com a orientação; teste em aparelhos reais.

### Gaps

- **Não confirmei a fórmula de `InputBinding.Deadzone`, sua compatibilidade entre versões nem a dead zone do valor bruto de thumbstick no UIS.** A propriedade existe no dump, mas seu uso deve ser protegido por uma verificação da versão adotada e por testes.
- Não achei orçamento ou medição oficial de latência de input até o fóton, nem API para medi-la. Números dados por usuários foram excluídos.
- Não confirmei taxa, eixos ou disponibilidade de giroscópio por modelo, nem giroscópio em gamepad.
- Não achei limiares documentados dos gestos touch. Os 60 px do novo layout não devem virar layout fixo.

## 5.4 Assistências: coyote time, input buffering, correção de borda e magnetismo

### Takeaway

Roblox não tem coyote time e buffering prontos e documentados no Humanoid. Dá para implementar ambos com estados e bordas de input. Na CCL2, TimedLabels são uma boa base, mas a API segue em beta. Magnetismo e correção devem ser pequenos, limitados e verificados pela mesma autoridade que controla o movimento ou hit.

### Cited Findings

- [DOC] `UserInputService.JumpRequest` pode disparar **várias vezes** para um pedido e não dispara sem Character. [UIS](https://create.roblox.com/docs/reference/engine/classes/UserInputService). [ESPELHO] O controle padrão lê a ação de pulo e atualiza `Humanoid.Jump` por frame. Segurar o botão, portanto, continua pedindo pulos. [ControlModule](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/ControlModule/init.lua).
- [DOC] Para InputAction Bool, `Pressed` dá a borda. [InputAction](https://create.roblox.com/docs/reference/engine/classes/InputAction).
- [DOC] `GetState`, `StateChanged` e `FloorMaterial` ajudam a detectar suporte no Humanoid. FreeFalling(false) não prova pouso. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid).
- [DOC] Na CCL, um TimedLabel pode ser definido em OnStart ou OnStop, e Consumes pode removê-lo. [Custom abilities](https://create.roblox.com/docs/characters/character-controller-library/custom-abilities).
- [DOC] Para prever estado no SA, guarde-o em atributos e atualize-o em BindToSimulation com `time()`. O callback pode repetir. [SA](https://create.roblox.com/docs/projects/server-authority), [Técnicas](https://create.roblox.com/docs/projects/server-authority/techniques).
- [DOC] Shape casts ignoram a sobreposição inicial. Combine-os com uma overlap query. [WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot).
- [ANÚNCIO] RaycastParams.Margin serve para detectar o chão ou parede um pouco antes do contato. Um thin spherecast custa quase o mesmo que um raycast, segundo a Roblox, e ajuda com pequenas frestas. [Shapecasts](https://devforum.roblox.com/t/upgrading-shapecasts-margins-size-gradients-optimizations-and-more/4963119).
- [DOC] O servidor valida tipos, NaN, distância, tempo, permissões e taxa. Tudo que vem do cliente pode ser forjado. [Client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary).

**Cliente: coyote e buffer para Humanoid com ownership local. Não executado no Studio; não usar em SA.** Coloque em `StarterCharacterScripts`. Precisa de uma ação Bool `ReplicatedStorage.Inputs.Gameplay.Jump`, com bindings de teclado e gamepad iguais aos padrão, em um contexto sem Sink. O controle padrão continua cuidando do pulo normal e do botão segurado. Este script só cuida do coyote e do tap solto antes do pouso. **O botão touch padrão não é um UIButton seu:** para cobrir touch, crie um botão próprio ligado à ação e teste a ação e o pulo nativo juntos.

```lua
-- LocalScript
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local humanoid = script.Parent:WaitForChild("Humanoid") :: Humanoid
local jump = ReplicatedStorage:WaitForChild("Inputs"):WaitForChild("Gameplay")
	:WaitForChild("Jump") :: InputAction
local COYOTE, BUFFER = 0.10, 0.12 -- segundos
local supportedAt, pressedAt = -math.huge, -math.huge
local jumpConsumed = false

local function onSupportedState()
	local state = humanoid:GetState()
	return (state == Enum.HumanoidStateType.Running
		or state == Enum.HumanoidStateType.Landed)
		and humanoid.FloorMaterial ~= Enum.Material.Air
end

jump.Pressed:Connect(function()
	pressedAt = os.clock()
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
	local supported = onSupportedState()
	if supported then
		supportedAt = now
		jumpConsumed = false
	end

	local buffered = now - pressedAt <= BUFFER
	local coyote = state == Enum.HumanoidStateType.Freefall
		and now - supportedAt <= COYOTE and not jumpConsumed
	local releasedBuffer = supported and not jump:GetState()
	if buffered and (coyote or releasedBuffer) and humanoid.Health > 0
		and humanoid:GetStateEnabled(Enum.HumanoidStateType.Jumping) then
		jumpConsumed = true -- não espera o evento Deferred
		supportedAt, pressedAt = -math.huge, -math.huge
		humanoid:ChangeState(Enum.HumanoidStateType.Jumping)
	end
end)
```

O timestamp usa a chegada do evento, não o instante físico do botão. O script é por Character e recomeça no respawn. Verifique no playtest: pulo simples, tap no ar, hold, queda, escada, água, seat, dois taps, morte, respawn, pouca cobertura de chão, queda com velocidade alta e latência. Compare o ápice de um pulo normal com o de um coyote jump, porque não confirmei se `ChangeState(Jumping)` zera a velocidade vertical da queda.

### Inferences

- **Aterramento confiável:** no Humanoid, combine estado permitido e FloorMaterial. Em um controller próprio, use um sweep curto e amplo a partir da base, teste a inclinação e faça o overlap inicial. Só aceite snap se a velocidade normal não estiver saindo do piso. Guarde separadamente "tocou", "está apoiado" e "pode pular". Não use um único raycast central em bordas.
- **SA:** guarde em atributos o estado autoritativo e previsto do pulo, como SupportedAt, JumpPressedAt e LastInputSerial. Processe o InputAction do Player em BindToSimulation. Identifique pressões que mudam entre passos e consuma a mesma uma só vez no estado simulado. Não dependa de um evento render que o servidor e a resimulação não repetem.
- **CCL2:** configure `TimedLabels` no OnStop da habilidade de chão e use o label para abrir a janela do pulo, com `Consumes` ao iniciar. O buffer precisa de outro label ou State criado na borda do botão. Como a habilidade Jumping padrão também responde ao input, substitua-a ou coordene labels e exclusão. **Não copie os nomes antigos da doc sem conferir a API do beta de 11-05.**
- **Canto/teto:** se o pulo prende apenas de um lado, faça um cast para cima na pose atual e em pequenos deslocamentos laterais. Aceite a menor correção livre, com limite por tentativa. Verifique o volume inteiro no destino e não atravesse paredes finas. Não corrija enquanto a intenção vai contra ela. O movimento usa a mesma autoridade do personagem; no SA, faça a correção dentro da simulação.
- **Borda (ledge):** confirme a parede à frente com um cast, encontre o topo com outro cast para baixo e teste o volume final. Exija altura, normal, espaço livre e velocidade/intenção válidos. Um snap vertical curto corrige um quase pouso; um mantle é uma ação anunciada com animação. Teste rampas, plataformas móveis, modelos que atravessam os limites de streaming e avatares extremos.
- **Magnetismo:** limite distância, ângulo e velocidade de correção. Pontue alvos e mantenha o escolhido com histerese. Para mira, tente reduzir a sensibilidade perto do alvo antes de puxar a câmera. Nunca puxe por trás de parede. Aplique por device e ofereça força/desligamento, principalmente em PvP. Evite trocar alvo enquanto a pessoa corrige contra a ajuda. Essa ajuda afeta o input ou a apresentação, não a decisão do servidor.
- **Validação:** para locomoção Automatic, o servidor limita o resultado por velocidade, teletransportes autorizados e zonas. Uma tolerância de ping reduz falsos positivos, mas não prova a ação. Em hits, confirme cooldown, estado, time, distância, linha de visão e origem plausível. Não aceite um "fui ajudado" ou um dano enviado pelo cliente.

### Gaps

- Não confirmei como Humanoid define a velocidade vertical ao chamar `ChangeState(Jumping)` durante a queda, nem a ordem exata com um pulo nativo no mesmo passo. O exemplo precisa de playtest em todos os estados.
- Não achei tolerância oficial de chão, coyote, buffer, correção, altura de mantle ou aim assist. Os tempos acima são exemplos, não defaults.
- Não encontrei aim assist ou lock-on competitivo pronto em PlayerModule. Também não confirmei suporte de SA a todos os membros necessários para um mantle previsto.

## 5.5 Juice: hit stop, shake, squash, partículas, som e háptica

### Takeaway

Todos esses efeitos podem ser feitos, mas devem rodar no cliente. Hit stop pausa poses e efeitos locais, nunca a física ou o servidor inteiro. O shake sai antes de a câmera padrão rodar. O squash fica em um visual sem efeito sobre colisões. A háptica é um reforço, sem garantia de motor em todos os devices.

### Cited Findings

#### Hit stop e animação

- [DOC] `AnimationTrack:AdjustSpeed(0)` pausa uma track, e um valor negativo a toca ao contrário. `Speed` inicia em Play. Para usar TimePosition, a track precisa estar tocando. `TimePosition` não replica. Não encontrei nessa página uma garantia de replicação específica de AdjustSpeed. [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack).
- [DOC] `GetMarkerReachedSignal` conecta um evento a um marcador da animação, mas não é uma autoridade de dano. [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack). [ANÚNCIO] No SA, AdjustSpeed pode ser chamado na simulação, mas não guarde a track entre frames. [SA](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993), [DOC](https://create.roblox.com/docs/projects/server-authority).
- [DOC] `ParticleEmitter.TimeScale` aceita **0–1**, e 0 congela partículas. Serve ao hit stop, sem pausar o restante do jogo. [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter).

#### AJU, Motor6D, Bones e squash

- [ANÚNCIO, 2026-05-27] A fase 2 do AJU ativa AnimationConstraints e BallSocketConstraints em R15 quando AvatarJointUpgrade=Default. `IsKinematic` continua **true** por padrão, para manter o comportamento de Motor6D. R6 não é afetado [STAFF]. Há opt-out temporário, e a meta da fase 3 é o fim do ano. [AJU fase 2](https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414).
- [DOC] Em AnimationConstraint, Part0, Part1, C0 e C1 são aliases **somente leitura**. Não escreva neles nem em RigAttachment.CFrame, porque isso prejudica retargeting e performance. `IsKinematic=false` ativa a simulação física com MaxForce e MaxTorque. [AnimationConstraint](https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint).
- [DOC/ANÚNCIO] Para pose procedural, multiplique `Transform` em PreSimulation, depois do Animator. Se `Animator.EvaluationThrottled` for true, não some outra vez sobre a pose antiga. Transforms são aplicados em lote antes da física. [AnimationConstraint](https://create.roblox.com/docs/reference/engine/classes/AnimationConstraint), [Animator](https://create.roblox.com/docs/reference/engine/classes/Animator), [AJU](https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414). [STAFF, 07-10] No SA, escreva em BindToSimulation, e não nesse evento. [SA](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993).
- [STAFF, 05-29/30] Mudar RigAttachment constantemente pode exigir recalcular o rig. Havia um bug nesse recálculo, e a equipe discutia uma API para pilhas de transformações persistentes. Não é promessa de lançamento. [AJU](https://devforum.roblox.com/t/avatar-joint-upgrade-aju-phase-2-rollout-updated-migration-recommendations/4656414).
- [DOC] `Bone.Transform` e `Motor6D.Transform` não replicam. Motor6D ainda serve a rigs mecânicos que não são avatares. [Bone](https://create.roblox.com/docs/reference/engine/classes/Bone), [Motor6D](https://create.roblox.com/docs/reference/engine/classes/Motor6D).
- [DOC] `Model:ScaleTo` altera partes, juntas, forças, velocidades, emissores e distâncias de som, não só o visual. `BasePart.Size` também influencia massa, com mínimo visual de 0,001 e físico de 0,05 por eixo. Logo, nenhum dos dois é um squash visual neutro. [Model](https://create.roblox.com/docs/reference/engine/classes/Model), [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart).

#### Câmera e tempo

- [ESPELHO] Como visto em 5.2, a câmera padrão pode ler o CFrame anterior, inclusive a rotação de shake. Por isso, não deixe esse offset para o update seguinte. [BaseCamera](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/72ebd4e60e7f916751bc98209bf43ac35a2b35e3/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/BaseCamera.lua).
- [DOC] Tween interpola propriedades de uma instância; SmoothDamp responde a metas que mudam. [TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService).

#### Partículas, Beam, Trail e Highlight

- [DOC] `ParticleEmitter:Emit(n)` pede a emissão imediata de `n`, com default **16**. O guia limita Rate a **400/s por emissor, ou 100/s no mobile**, e Lifetime a **20 s**. Flipbooks têm limite de 30 FPS. O mobile tem limites de partículas na tela bem menores. [Particle emitters](https://create.roblox.com/docs/effects/particle-emitters), [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter).
- [ANÚNCIO, 2026-11-05] A Roblox **trabalha em** uma melhoria para que Rate não reduza tanto a emissão em níveis baixos. Isso ainda não foi anunciado como lançado e não informa como `Emit` é tratado. [Quality](https://devforum.roblox.com/t/increasing-the-minimum-draw-distance-to-500-studs-and-other-auto-quality-level-improvements/4977292).
- [DOC] Desligar ParticleEmitter.Enabled mantém as partículas existentes, e `Clear()` as remove. Use Enabled=false e Clear para o Trail. Beam é uma Bézier cúbica entre Attachments. [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter), [Trail](https://create.roblox.com/docs/reference/engine/classes/Trail), [Beam](https://create.roblox.com/docs/reference/engine/classes/Beam). [ANÚNCIO, 11-05] Em qualidade baixa, Beams deixaram de perder tantos segmentos. [Quality](https://devforum.roblox.com/t/increasing-the-minimum-draw-distance-to-500-studs-and-other-auto-quality-level-improvements/4977292).
- [DOC] Até **255 Highlights** são exibidos ao mesmo tempo por cliente; extras são ignorados sem aviso. **Highlights desativados também ocupam o limite**, então destrua os que não usa. O primeiro pode custar até 1 ms de GPU no mobile, e os demais devem acrescentar pouco. DepthMode aceita AlwaysOnTop e Occluded. [Highlight](https://create.roblox.com/docs/reference/engine/classes/Highlight).

#### Áudio e háptica

- [DOC] A doc chama Sound de legado e indica os objetos novos para mais controle. Isso **não torna Sound deprecated**. Sound e SoundGroup continuam utilizáveis. O novo grafo liga AudioPlayer a efeitos, AudioEmitter/AudioListener ou AudioDeviceOutput por Wires. [Sound](https://create.roblox.com/docs/sound), [Audio](https://create.roblox.com/docs/audio).
- [DOC/DUMP] `Sound.Volume` vai de **0–10**, com default **0,5**. AudioPlayer.Volume e AudioFader.Volume também vão de 0–10, com default 1. O limite de AudioFader subiu de 3 para 10 em 10-26. [Sound](https://create.roblox.com/docs/reference/engine/classes/Sound), [AudioPlayer](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer), [AudioFader](https://create.roblox.com/docs/reference/engine/classes/AudioFader), [notas](https://create.roblox.com/docs/updates/2026-10-26), [dump](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json).
- [DUMP] Sound começa com RollOff Inverse, mínimo 10 e máximo 10000. AudioEmitter começa com faixa de distância **4–10000**. Trocar de API sem recalibrar pode mudar a mixagem. [Dump](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json).
- [DOC] `SoundService:PlayLocalSound` toca uma cópia só para o cliente. `Sound.PlayOnRemove` toca ao remover Sound ou um ancestral. [SoundService](https://create.roblox.com/docs/reference/engine/classes/SoundService), [Sound](https://create.roblox.com/docs/reference/engine/classes/Sound).
- [DOC] `AudioPlayer:Play(atTime)` agenda áudio com o relógio `SoundService:GetMixerTime()`, em segundos e com precisão de sample. Esse relógio difere entre máquinas e não sincroniza clientes. A API **não mede a latência de saída**, que varia com alto-falante, sistema e Bluetooth. [AudioPlayer](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer), [SoundService](https://create.roblox.com/docs/reference/engine/classes/SoundService).
- [DOC] `ContentProvider:PreloadAsync` espera por assets e informa AssetFetchStatus, mas continua se algum falhar. [ContentProvider](https://create.roblox.com/docs/reference/engine/classes/ContentProvider).
- [DOC] Um Sound ou AudioPlayer preso a um objeto 3D para quando esse objeto sai do streaming. [Streaming](https://create.roblox.com/docs/workspace/streaming/techniques).
- [DOC] HapticEffect funciona em muitos iPhone, Pixel e Samsung Galaxy, e em gamepads Xbox e PlayStation e Quest Touch. Os tipos são Custom, UIHover, UIClick (default), UINotification, GameplayExplosion e GameplayCollision. [HapticEffect](https://create.roblox.com/docs/reference/engine/classes/HapticEffect).
- [DOC] `SetWaveformKeys` recebe FloatCurveKeys com tempo em **milissegundos** e intensidade 0–1. `Position` e `Radius` definem os motores afetados, com Radius padrão 3. Os motores variam por device; gamepad large left/right não é compatível com PC. [HapticEffect](https://create.roblox.com/docs/reference/engine/classes/HapticEffect).
- [DOC] `Ended` não dispara em efeitos com loop nem depois de Stop. [HapticEffect](https://create.roblox.com/docs/reference/engine/classes/HapticEffect). **HapticService foi substituído por HapticEffect e está deprecated.** Seus motores seguiam a preferência de háptica; a doc não afirma a mesma regra para HapticEffect. [HapticService](https://create.roblox.com/docs/reference/engine/classes/HapticService).

**Cliente: shake com a câmera padrão. Não executado no Studio.** LocalScript em `StarterPlayerScripts`; ligue a função à confirmação visual ou à ação local. Mexe apenas na rotação e para com Reduce Motion e em VR.

```lua
local GuiService = game:GetService("GuiService")
local RunService = game:GetService("RunService")
local VRService = game:GetService("VRService")
local trauma = 0
local lastCamera: Camera?, base: CFrame?, written: CFrame?

local function addTrauma(amount: number)
	trauma = math.clamp(trauma + amount, 0, 1)
end

RunService:BindToRenderStep("ShakeRestore", Enum.RenderPriority.Camera.Value - 1, function()
	if lastCamera and base and written and lastCamera.CFrame:FuzzyEq(written, 1e-4) then
		lastCamera.CFrame = base -- só desfaz se ninguém mudou a câmera
	end
	lastCamera, base, written = nil, nil, nil
end)

RunService:BindToRenderStep("ShakeApply", Enum.RenderPriority.Camera.Value + 1, function(dt)
	trauma = math.max(0, trauma - 1.8 * dt)
	local camera = workspace.CurrentCamera
	if not camera or trauma == 0 or GuiService.ReducedMotionEnabled or VRService.VREnabled then
		return
	end
	local t, power = os.clock() * 18, trauma * trauma
	local x = math.noise(1, t, 0) * math.rad(1.2) * power
	local y = math.noise(2, t, 0) * math.rad(1.2) * power
	lastCamera, base = camera, camera.CFrame
	camera.CFrame = base * CFrame.Angles(x, y, 0)
	written = camera.CFrame -- valor depois de escrito
end)
```

A mira deve usar a pose sem shake, de preferência de um módulo que guarde `base`. Ajuste a amplitude ao FOV e limite a soma de eventos. Depois de atualizar o PlayerModule, teste câmera parada por um minuto com shake contínuo e verifique se o yaw e o pitch não derivam. Faça isso também com touch, gamepad e câmera seguindo um alvo. Se outro script escreve em Camera depois desta rotina, integre os efeitos em um só compositor.

**Cliente: hit stop de um personagem, fora do SA. Não executado no Studio.** Guarde uma geração por Animator, para que um efeito antigo não desfaça outro mais novo. Não restaura tracks que outro sistema mudou durante a pausa.

```lua
local generations: {[Animator]: number} = setmetatable({}, {__mode = "k"}) :: any
local frozen: {[Animator]: {[AnimationTrack]: number}} = setmetatable({}, {__mode = "k"}) :: any

local function hitStop(animator: Animator, seconds: number)
	local generation = (generations[animator] or 0) + 1
	generations[animator] = generation
	local tracks = frozen[animator] or {}
	frozen[animator] = tracks
	for _, track in animator:GetPlayingAnimationTracks() do
		if tracks[track] == nil and track.Speed ~= 0 then
			tracks[track] = track.Speed
			track:AdjustSpeed(0)
		end
	end
	task.delay(math.clamp(seconds, 0, 0.12), function()
		if generations[animator] ~= generation then return end
		for track, speed in tracks do
			if track.IsPlaying and track.Speed == 0 then
				track:AdjustSpeed(speed)
			end
		end
		frozen[animator] = nil
	end)
end
```

Aplique a atacantes e alvos só como apresentação no cliente. Teste se AdjustSpeed no personagem do próprio jogador aparece para os demais, já que sua replicação não foi confirmada. Para esconder a replicação dos outros jogadores, use um visual local. Para SA, use um estado previsto e recupere as tracks a cada passo, em vez de reutilizar este código.

**Cliente: háptica custom com fallback. Não executado no Studio.** Dispare som e imagem **sempre**, mesmo se houver vibração.

```lua
local effect = Instance.new("HapticEffect")
effect.Type = Enum.HapticEffectType.Custom
effect:SetWaveformKeys({
	FloatCurveKey.new(0, 0.9, Enum.KeyInterpolationMode.Linear),
	FloatCurveKey.new(55, 0.35, Enum.KeyInterpolationMode.Linear),
	FloatCurveKey.new(110, 0, Enum.KeyInterpolationMode.Linear),
}) -- tempos em milissegundos
effect.Parent = workspace

local function impact(showFlash: () -> (), playImpact: () -> (), hapticsEnabled: boolean)
	showFlash()  -- variação sem flash quando necessário
	playImpact() -- prepare o asset antes do gameplay
	if hapticsEnabled then
		effect:Stop()
		effect:Play()
	end
end
```

### Inferences

- **Hit stop:** congele tracks, trails ou emissores escolhidos, não `task.wait` na lógica e nunca ancore ou pause personagens compartilhados. Se a ação precisar mesmo parar por regras, faça isso como estado de gameplay autoritativo em todos os peers; no SA, dentro da simulação. A duração deve ser curta e limitada, com prioridade sobre novos hits. Na câmera e UI, use o tempo não pausado. O congelamento local pode divergir do corpo físico; mantenha o visual perto e recupere em poucos frames.
- **Squash and stretch:** para objetos, anime um clone visual sem colisão nem query e deixe colisão, massa e raiz intactas. Em rigs com suporte, prefira animações ou deslocamentos de bones. `Transform` é CFrame: não aplica escala não uniforme. Para achatamento real, anime Size de partes visuais separadas, SpecialMesh.Scale quando o visual for compatível, ou deforme um EditableMesh depois de avaliar custos e permissões. Não altere HipHeight, root, hurtbox ou partes de colisão do personagem. Um offset em bones só simula parte da deformação.
- Preserve o volume com algo como `sx = sz = 1 / sqrt(sy)` na escala visual, dentro dos limites do modelo. Volte com spring amortecida ou tween. Interrompa tweens antigos para não disputar a propriedade.
- **Partículas:** separe pequenos bursts de impacto, rastros contínuos e fumaça. Use pool de emissores, limite bursts por região e reduza partículas e alpha overdraw nos devices fracos. Emit pede um burst, mas não garante a mesma quantidade visível em cada device. O estado do jogo não pode depender da partícula. Para uma leitura consistente, combine uma forma simples, Beam ou decal, com partículas opcionais. Evite alterar Rate uma vez para cada hit.
- Beam funciona bem para linhas e curvas; Trail precisa de pontos que se movem. No teletransporte, pare e limpe o Trail para evitar uma faixa ligando os dois lugares. Highlight é bom para poucos alvos, não para um efeito separado em cada projétil. Meça GPU com todas as personagens e o streaming ativos.
- **Som:** pré-carregue o conjunto curto mais usado e mantenha um pool pequeno. Limite vozes por categoria, com prioridade para hits do jogador, e varie amostras e um pouco o PlaybackSpeed. Como pitch e duração mudam juntos, teste o resultado. Um pool de Sound deve controlar quem está tocando; PlayLocalSound é prático para cópias ocasionais. Use o áudio novo se o projeto precisar de roteamento, agendamento por `atTime` ou um grafo. Use Sound se o fluxo e os efeitos já atenderem. Evite tocar o mesmo evento pelos dois sistemas.
- Sincronize o pico visual a um evento local, não a um remote. Para músicas, agende com `GetMixerTime` em **cada cliente**. O relógio não resolve o atraso entre máquinas ou no Bluetooth. Deixe uma calibração de áudio quando o jogo exigir ritmo preciso.
- **Háptica:** dê uma opção própria para ligar/desligar, porque não há consulta confirmada de suporte. Use curvas breves por tipo de evento, limite disparos repetidos e nunca deixe um Looped ativo depois de pausa, morte, saída ou perda de foco. Não use vibração como única forma de avisar. Teste motores, posição e raio em aparelhos reais.

### Gaps

- Não achei teto oficial atual de partículas por cliente ou frame, nem documentação de quanto `Emit` cai em níveis baixos. **Não** use o plano futuro para Rate como regra de Emit.
- Não há orçamento oficial confirmado de latência de áudio de ponta a ponta, limite universal de vozes ou tamanho ideal do pool. Teste nos devices do projeto.
- Não achei método público para detectar se HapticEffect terá saída, nem confirmação de que ele segue a preferência global. Também não verifiquei todos os modelos e bugs por sistema.
- Não confirmei se alterar um SpecialMesh no cliente serve para todo avatar, camada ou MeshPart. EditableMesh exige estudo próprio de permissões, memória e atualização.
- Não confirmei se AdjustSpeed replica em tracks de cada dono, nem a interação de AJU não cinemático com squash e ragdoll em todos os rigs.

## Responsividade em multiplayer: predição, remotes e validação

### Takeaway

Para uma ação parecer imediata, preveja seu começo no cliente e deixe dano, posse, cooldown e placar no servidor. Use RemoteEvent para fatos que precisam chegar e UnreliableRemoteEvent só para dados descartáveis e substituíveis. Com SA, use o input sincronizado na ação central.

### Cited Findings

- [DOC] RemoteEvent e UnreliableRemoteEvent permitem cerca de **500 requests por segundo, por cliente**, no sentido cliente→servidor. O limite é **compartilhado pelos eventos do mesmo tipo**, não dado a cada instância. [RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent), [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent).
- [DOC] Um UnreliableRemoteEvent é assíncrono, **sem ordem e sem entrega garantida**. Payloads acima de **1000 bytes** são descartados, com aviso no Output do Studio. Certos tipos são codificados e comprimidos, então o tamanho exato é difícil de calcular antes. Para ordem e entrega, use RemoteEvent. [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent).
- [DOC] RemoteEvent enfileira eventos sem listener. Conecte o handler cedo e não acumule mensagens de efeitos. [RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent).
- [DOC] Em comunicação cliente→servidor→cliente, o servidor deve validar e limitar antes de retransmitir. A doc cita spam, NaN, tipo inválido e uso sem permissão em um exemplo de raio com camera shake. [Client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary).
- [DOC] `GetNetworkPing()` é um RTT em segundos e pode ajudar a mascarar latência. Ele não é um timestamp confiável do hit. [Player](https://create.roblox.com/docs/reference/engine/classes/Player).
- [ANÚNCIO/DOC] Com SA, a câmera não vem mais sincronizada por InputAction. Obtenha-a com `Player:GetCameraState()`, que traz CFrame, FieldOfView e ViewportSize. O cliente só pode consultar seu próprio player. [SA Full Release](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993), [Player](https://create.roblox.com/docs/reference/engine/classes/Player).

**Servidor: validação de um hit próximo no modelo Automatic. Não executado no Studio.** É um Script em `ServerScriptService`. Espera `ReplicatedStorage.HitRequest` e `HitConfirmed` (RemoteEvents). O cliente mostra o efeito neutro ao apertar o botão e envia o alvo e um ID. Dano e sucesso só aparecem em `HitConfirmed`.

```lua
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local requestHit = ReplicatedStorage.HitRequest :: RemoteEvent
local confirmed = ReplicatedStorage.HitConfirmed :: RemoteEvent
local nextAllowed: {[Player]: number} = {}
local RANGE, COOLDOWN, DAMAGE = 9, 0.45, 12

local function body(player: Player): (Model?, BasePart?, Humanoid?)
	local character = player.Character
	if not character then return nil, nil, nil end
	return character, character:FindFirstChild("HumanoidRootPart") :: BasePart?,
		character:FindFirstChildOfClass("Humanoid")
end

requestHit.OnServerEvent:Connect(function(player, target, attackId)
	local now = os.clock()
	if now < (nextAllowed[player] or 0) then return end
	if typeof(target) ~= "Instance" or not target:IsA("Player") then return end
	if target == player or typeof(attackId) ~= "string" or #attackId > 36 then return end
	local attackerModel, attackerRoot, attackerHumanoid = body(player)
	local targetModel, targetRoot, targetHumanoid = body(target)
	if not (attackerModel and attackerRoot and attackerHumanoid
		and targetModel and targetRoot and targetHumanoid) then return end
	if attackerHumanoid.Health <= 0 or targetHumanoid.Health <= 0 then return end
	-- Adicione: arma equipada, time, estado e permissão para atacar.

	nextAllowed[player] = now + COOLDOWN -- gasta o cooldown mesmo se errar
	local delta = targetRoot.Position - attackerRoot.Position
	if delta.Magnitude > RANGE then return end
	local params = RaycastParams.new()
	params.ExcludeInstances = {attackerModel, targetModel}
	if workspace:Raycast(attackerRoot.Position, delta, params) then return end
	targetHumanoid:TakeDamage(DAMAGE)
	confirmed:FireClient(player, attackId, target)
end)

Players.PlayerRemoving:Connect(function(player)
	nextAllowed[player] = nil
end)
```

O raio exclui os dois personagens. Um hit nele, portanto, indica uma obstrução. O exemplo não faz lag compensation e não deve ser usado em um shooter rápido. As posições ainda podem vir do cliente que é dono do personagem, então cheque também movimento e teletransporte. Para evitar um confirmado duplicado, o cliente guarda IDs pendentes, define um timeout e aceita cada ID uma vez. O ID não garante idempotência no servidor; se pedidos puderem ser reenviados, guarde também os resultados no servidor.

### Inferences

- **Começo imediato:** toque o movimento, whoosh e recoil local no frame em que a ação foi aceita. Mostre um impacto neutro no contato previsto. Depois da confirmação, acrescente dano, hit marker definitivo ou reação completa. Se o servidor recusar, esconda apenas a parte provisória e preserve a animação, sem um estalo visual. Evite mostrar dano ou eliminar um alvo antes da resposta.
- No SA, calcule os hits críticos na simulação. Para um som previsto, guarde no render/cliente o ID do evento e teste IsResimulating. Um evento novo causado por correção pode ser válido: deduplique por ID de estado, não só por essa função. Remotes ficam fora da timeline, então não os use para ordenar um passo com um estado simulado.
- Use UnreliableRemoteEvent para orientação de cabeça, rastros breves e poeira que logo fica antiga. Envie o dado mais novo e um número de sequência. Use RemoteEvent para ataques, munição, morte, inventário e confirmação. Para posição de personagens, prefira a replicação de física ou SA em vez de remotes a 60 Hz.
- Para outros jogadores, interpole visuais separados e teste correções de posição grandes. Não extrapole muito um personagem que pode mudar de direção a qualquer frame. Cada cliente deve tocar VFX, mas só depois de o servidor ter filtrado e limitado os eventos compartilhados.
- Combine validações: cooldown por servidor, permissões, estado, distância ajustada, linha de visão, velocidade e histórico. A tolerância para latência deve ter limite e não depender só de GetNetworkPing. Um sistema com rewind precisa manter um histórico autoritativo; fica a cargo do tópico de netcode.

### Gaps

- Não achei limite público e fixo de bytes/s para RemoteEvent, tamanho máximo exato de sua fila nem latência esperada. Os cerca de 500/s são de **requests**, não de bytes.
- Um raciocínio com timestamp enviado pelo cliente não é uma solução segura. Rewind de hits com SA não estava released nas fontes lidas.
- O caso de input lento com muitos jogadores no SA foi relatado à Roblox, mas não achei correção. Faça testes de muitos jogadores e pings no servidor real antes de adotar o SA em um jogo competitivo.

## Acessibilidade e regras: movimento, flash e preferências

### Takeaway

Use `GuiService.ReducedMotionEnabled` e ofereça opções próprias. Não achei uma regra oficial específica da Roblox sobre fotossensibilidade ou flashes, mas isso **não significa** que qualquer flash seja seguro ou permitido.

### Cited Findings

- [DOC] ReducedMotionEnabled é somente leitura e reflete a opção **Reduce Motion**. A API diz que o jogador quer efeitos de movimento e animações reduzidos **ou removidos**. [GuiService](https://create.roblox.com/docs/reference/engine/classes/GuiService).
- [DOC] O guia também cobre PreferredTextSize e PreferredTransparency. StyleQuery/StyleRule aceita condições para movimento reduzido. [Accessibility](https://create.roblox.com/docs/production/publishing/accessibility).
- [DOC] Os jogos de console precisam de content ratings. O guia de console também desaconselha vibração constante e excesso de háptica. [Console guidelines](https://create.roblox.com/docs/production/publishing/console-guidelines).
- [DOC] Os content ratings usam a classificação IARC e o Roblox Content Maturity, com perguntas sobre violência, sangue, medo e outros temas. No texto pesquisado, flash, strobe, epilepsia, seizure, fotossensibilidade e camera motion **não aparecem** como categorias próprias. [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings). Isso vale para a fonte de 11-25, não para todas as regras da Roblox ou de cada loja.
- [DOC] Uma busca por flashes, strobe, epilepsia, seizure e fotossensibilidade nos arquivos `.md` e `.yaml` do repositório não achou uma regra específica nas diretrizes encontradas. [Creator Docs](https://github.com/Roblox/creator-docs/tree/47ec857d6a0805124d089d3a2f68d970ccbf70d0/content/en-us). [COMUNIDADE] Uma pessoa afirmou no DevForum que flash não viola as regras, mas isso **não é política oficial**. A citação veio de um resumo de busca e não abri o tópico. [Tópico](https://devforum.roblox.com/t/a-question-about-using-flashing-images/305298).
- [DOC] VR oferece vinheta, stepped rotation e câmera de 3ª pessoa fixa nas opções de conforto do jogador. Os scripts padrão incluem suporte a elas. [VR guidelines](https://create.roblox.com/docs/production/publishing/vr-guidelines).

**Cliente: ler preferência e reagir a mudanças. Não executado no Studio.**

```lua
local GuiService = game:GetService("GuiService")

local function applyMotionPreference()
	local reduced = GuiService.ReducedMotionEnabled
	-- Chame seu sistema: shakeScale, roll, FOV kick e transições.
	local shakeScale = if reduced then 0 else 1
	script:SetAttribute("ShakeScale", shakeScale)
end

GuiService:GetPropertyChangedSignal("ReducedMotionEnabled")
	:Connect(applyMotionPreference)
applyMotionPreference()
```

### Inferences

- Com movimento reduzido, comece com shake, roll, parallax, FOV kick, ViewStretch e hit stop decorativo em zero. Mantenha o gameplay: troque transições longas por cortes ou fades curtos, e deixe clareza por contraste, forma, som e texto. Deixe também opções próprias, porque a pessoa pode querer movimento em um efeito e não em outro. Uma preferência global ativada não deve ser ignorada por padrão.
- Dê controles separados para shake, flashes, FOV, vibração, sensibilidades, inversões, hold/toggle, força do assist, tamanho dos botões e áudio. Não deixe só cor ou vibração para transmitir uma informação importante. Ofereça captions/ícones para sons importantes. Atualize prompts ao trocar device.
- Evite strobe e grandes áreas com mudanças rápidas de brilho. Um aviso não torna um efeito perigoso seguro. Use luz estática, uma variação suave, contorno ou alteração pequena de cor. Para conteúdo com flashes ou alto risco, peça análise especializada e siga as regras vigentes de cada loja e região. ReduceMotion não é um detector de fotossensibilidade.
- O servidor não precisa saber a preferência para apresentar o efeito. Se criar controles próprios, salve apenas o necessário e explique o uso.

### Gaps

- **Não confirmei uma regra ou limite oficial de Hz, área ou brilho para flashes na Roblox.** A busca por Community Standards trouxe apenas resumos; não abri todas as políticas e traduções. Antes de lançar, reveja as [Community Standards atuais](https://about.roblox.com/community-standards), perguntas de classificação e regras de cada console. Não consultei esse texto completo nesta pesquisa.
- Não confirmei preferências públicas globais de daltonismo, câmera ou flash. A ausência na leitura não prova que não existam.

## Performance e qualidade em devices fracos

### Takeaway

Teste cedo em um celular modesto, porque o simulador não reproduz CPU, GPU ou calor. Defina um orçamento do projeto e mantenha a mecânica igual ao reduzir VFX e densidade visual.

### Cited Findings

- [DOC] A doc informa que **Android representa cerca de 65% da base de jogadores de um jogo típico**. Desses, cerca de 60% têm 2–4 GB de RAM, e mais de 50% da base da Roblox usa devices com 10.000–20.000 no PassMark. São números gerais, não do seu jogo. [Hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware).
- [DOC] O MicroProfiler e o Developer Console funcionam no cliente publicado, não só no Studio. Performance Stats mostra FPS, memória e ping. O guia recomenda testes longos para detectar perda por temperatura, com **10–15 minutos** no mobile. [Hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware).
- [DOC] Use o Performance Dashboard para entender a base de devices. [Hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware). Scene Analysis e MicroProfiler têm guias separados. [Scene Analysis](https://create.roblox.com/docs/performance-optimization/scene-analysis), [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler).
- [ANÚNCIO] O Performance Simulator simula o nível gráfico típico e a RAM do device, **não a velocidade de CPU ou GPU**. A memória só muda o streaming no cliente de um playtest com StreamingEnabled. Dá para usar 2 ou 3 GB de RAM e Background load High em um teste severo. [Performance Simulator](https://devforum.roblox.com/t/test-graphics-and-memory-on-lower-end-devices-with-the-performance-simulator/4979313).
- [ANÚNCIO, 11-05] Em todas as plataformas, a draw distance do nível gráfico 1 vai de **200 para 500 studs**. Os níveis seguintes também sobem mais rápido, e os valores podem mudar. Terrain water e Beams ficam mais consistentes. [Quality](https://devforum.roblox.com/t/increasing-the-minimum-draw-distance-to-500-studs-and-other-auto-quality-level-improvements/4977292).
- [DOC] No máximo 255 Highlights aparecem, e o primeiro pode custar até 1 ms de GPU no mobile. O guia informa limites bem menores de partículas no mobile. [Highlight](https://create.roblox.com/docs/reference/engine/classes/Highlight), [Particles](https://create.roblox.com/docs/effects/particle-emitters).
- [ANÚNCIO] O custo de Collision Summaries cresce com as partes **assinadas**, não com todas as colisões da cena. [Collision Summaries](https://devforum.roblox.com/t/collision-summaries-api-detailed-collision-data-from-the-engine/4918568). O SA aumenta o custo da CPU do servidor. [DOC](https://create.roblox.com/docs/projects/server-authority).
- [ANÚNCIO] Web Play traz mais overhead de memória e processamento no navegador. A Roblox recomenda o teste de problemas de performance e gameplay. [Web Play](https://devforum.roblox.com/t/creators-can-test-games-on-the-web/4964592).

### Inferences

- A 60 FPS, seu orçamento total é 16,67 ms; a 30 FPS, 33,33 ms. Câmera, gameplay, engine e render compartilham esse tempo. Registre p50, p95 e p99 de frame time, não apenas FPS médio. Uma média boa pode esconder travadas na entrada de um efeito.
- Faça poucos casts úteis por frame, reduza candidatos por distância/grupo de colisão e mantenha `RaycastParams` reutilizado. Dê à câmera sua própria prioridade. Se reduzir a frequência da procura de lock-on, atualize a transformação do alvo a cada frame. Um cast mais rápido não justifica casts sem limite.
- Corte primeiro overdraw, tamanho e tempo de partículas. Depois reduza luzes, trails e elementos decorativos. Não reduza input, colliders ou a janela do buffer. A leitura dos golpes deve continuar clara no nível gráfico 1.
- Evite criar e destruir sons, emissores e Highlights a cada hit. Prefira pools com limites, mas destrua Highlights inativos, porque eles ocupam vagas. Evite loops por personagem em RenderStep quando uma atualização comum pode cuidar de todos.

### Gaps

- Não achei orçamento oficial por frame para câmera, input, partículas, sons, hápticos ou casts. Meça no conteúdo e nos devices do jogo.
- Não confirmei o custo de Highlight em cada arquitetura de GPU, nem quantas partículas cabem em cada nível.

## Testes: o que o Studio cobre e o que precisa de devices reais

### Takeaway

O Studio cobre lógica, layout, orientação, input, gráficos, streaming e rede simulada. Latência física, conforto, calor, háptica e boa resposta em um servidor cheio precisam de devices e jogadores reais.

### Cited Findings

- [ANÚNCIO] O Device Simulator permite trocar de aparelho durante o jogo e exibe controles touch. A escala de tamanho físico usa a densidade do monitor. [Device Simulator](https://devforum.roblox.com/t/full-release-new-device-simulator-toolbar-and-network-simulator/4861695). Ele **não mede toque, desempenho do hardware ou conforto** [INFERÊNCIA].
- [DOC] O Controller Emulator simula gamepads genéricos, Xbox, PS4 e PS5, handhelds, controles de TV e Quest 2/3, com eventos de input reais e o GamepadType correspondente. Abrir ou fechar o widget em um playtest conecta ou desconecta o controle. [Controller Emulator](https://create.roblox.com/docs/studio/controller-emulator).
- [DOC] O Network Simulator aplica latência, jitter e perda separadamente na entrada e na saída, **além da conexão real**, só em playtests no Studio. Clique em Apply depois de mudar os valores. [Network Simulator](https://create.roblox.com/docs/studio/network-simulator).

| Perfil da [doc](https://create.roblox.com/docs/studio/network-simulator) | Entrada: latência / jitter / perda | Saída: latência / jitter / perda |
|---|---:|---:|
| Ideal Fiber (default) | 8 ms / 0 / 0% | 8 ms / 0 / 0% |
| Wired | 25 / 3 / 0% | 25 / 3 / 0% |
| Wi-Fi | 30 / 12 / 0,2% | 30 / 15 / 0,3% |
| 4G | 45 / 20 / 0,4% | 55 / 30 / 0,5% |
| 3G | 150 / 70 / 0,5% | 180 / 90 / 0,5% |

- [DOC] O perfil padrão já adiciona 8 ms em cada direção. Zere os valores ao fazer uma linha de base. [Network Simulator](https://create.roblox.com/docs/studio/network-simulator).
- [DOC] Há `StudioDeviceSimulatorService` para trocar perfis e `StudioTestService` para testes com até 8 clientes. `UserInputService:CreateVirtualInput()` cria um VirtualInput para testar teclado, mouse e ponteiro. São só para o Studio. `CreateVirtualInput` pode devolver nil e não controla o sistema fora do jogo. [Testing modes](https://create.roblox.com/docs/studio/testing-modes), [UIS](https://create.roblox.com/docs/reference/engine/classes/UserInputService).
- [ANÚNCIO] Em Visualization Modes > Physics simulation > Shapecasts, dá para ver origem, destino, tamanho e hits. [Shapecasts](https://devforum.roblox.com/t/upgrading-shapecasts-margins-size-gradients-optimizations-and-more/4963119).
- [DOC] Os visualizadores de ownership e de timesteps ajudam a depurar a física. No SA, use Ctrl+Shift+F6 para conferir predição, aceitação de input e servidor. [Network ownership](https://create.roblox.com/docs/physics/network-ownership), [Timestepping](https://create.roblox.com/docs/physics/adaptive-timestepping), [SA](https://create.roblox.com/docs/projects/server-authority).
- [DOC] A emulação não reproduz por completo FPS, memória, temperatura e latência de input reais. [Hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware). [ANÚNCIO] Performance Simulator não simula CPU nem GPU. [Performance Simulator](https://devforum.roblox.com/t/test-graphics-and-memory-on-lower-end-devices-with-the-performance-simulator/4979313).
- [COMUNIDADE] Um relato de SA disse que Studio e cliente publicado se comportavam de forma diferente. Staff respondeu que investigava o problema principal, sem confirmar essa diferença. Teste publicado. [Relato](https://devforum.roblox.com/t/server-authority-input-delay-scales-with-player-count-at-high-ping/4763481).

### Inferences

| Recurso | No Studio | Só com devices ou pessoas |
|---|---|---|
| Movimento e pulo | Distância, velocidade, ápice, tempo, bordas, rampas e plataformas a 30/60/120 FPS quando possível | Conforto e sensação do peso |
| Coyote e buffer | Bordas, repetição, hold, respawn, seat, água e queda; VirtualInput para teclado | Se os tempos parecem justos |
| Câmera | Paredes, cantos, overlap inicial, teletransporte, aspect ratio, drift e troca de alvo | Enjoo, leitura, FOV e conforto em VR |
| Input | Contextos, sinks, remapping, curvas, estados presos e devices simulados | Latência real, stick gasto, zona morta e ergonomia do toque |
| Touch e safe areas | Layout, rotação, sobreposição e multitouch quando possível | Alcance do polegar, capa e toque acidental |
| Hit stop, shake e squash | Recuperação, sobreposição, morte, resimulação e ReducedMotion | Impacto percebido e fadiga |
| Partículas e luzes | Níveis 1–21, limite de bursts e cenas densas | GPU, calor e brilho real |
| Áudio | Eventos, volume, streaming, relógio do mixer e falhas no carregamento | Bluetooth, alto-falantes, latência e mixagem |
| Háptica | Disparos, limpeza e fallback visual/sonoro | Motores, intensidade e preferência do sistema |
| Rede e SA | Vários clientes, perfis de rede, rejeição e respawn | Servidor cheio, longas distâncias, Wi-Fi ruim e carga real |

- **Automatize a matriz básica:** altura máxima do pulo, tempo até o ápice, aceleração até 90%, distância de parada, limite da rampa, janela de pulo, colisão da câmera, entrega dos efeitos e limpeza. Repita com valores fixos e registre versão, flags, dt, device, ping e qualidade. Defina tolerâncias antes do teste.
- Teste a 30, 60 e 120 FPS. Em SA, inclua Hz30 e Hz60, a fim de encontrar uma frequência errada. Force resimulação com rede instável. Confirme um único efeito final, sem som preso, partícula perdida ou animação parada.
- Use o Network Simulator com zero, Wi-Fi e 3G, mas também 2–8 clientes. Faça depois um teste publicado e lotado. Conte golpes confirmados e recusados, e o tempo entre input, prévia e confirmação. Esse último intervalo não é a latência total do hardware.
- Para medir **input até a tela**, filme botão e monitor com uma câmera rápida e repita várias vezes em builds equivalentes. Registre o device, FPS, tela e controle. Ping ou timestamps em Luau não substituem essa medição. Para áudio, use um dispositivo que grave o estímulo e o som juntos.
- Faça rodadas com jogadores que usam teclado, controle, touch e VR, se houver suporte. Inclua quem não conhece o jogo e quem usa opções de acessibilidade. Observe erros e comentários antes de mudar os valores por votação. Não peça a pessoas sensíveis que testem flashes.

### Gaps

- Não confirmei se o Controller Emulator reproduz motores hápticos, erro/ruído de sticks ou giroscópio, nem como mede a latência física. Não o use para aprovar esses itens.
- Não achei ferramenta oficial que aprove game feel, conforto, enjoo ou acessibilidade automaticamente.

## Checklist de cobertura

### Takeaway

Todos os subtópicos têm uma resposta. Os pontos que mais precisam de testes são o `InputBinding.Deadzone` não documentado, a câmera ortográfica sem publicação, custom abilities em beta, rollback em jogos lotados e háptica real.

### Cited Findings

**Classificação:** **suportado** = API ou comportamento direto; **parcial + alternativa** = precisa de código próprio, tem limite ou só cobre parte; **não suportado** = não funciona nas condições descritas; **não confirmado** = faltou fonte. As classificações são síntese minha; a prova está nas seções e fontes indicadas.

| Item | Situação e resposta Roblox | Fonte principal |
|---|---|---|
| Locomoção | **Suportado:** Humanoid ou CCL base | [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) |
| Aceleração/frenagem | **Parcial + alternativa:** sem curva no Humanoid; use tempos e fricção do GroundController | [GroundController](https://create.roblox.com/docs/reference/engine/classes/GroundController) |
| Controle aéreo | **Parcial + alternativa:** AirController ou controller próprio | [AirController](https://create.roblox.com/docs/reference/engine/classes/AirController) |
| Pulo e altura | **Suportado:** JumpHeight ou JumpPower; meça o ápice | [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) |
| Pulo variável | **Parcial + alternativa:** crie uma lógica própria de gravidade ou corte de velocidade; não confirmei API pronta | [Mover constraints](https://create.roblox.com/docs/physics/mover-constraints) |
| Gravidade global | **Suportado:** Workspace.Gravity | [Units](https://create.roblox.com/docs/physics/units) |
| Gravidade por personagem / peso | **Parcial + alternativa:** VectorForce e ajustes de movimento e animação | [Mover constraints](https://create.roblox.com/docs/physics/mover-constraints) |
| Rampas | **Suportado:** MaxSlopeAngle; teste a CCL | [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) |
| Degraus | **Parcial + alternativa:** rampa de colisão ou sweeps próprios; altura máxima do Humanoid não confirmada | Seção 5.1 |
| Plataformas móveis | **Parcial + alternativa:** velocidade relativa no Humanoid e momentum na CCL; teste cada movimento | [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) |
| Personagem cinemático | **Parcial + alternativa:** controller próprio; não há um pronto confirmado | Seção 5.1 |
| Custom abilities da CCL | **Parcial + alternativa:** Studio Beta; publique com uma solução própria | [CCL2](https://devforum.roblox.com/t/studio-beta-expanding-the-character-controller-library-new-default-abilities-custom-abilities-api/4863739) |
| Movimento com predição/rollback | **Suportado, opt-in:** SA; NGR segue em beta e há limites | [SA](https://create.roblox.com/docs/projects/server-authority) |
| Timestep fixo | **Suportado:** UseFixedSimulation e BindToSimulation; não esqueça Hz60 | [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService) |
| Câmera em 1ª pessoa | **Suportado:** Custom/LockFirstPerson | [Câmera](https://create.roblox.com/docs/workspace/camera) |
| Braços em 1ª pessoa | **Parcial + alternativa:** modelo só local; teste clipping e transparência | Seção 5.2 |
| FOV separado dos braços | **Não confirmado:** nenhuma API equivalente foi achada; ViewportFrame tem limites | Seção 5.2 |
| Câmera em 3ª pessoa/ombro | **Suportado** no padrão; **parcial + alternativa** para mira própria | [Câmera](https://create.roblox.com/docs/workspace/camera) |
| Isométrica/top-down/lateral em perspectiva | **Parcial + alternativa:** faça com Scriptable | [Câmera](https://create.roblox.com/docs/workspace/camera) |
| Ortográfica publicada | **Não suportado em 2026-11-30:** só em Studio Beta; use perspectiva no jogo | [Ortográfica](https://devforum.roblox.com/t/studio-beta-build-2d-isometric-and-top-down-games-with-orthographic-camera/4966772) |
| Ortográfica em VR | **Não suportado** no beta | [Ortográfica](https://devforum.roblox.com/t/studio-beta-build-2d-isometric-and-top-down-games-with-orthographic-camera/4966772) |
| Colisão da câmera | **Suportado** em Zoom/Invisicam; **parcial + alternativa** em Scriptable | [Câmera](https://create.roblox.com/docs/workspace/camera) |
| Enquadramento, look-ahead e zona morta de câmera | **Parcial + alternativa:** Scriptable com sua composição | Seção 5.2 |
| Lock-on | **Parcial + alternativa:** crie a câmera, seleção e validação; não achei sistema pronto | Seção 5.2 |
| Extensão estável da câmera padrão | **Parcial + alternativa:** offset temporário, fork ou Scriptable; API pública de câmera não achada | Seção 5.2 |
| VR | **Suportado** nos scripts padrão; **parcial + alternativa** em câmera própria | [VR](https://create.roblox.com/docs/production/publishing/vr-guidelines) |
| Câmera e streaming | **Suportado, opt-in:** Frustum Streaming; casts só veem conteúdo carregado | [Frustum](https://create.roblox.com/docs/workspace/streaming/frustum) |
| Mapeamento | **Suportado:** Input Action System (IAS) | [IAS](https://create.roblox.com/docs/input/input-action-system) |
| Remapping para jogadores | **Parcial + alternativa:** altere bindings e faça a própria UI/persistência | [InputBinding](https://create.roblox.com/docs/reference/engine/classes/InputBinding) |
| Layout de teclado | **Suportado:** teclas físicas e rótulos por KeyCode | [UIS](https://create.roblox.com/docs/reference/engine/classes/UserInputService) |
| Responsividade | **Parcial + alternativa:** ação local imediata e confirmação; sem garantia de latência total | Seções 5.3 e multiplayer |
| Medição input-até-tela | **Não confirmado:** nenhuma API achada; filme em hardware | Seções 5.3 e testes |
| Dead zone no IAS | **Parcial:** `Deadzone` 0,1–1 no dump; fórmula e doc ausentes | [Dump](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json) |
| Dead zone no UIS | **Não confirmado:** meça o stick bruto e use filtro próprio | Seção 5.3 |
| Toque padrão | **Suportado:** modos DynamicThumbstick, ClickToMove e Scriptable | [Enum](https://create.roblox.com/docs/reference/engine/enums/DevTouchMovementMode) |
| Botões touch próprios | **Suportado:** InputBinding.UIButton | [InputBinding](https://create.roblox.com/docs/reference/engine/classes/InputBinding) |
| Gestos touch | **Suportado:** eventos de UIS; limiares públicos não achados | [UIS](https://create.roblox.com/docs/reference/engine/classes/UserInputService) |
| Safe areas | **Suportado:** ScreenInsets e GuiService | [ScreenInsets](https://create.roblox.com/docs/reference/engine/enums/ScreenInsets) |
| Tamanho físico/DPI | **Não suportado** por API pública encontrada; ofereça layout ajustável | [Dump](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json) |
| Giroscópio do celular | **Parcial + alternativa:** eventos de UIS e mapeamento próprio | [UIS](https://create.roblox.com/docs/reference/engine/classes/UserInputService) |
| Giroscópio no gamepad | **Não confirmado** | Seção 5.3 |
| Detecção de chão | **Suportado** no Humanoid; **parcial + alternativa** em controller próprio | [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) |
| Coyote time | **Parcial + alternativa:** timestamp; TimedLabels no beta da CCL | Seção 5.4 |
| Input buffering | **Parcial + alternativa:** salve a borda Pressed | [InputAction](https://create.roblox.com/docs/reference/engine/classes/InputAction) |
| Correção de borda/canto | **Parcial + alternativa:** casts, overlap e movimento na autoridade correta | [WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) |
| Magnetismo e aim assist | **Parcial + alternativa:** crie no cliente com limites e validação | Seção 5.4 |
| Hit stop por personagem | **Parcial + alternativa:** AdjustSpeed e TimeScale locais, sem parar o servidor | [AnimationTrack](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack) |
| Screen shake | **Parcial + alternativa:** remova o offset antes e aplique depois da câmera | Seção 5.5 |
| Tween e springs | **Suportado:** TweenService.Create e SmoothDamp | [TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService) |
| Squash em objeto | **Parcial + alternativa:** escala em um visual separado da física | Seção 5.5 |
| Squash em rig | **Parcial + alternativa:** pose por bones/juntas; escala exige visual próprio | Seção 5.5 |
| Partículas | **Suportado:** Emit e Rate; queda de Emit em baixa qualidade não confirmada | [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter) |
| Beam/Trail | **Suportado:** limpe Trail no teletransporte | [Beam](https://create.roblox.com/docs/reference/engine/classes/Beam) |
| Highlight | **Suportado até 255 por cliente**; os desativados contam | [Highlight](https://create.roblox.com/docs/reference/engine/classes/Highlight) |
| Som | **Suportado:** Sound ou grafo de áudio novo; volume 0–10 | [Sound](https://create.roblox.com/docs/sound), [Audio](https://create.roblox.com/docs/audio) |
| Agendamento de som | **Suportado** por AudioPlayer com GetMixerTime; não sincroniza clientes | [AudioPlayer](https://create.roblox.com/docs/reference/engine/classes/AudioPlayer) |
| Latência total do som | **Não confirmado** | Seção 5.5 |
| Pooling de som | **Parcial + alternativa:** pool próprio ou PlayLocalSound; limite universal não confirmado | [SoundService](https://create.roblox.com/docs/reference/engine/classes/SoundService) |
| Vibração/háptica | **Parcial:** HapticEffect em devices compatíveis; sempre use som e imagem | [HapticEffect](https://create.roblox.com/docs/reference/engine/classes/HapticEffect) |
| Detectar suporte a HapticEffect | **Não confirmado:** ofereça opção e fallback | Seção 5.5 |
| RemoteEvent | **Suportado:** cerca de 500 requests/s por cliente, por tipo | [RemoteEvent](https://create.roblox.com/docs/reference/engine/classes/RemoteEvent) |
| UnreliableRemoteEvent | **Suportado:** até 1000 bytes, sem ordem nem garantia de entrega | [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent) |
| Hit imediato com autoridade | **Parcial + alternativa:** prévia local e validação no servidor; SA quando adequado | Seção multiplayer |
| Rewind pronto no SA | **Não confirmado como disponível:** estava em estudo em julho | [SA](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993) |
| Movimento reduzido | **Suportado:** ReducedMotionEnabled; ligue-o a cada sistema | [GuiService](https://create.roblox.com/docs/reference/engine/classes/GuiService) |
| Regra específica sobre flashes | **Não confirmado:** nenhuma achada nas fontes lidas; isso não libera o efeito | Seção de acessibilidade |
| Perfil e devices fracos | **Suportado** por MicroProfiler e Performance Simulator; CPU/GPU exigem hardware | [Hardware](https://create.roblox.com/docs/performance-optimization/test-on-hardware) |
| Emulação de device e controle | **Suportado** no Studio; não substitui devices reais | [Controller Emulator](https://create.roblox.com/docs/studio/controller-emulator) |
| Emulação de rede | **Suportado** no Studio; status beta em conflito | [Network Simulator](https://create.roblox.com/docs/studio/network-simulator) |

### Inferences

Escolha mínima: se Humanoid atende, use-o com AuthorityMode.Automatic e valide no servidor. Se o jogo precisa controlar a aceleração, teste a CCL base ou ControllerManager. Considere SA para ação competitiva quando predição e autoridade compensarem seu custo, com um protótipo cheio e em pings reais. Em todos os casos, use IAS, câmera e efeitos no cliente, preferências do jogador e hardware modesto desde os primeiros protótipos.

### Gaps

- Antes de lançar, confirme estas mudanças rápidas: fase 3 do AJU, rollout de wedges e Improved Physics Replication, NGR, beta da CCL2, beta ortográfico, documentação de Deadzone, novos PlayerScripts e status do Network Simulator.
- Não testei nada no Studio, em consoles, celulares, VR ou servidores da Roblox. Os trechos Luau e as recomendações marcadas como inferência precisam de testes.
- Não abri todos os posts de staff nem todas as páginas de política. Quando uma fonte só apareceu em um resumo de busca, isso está indicado.
