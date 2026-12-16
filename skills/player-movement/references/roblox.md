# Movimento no Roblox

Leia **só em projetos Roblox**. A pesquisa vai até 30/11/2026 e usou a documentação
oficial de 25/11, o API dump 0.748 (17/11) e anúncios do DevForum. Frases com
**✓** foram conferidas de novo na documentação ou no dump em 01/12/2026. **O ✓ vale só
para a própria frase**; o resto vem da pesquisa.

Nada aqui foi executado no Studio.

**Sumário:** escolha a base · unidades e pulo · Humanoid · CCL e ControllerManager ·
forças e corpo · onde executar · controller próprio · assistências de espaço · rede ·
testes · não confirmado · fontes

## Escolha a base

Descubra `Workspace.AuthorityMode`, o controller usado, quem controla a física
(*network owner*), o tamanho do avatar (Avatar Settings) e quais scripts já mudam
velocidade, estado ou CFrame. Escolha a **autoridade primeiro**, porque ela muda toda a
arquitetura.

| Necessidade | Base | Custo |
|---|---|---|
| A resposta padrão atende ao jogo | **Humanoid** | Sem aceleração ou controle aéreo públicos |
| Ajustar aceleração, fricção ou controle no ar | **CCL base ou ControllerManager** | Mudam momentum e física; teste tudo de novo |
| Regras que não cabem nos anteriores | **Controller próprio** | Você cuida de rampas, degraus, plataformas, água, escadas, seats, respawn, streaming, animação e rede |

- **Server Authority (SA)** foi lançado em 09/07/2026 e é opcional. Depende da Next
  Generation Replication, ainda em beta. Pode servir para ação competitiva quando a
  previsão e a autoridade compensam o custo. Teste **com servidor cheio e ping real**:
  um usuário relatou que, com 100 ms ou mais, o atraso do input crescia com o número de
  jogadores. A equipe investigou, mas não foi achada uma correção confirmada.
- A **CCL base** (Character Controller Library) foi lançada em 08/04/2026 e é opcional.
  As **habilidades próprias**, Sprint e Crouch continuam em Studio Beta. Não publique
  um jogo que dependa delas.
- Mudanças no PvP, nos vãos ou na economia por causa do movimento são decisão da pessoa.

## Unidades e pulo

- 1 stud = 28 cm. A gravidade padrão é **196,2 studs/s²**, mais forte que a da Terra
  convertida (cerca de 35 studs/s²). Em VR, a escala visual da câmera segue outra regra.
- **✓ Padrões da classe `Humanoid`:** `WalkSpeed` 16 studs/s, `JumpHeight` 7,2 studs,
  `JumpPower` 50, **`UseJumpPower` true** e `MaxSlopeAngle` 89°. Em `StarterPlayer`, os
  padrões são os mesmos. **Não presuma os valores do jogo:** um tutorial indica que o
  ponto de partida dele usa altura. Leia as propriedades salvas no place.
- **✓ `JumpHeight` só vale com `UseJumpPower = false`.** Com `true`, vale `JumpPower`.
- `StarterPlayer` só muda personagens criados depois da alteração.

Com o modelo ideal, `v = √(2gh)`, subida `= v/g` e tempo no ar `= 2v/g`:

| Com g = 196,2 | `v0` | Ápice | Até o topo | No ar |
|---|---:|---:|---:|---:|
| `JumpHeight = 7,2` | ≈ 53,15 studs/s | 7,2 studs | ≈ 0,271 s | ≈ 0,542 s |
| `JumpPower = 50`, **se** for a velocidade inicial | 50 studs/s | ≈ 6,37 studs | ≈ 0,255 s | ≈ 0,510 s |

A documentação chama `JumpPower` de força para cima, então a segunda linha é uma
hipótese. O passo, o `HipHeight` e as forças do controller também mudam o resultado.
**Meça o pulo no jogo.** Se a gravidade na subida for diferente da global, a altura
também pode deixar de ser `JumpHeight`.

`Workspace.Gravity` muda o mundo todo. Para um personagem, use uma força.

**Avatar também é gameplay.** Altura e colisão podem variar. *Consistent Gameplay*
padroniza a altura e usa uma caixa de colisão. Nos outros modos, teste avatares extremos
em vãos, portas e degraus. Roupas, Tools e peças soldadas podem mudar a massa. **✓**
Peças `Massless` que não são a raiz não entram em `AssemblyMass`.

## Humanoid

- **Não foi encontrada uma propriedade pública de aceleração ou controle aéreo.** A
  busca foi feita pelos nomes dos membros no dump, não no Studio.
  `WalkSpeed` é a velocidade máxima, e um stick pode pedir menos. `MoveDirection` é
  direção, não velocidade. O controle padrão pode substituir `Humanoid:Move` a cada
  frame, a menos que você também o chame continuamente.
- **✓ `GetRelativeVelocityAtFloor()`** mede a velocidade física em relação ao piso, já
  sem a plataforma. **✓** No ar, usa a última velocidade de piso guardada. **✓**
  `GetMoveVelocity()` mede a velocidade pretendida, não a real.
- **Chão:** combine `GetState()` com `FloorMaterial ~= Air`. **✓**
  `FreeFalling(false)` **não prova pouso**. Use `StateChanged` e `Landed`. O evento
  `Jumping` também pode ser falso antes do pouso.
- **✓ `Jumping` e `Landed` duram pouco.** Uma leitura por passo pode não ver esses
  estados. `Jumping` costuma passar para `Landed` ou `Freefall`.
- **✓ `SetStateEnabled` não replica** entre cliente e servidor. `ChangeState` precisa
  rodar em quem controla a física do personagem.
- Em `Physics`, o Humanoid não aplica força nem muda de estado sozinho. `Ragdoll` e
  `RunningNoPhysics` são obsoletos. Para `PlatformStanding`, use `PlatformStand`, porque
  mudar o estado volta para `Running`.
- **✓ `JumpRequest` pode disparar várias vezes no mesmo pulo** e não dispara sem
  personagem. Não conte cada disparo como um toque. Segurar o controle padrão continua
  pedindo pulos. Uma `InputAction` Bool tem `Pressed` para o início do toque.
- O auto-jump só vale para o personagem do jogador com controles de toque. Inclua-o no
  teste de pulo.
- **✓ `EvaluateStateMachine = false`** desliga forças, sensores, mudanças de colisão e
  transições automáticas, mas mantém aparência, eventos de estado, input e ligações com
  a câmera. **✓ Um estado mudado por script não replica sozinho.** Pode servir para um
  controller próprio.

## CCL e ControllerManager

- **✓ Padrões do `GroundController`:** `AccelerationTime` e `DecelerationTime` **0**,
  `Friction` 2, `FrictionWeight` 1, `StandForce` 10.000 e `StandSpeed` 100. Os dois
  últimos estão no dump, mas não apareceram na lista da página da classe. Os tempos são
  uma estimativa linear e podem ser menos precisos com pouca fricção. Se a fricção
  limitar o movimento, diminuir só o tempo não resolve.
- **✓ Padrões do `AirController`:** `MoveMaxForce` 1.000, `TurnMaxTorque` 10.000 e
  momentum linear e angular mantidos. Uma estimativa inicial é
  `a_max ≈ MoveMaxForce / AssemblyMass`. Meça de novo se a massa mudar.
- **✓** `ControllerManager` começa com `BaseMoveSpeed` 16 e `BaseTurnSpeed` 8. **✓** O
  tamanho de `MovingDirection` vai de 0 a 1. Em 10/09, a equipe planejava corrigir um problema em
  `UpDirection`.
- **✓ `ControllerPartSensor.SearchDistance` começa em 0.** Configure a distância antes de
  confiar no sensor. **✓** Floor busca para baixo no eixo do mundo, e Ladder usa a frente
  da peça que contém o sensor. As saídas podem ser definidas por um sensor em script.
- A CCL base conserva momentum no ar e usa a fricção dos materiais. Para se aproximar do
  comportamento antigo, o anúncio desliga `MaintainLinearMomentum` e
  `MaintainAngularMomentum` e usa `Friction = 2` e `FrictionWeight = 100`. Ele também
  cita `StarterPlayer.BreakJointsOnDeath`, mas o dump mostra
  `CharacterBreakJointsOnDeath`. Confira no Studio.
- No lançamento, havia problemas com rampas íngremes, transições de escadas, paredes,
  trusses, água rasa inclinada, `MoveTo`, natação com Single Collider e saída da primeira
  pessoa. O estado atual não foi confirmado. Teste os que aparecem no jogo.
- O anúncio diz que o momentum cuida de plataformas móveis, mas um relato cita uma
  resposta antiga da equipe dizendo que o ControllerManager não tinha esse suporte.
  **Teste subida, rotação, aceleração e saída.**
- **CCL2, só para protótipos no Studio:** Sprint multiplica por 1,5 e Crouch por 0,5. Ela
  exige PlayerScripts com IAS e recomenda SA. Em `AuthorityMode.Automatic`, exige sinais
  Deferred, não garante correção, e ações podem parar após o respawn. O Roblox não
  recomenda misturá-la com Tools, Inventory ou Health.
  `TimedLabels` podem guardar o coyote. `State` replica e volta no rollback; `Local`,
  não. Callbacks precisam ser determinísticos e sem yield.
- **A API da CCL2 mudou:** o anúncio de 05/11 usa `Configuration`,
  `Input.StartCondition`, 128 labels e `getAbilityManager(character):AddAbility()`. A
  documentação de 25/11 ainda mostrava a API antiga. Confira os tipos no pacote usado.

## Forças e corpo

- Para força contínua, use `VectorForce`. Para uma mudança instantânea, use
  `ApplyImpulse`, que depende da massa. **✓** A documentação prefere esses métodos a
  escrever direto em `AssemblyLinearVelocity`, que pode parecer pouco realista. Só quem
  controla a física deve escrever nela.
- **✓ `LinearVelocity` começa com `MaxForce` 1.000, `ForceLimitsEnabled` true e
  `ReactionForceEnabled` true.** Configure as opções de propósito. No plano, ele pode
  manter o movimento vertical, mas disputa a velocidade com Humanoid, CCL e outras
  constraints. Escolha um dono por eixo.
- `AlignPosition` persegue uma meta. Use-o para isso, não para andar. `BodyMover` é uma
  API antiga.
- `PivotTo` e `CFrame` **teleportam**. Em teleportes grandes, reinicie chão, coyote,
  buffer e molas da câmera. Não use TweenService para resolver colisões.
- Para plataformas em um controller próprio, use
  **✓ `floor:GetVelocityAtPosition(hit.Position)`**. Some essa velocidade uma vez.
  Plataformas movidas por CFrame **podem não ter velocidade física**, então meça ou
  calcule o deslocamento.
- Uma rampa invisível costuma ser mais simples que vários degraus pequenos. Não foi
  confirmado o maior degrau do Humanoid. `MaxSlopeAngle` aceita 0–89°; teste rampas na
  CCL separadamente.
- `BindToCollisionSummaries` informa contato e velocidade relativa **antes** da resposta,
  mas roda depois da física, só no network owner, e não replica. Não gera dados para
  `CanCollide = false` e pode enviar vários contatos em peças não convexas.
- Uma correção de colisão em wedges estava sendo lançada em novembro. Não faça uma
  mecânica depender de *wedge glides* ou *flings*.

## Onde executar

| Trabalho | Fora do SA | Em SA |
|---|---|---|
| Força ou regra de movimento | `PreSimulation`, no network owner | **`BindToSimulation(..., Enum.StepFrequency.Hz60)`** |
| Ler o resultado | `PostSimulation` | Leia o estado da simulação |
| Animação que muda o movimento | No dono do movimento, sem duplicar o efeito | Simulação, sem guardar `AnimationTrack` entre frames |
| Som e efeitos | Cliente | Cliente, fora da simulação e sem repetir |

- **✓ `BindToSimulation` usa 30 Hz por padrão.** Ele exige `UseFixedSimulation`, e a
  prioridade padrão é 2000. Números menores rodam antes. Prioridades iguais não têm
  ordem garantida.
- **✓ Em SA, o callback roda de novo na correção.** Ele dá erro ao acessar membros
  **sem *Simulation Access***. Use `time()`, não `os.clock()`, e atributos em instâncias
  previstas. Só escreva nesses atributos dentro da simulação. Apenas os primeiros 64 de
  cada instância replicam, e nomes e textos têm até 50 caracteres.
- **✓ Simulation Access, conforme a documentação de 01/12/2026:**
  - **Com acesso:** em `Humanoid`, `GetState`, `ChangeState`, `GetStateEnabled`,
    `SetStateEnabled`, `FloorMaterial`, `Jump`, `JumpHeight`, `WalkSpeed`, `Move` e
    `GetRelativeVelocityAtFloor`; `AssemblyLinearVelocity`, `ApplyImpulse`,
    `AssemblyMass` e `GetVelocityAtPosition`; `VectorForce.Force`; `Workspace.Gravity`;
    Raycast, Spherecast, Blockcast e Shapecast; e todas as propriedades e os métodos
    listados para `ControllerManager`, `GroundController`, `AirController` e
    `ControllerPartSensor`.
  - **Sem acesso indicado:** `Humanoid.Health`, `MaxSlopeAngle`, `PlatformStand` e
    `GetMoveVelocity`; e os eventos `Pressed`, `Released` e `StateChanged` de
    `InputAction`. `InputAction:GetState()` tem acesso.
  - **Atenção:** exemplos oficiais usam `Players:GetPlayers()`, `Player.Character` e
    `RunService:IsServer()` na simulação, mas a referência não indica acesso nesses
    membros. Pegue as referências **fora do callback** e teste.
- Em SA, inputs que mudam a simulação usam `InputAction` em um `InputContext` **dentro do
  Player**. **✓** Inputs de outros jogadores não são enviados ao cliente por padrão. Os
  personagens deles aparecem um pouco no passado.
- A documentação também sugere **aceleração menor** para reduzir diferenças visíveis
  causadas pela rede. Compare isso com a resposta desejada. Não deixe o controle lento
  só por esse motivo.
- A física usa 240, 120 ou 60 Hz. O guia e a referência discordam sobre o padrão, então
  escolha Fixed ou Adaptive e meça. O cliente tem limite padrão de 60 FPS, que pode
  chegar a 240 no Windows. O servidor tem limite de 60.

## Controller próprio

A cada passo fixo: resolva sobreposições → mova com sweep → deslize pela normal → teste
degrau acima, à frente e abaixo → confirme o piso com `normal:Dot(up)` → atualize
plataforma e velocidade. Limite as repetições e trate os casos que não se resolverem.

- Um personagem **ancorado fica sob controle do servidor** e não recebe a previsão
  padrão do dono. Sem SA, a resposta local exige separar o corpo previsto do oficial e
  reconciliar os dois. Isso vai além de uma mudança de movimento. Avise a pessoa sobre
  o custo.
- **✓ Shapecasts ignoram peças que já estão sobrepostas no início.** Faça antes uma
  consulta como `GetPartsInPart` ou `GetPartBoundsInBox`. A segunda usa caixas, então
  pode encontrar peças que o volume real não toca.
- **✓** Blockcast aceita tamanho até 512 studs e distância até 1.024. Nos outros
  shapecasts, a distância também vai até 1.024. Spherecast aceita raio até 256.
  **✓** `RaycastParams.Margin` aumenta a forma e conta no limite de tamanho. **✓** Com
  ela, um Raycast funciona como um spherecast desse raio.
- Em outubro de 2026, os casts antigos passaram para a nova implementação, com geometria
  exata de MeshParts. **Reteste distâncias e margens antigas.**
- No cliente, consultas só encontram o que foi carregado pelo streaming.
- Antes de trocar o controller, liste água, escadas, trusses, seats, Tools, ragdoll,
  respawn, câmera, animações e NPCs. Confira cada um depois.

## Assistências de espaço

- **Canto do teto:** teste a pose atual e pequenos ajustes laterais com cast e overlap.
  Use a menor opção livre, confira o caminho e limite a soma.
- **Borda:** confirme a parede à frente, ache o topo com um cast para baixo e teste o
  volume no destino. Verifique altura, normal, espaço, velocidade e intenção. Um mantle é
  uma ação própria com animação.
- **Atração:** limite distância, ângulo, velocidade e duração. Use histerese, permita
  cancelar e não atravesse paredes.
- Mova o personagem no mesmo sistema de autoridade do movimento. Em SA, faça isso **na
  simulação** e confirme os membros usados. Não foi confirmado se um mantle completo
  pode ser previsto com os membros disponíveis.
- Inclua avatares extremos, plataformas móveis e limites do streaming.

## Rede

- Fora do SA, o cliente pode ter *network ownership* e forjar posição e velocidade.
  **`WalkSpeed` alterado pelo cliente replica, mas o valor não serve como anti-cheat.** O
  servidor deve limitar velocidade, teleportes, zonas e ações, com tolerância controlada.
  `GetNetworkPing()` é RTT em **segundos**, não a hora confiável de um input.
- Mude propriedades do Humanoid de um jogador no cliente desse jogador, exceto quando a
  regra precisar do servidor. Para regras competitivas, revise a autoridade de todo o
  movimento.
- Um ID evita efeitos repetidos no cliente, mas **não impede sozinho** uma ação repetida
  no servidor.
- Em SA, RemoteEvents podem ficar fora de ordem em relação às propriedades. Não os use
  para decidir a ordem dentro da simulação.

## Testes

- Meça no jogo: altura, tempo até o topo, tempo no ar, t90, distância de parada,
  inversão, alcance, rampas e janelas. Registre avatar, massa, propriedades, `dt`, ping,
  dispositivo e versão.
- Use 30, 60, 120 e 240 FPS quando possível. Em SA, compare Hz30 e Hz60 para encontrar
  uma configuração errada.
- O Network Simulator soma seus valores à conexão real. O perfil padrão já adiciona 8 ms
  de ida e 8 ms de volta, então **zere os valores** na primeira medição.
- `UserInputService:CreateVirtualInput()` pode testar teclado, mouse e ponteiro no
  Studio, mas também pode retornar `nil`. `StudioTestService` permite até 8 clientes.
- Em SA, `Ctrl+Shift+F6` (`⌘+Shift+F6` no Mac) mostra previsão, inputs aceitos e
  FPS do servidor. **✓ Abaixo de 59 FPS, o servidor não acompanha a simulação.**
- O modo Shapecasts, em Visualization Modes, mostra origem, destino e contatos.
- Faça um teste publicado com o servidor cheio. O Studio não mede a sensação, a latência
  física ou o uso real do toque.

## Não confirmado

- Aceleração, controle aéreo e maior degrau do Humanoid; regras completas dele para
  plataformas móveis; velocidade exata do pulo em todos os casos.
- O estado atual dos problemas da CCL base e a compatibilidade da CCL2 com NPCs.
- Se `simulationAccess` garante que todo o estado interno volta no rollback. Ele indica
  os acessos permitidos. A documentação diz que propriedades com esse acesso são
  previstas, mas isso não confirma cada estado interno de Humanoid e controllers.
- O exemplo de SA com servidor cheio, ping alto ou personagens que entram e saem. O
  relato sobre input lento continua sem correção confirmada.

## Fontes

- [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid),
  [estados](https://create.roblox.com/docs/reference/engine/enums/HumanoidStateType),
  [StarterPlayer](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer),
  [tutorial de pulo](https://create.roblox.com/docs/tutorials/curriculums/core/scripting/script-an-upgrade-button),
  [unidades](https://create.roblox.com/docs/physics/units) e
  [avatar](https://create.roblox.com/docs/studio/avatar-settings).
- [GroundController](https://create.roblox.com/docs/reference/engine/classes/GroundController),
  [AirController](https://create.roblox.com/docs/reference/engine/classes/AirController),
  [ControllerManager](https://create.roblox.com/docs/reference/engine/classes/ControllerManager) e
  [ControllerPartSensor](https://create.roblox.com/docs/reference/engine/classes/ControllerPartSensor).
- [CCL base](https://devforum.roblox.com/t/full-release-the-future-of-character-movement-character-controller-library/4565267),
  [CCL2, beta](https://devforum.roblox.com/t/studio-beta-expanding-the-character-controller-library-new-default-abilities-custom-abilities-api/4863739) e
  [habilidades próprias](https://create.roblox.com/docs/characters/character-controller-library/custom-abilities).
- [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService),
  [SA](https://create.roblox.com/docs/projects/server-authority),
  [técnicas de SA](https://create.roblox.com/docs/projects/server-authority/techniques),
  [lançamento do SA](https://devforum.roblox.com/t/full-release-ship-fair-and-competitive-games-with-server-authority/4727993) e
  [relato de atraso](https://devforum.roblox.com/t/server-authority-input-delay-scales-with-player-count-at-high-ping/4763481).
- [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart),
  [constraints](https://create.roblox.com/docs/physics/mover-constraints),
  [passo da física](https://create.roblox.com/docs/physics/adaptive-timestepping) e
  [network ownership](https://create.roblox.com/docs/physics/network-ownership).
- [WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot),
  [RaycastParams](https://create.roblox.com/docs/reference/engine/datatypes/RaycastParams),
  [mudanças nos casts](https://devforum.roblox.com/t/upgrading-shapecasts-margins-size-gradients-optimizations-and-more/4963119),
  [contatos](https://devforum.roblox.com/t/collision-summaries-api-detailed-collision-data-from-the-engine/4918568) e
  [wedges](https://devforum.roblox.com/t/upcoming-fixes-for-wedge-part-collisions/4984595).
- [UserInputService](https://create.roblox.com/docs/reference/engine/classes/UserInputService),
  [InputAction](https://create.roblox.com/docs/reference/engine/classes/InputAction),
  [Network Simulator](https://create.roblox.com/docs/studio/network-simulator),
  [modos de teste](https://create.roblox.com/docs/studio/testing-modes),
  [limites de FPS](https://create.roblox.com/docs/performance-optimization/identify) e
  [segurança](https://create.roblox.com/docs/scripting/security/client-server-boundary).
- [API dump 0.748](https://setup.rbxcdn.com/version-8d7a1009c17e4ff8-Full-API-Dump.json).
