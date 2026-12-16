# Camada Roblox por contexto: câmera, movimento e feedback especializados

**Corte:** 2026-12-02. Complementa `05_roblox.md` sem repetir o que já está lá: defaults do Humanoid, CCL em geral, Server Authority (SA), IAS, câmera básica, colisão/oclusão, SmoothDamp, háptica e partículas. Quando um ponto depende disso, o texto só aponta "ver 05".

**Tipos de evidência**
- **[DOC]** Creator Docs, lido na fonte do repositório [Roblox/creator-docs](https://github.com/Roblox/creator-docs) (licença CC-BY-4.0), commit `e5077d6` de 2026-12-02. O link aponta para a página publicada equivalente. A data é a do repositório, não a de cada página.
- **[DUMP]** [Full API Dump 0.749.0.7491426](https://setup.rbxcdn.com/version-7f4fdf0456f844a4-Full-API-Dump.json), com `last-modified` 2026-11-30. Ele prova nome, tags, segurança e default de classe. Não prova se o recurso está em beta nem se funciona em jogo publicado.
- **[ESPELHO]** Scripts do PlayerModule no [espelho comunitário Roblox-Client-Tracker](https://github.com/MaximumADHD/Roblox-Client-Tracker), commit `bd07b7fa` de 2026-12-01 (v0.749.0.7491426). É fonte secundária: o código é interno e pode mudar, e depende de FFlags cujo valor real não conheço.
- **[ANÚNCIO]** Post de staff no DevForum.
- **[COMUNIDADE]** Threads e módulos de terceiros. Para repositórios, licença, último push e estrelas vêm da API pública do GitHub, consultada em 2026-12-02.
- **[INFERÊNCIA]** Conclusão minha.

**Status** usa released, beta, announced, deprecated, removed ou não confirmado. Todo Luau abaixo é original e mínimo, e **não foi executado no Studio**. Os números são pontos de partida para playtest. Nada aqui recomenda recriar um jogo existente.

---

## Câmera por contexto: first-person, over-the-shoulder, lock-on, 2D lateral, top-down/isométrica e câmeras fixas/trilho

### Takeaway
A câmera padrão (`CameraModule`) cobre bem 1ª pessoa e terceira pessoa livre. Ela tem dois ganchos baratos: `Humanoid.CameraOffset` para bob e ombro, e `Humanoid.AutoRotate` para orientar o personagem. Shoulder cam fora do mouse, lock-on, 2D, top-down e câmeras fixas pedem uma câmera `Scriptable` própria ou um override pós-câmera em `RenderPriority.Camera+1`. A armadilha central fica fora da câmera: o `ControlModule` padrão converte o input em direção de mundo usando o `CFrame` atual da câmera. Cortes, câmera lateral e câmeras fixas mudam então a direção do movimento, a menos que você intercepte esse passo. A projeção ortográfica continua **Studio beta**, sem suporte em jogos publicados, em 2026-12-02.

### Cited Findings

#### Status e API por contexto

| API ou recurso | Status (2026-12-02) | Evidência |
|---|---|---|
| `StarterPlayer/Player.CameraMode = LockFirstPerson` | released. Esconde o personagem para o dono, menos Tools | [DOC Camera](https://create.roblox.com/docs/workspace/camera) |
| `Humanoid.CameraOffset` | released. Espaço do HumanoidRootPart (HRP); o code sample oficial se chama "Walking-Camera-Bobble-Effect" | [DOC Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) |
| `Humanoid.AutoRotate` | released, default `true` | [DOC Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid); [DUMP] |
| `Camera.ProjectionType/OrthographicSize/OrthographicMode/ViewStretch` | **Studio beta; jogos publicados não podem usar.** No dump estão sem tag de beta, com defaults Perspective, 35, Vertical e 1 | [DOC Camera](https://create.roblox.com/docs/workspace/camera); [DUMP] |
| `Camera:Interpolate`, `SetCameraPanMode`, `GetPanSpeed`, `GetTiltSpeed`, `PanUnits`, `TiltUnits`, `CoordinateFrame`, `focus` | **deprecated** | [DUMP] |
| `UserInputService.MouseDeltaSensitivity` | released, faixa 0–10. A doc diz que **não** altera o ícone do mouse nem a sensibilidade de câmera escolhida pelo usuário | [DOC UIS](https://create.roblox.com/docs/reference/engine/classes/UserInputService) |
| `Enum.RenderPriority` | First 0, Input 100, **Camera 200**, Character 300, Last 2000 | [DUMP] |

#### Como o PlayerModule interage

- [DOC] A página de câmera diz que a câmera embutida oferece terceira pessoa e 1ª pessoa opcional. Para over-the-shoulder, isométrica e similares, ela sugere ajustar propriedades ou "replace it entirely". [Camera](https://create.roblox.com/docs/workspace/camera)
- [DOC] O tutorial oficial de câmera lateral e isométrica **não** usa Scriptable. Ele mantém a câmera padrão e sobrescreve `camera.CFrame` todo frame com `BindToRenderStep(..., Enum.RenderPriority.Camera.Value + 1, ...)`. A câmera fica a uma profundidade Z fixa (24 studs no exemplo) e olha para HRP + 2 studs. Na isométrica, o mesmo offset entra nos três eixos, com FOV 20 e mais distância para achatar a imagem. O tutorial não restringe o movimento a um plano. [Tutorial](https://create.roblox.com/docs/tutorials/use-case-tutorials/input-and-camera/control-the-users-camera)
- [ESPELHO] Com `CameraType = Scriptable`, o `CameraModule` desliga o controller de câmera. Só Custom e Follow contam como tipos elegíveis para parte da lógica. Um comentário trata "nenhum controller ativo (ex.: Scriptable)" com um fallback para terceira pessoa. [CameraModule/init.lua](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/bd07b7fa/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/init.lua)
- [ESPELHO] O `ControlModule` lê `Workspace.CurrentCamera.CFrame` em `calculateRawMoveVector`. Ele projeta o vetor relativo à câmera no plano XZ pelo yaw da câmera e depois chama `Player:Move(worldMoveVector, false)`. Na prática, a direção do stick ou de WASD depende do CFrame da câmera **no momento** do cálculo. [ControlModule/init.lua](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/bd07b7fa/scripts/PlayerScripts/StarterPlayer/PlayerModule/ControlModule/init.lua)
- [ESPELHO] O changelog do ControlModule registra, em 2025-07-24, a troca de `TouchEnabled` por `PreferredInput` (KeyboardAndMouse, Gamepad, Touch, MicroGamepad) na escolha de movement mode, camera mode e shift lock. O mesmo arquivo usa um offset fixo de 1ª pessoa de 0,5 e confia no head-follow só dentro de um zoom escalado por HeadScale. [ControlModule/init.lua](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/bd07b7fa/scripts/PlayerScripts/StarterPlayer/PlayerModule/ControlModule/init.lua); enum em [DUMP]
- [ESPELHO] Shift Lock (`MouseLockController`) só fica disponível quando `PreferredInput == KeyboardAndMouse`, `DevEnableMouseLock` está ligado, o usuário escolheu `ControlMode.MouseLockSwitch`, não usa ClickToMove e `DevComputerMovementMode` não é Scriptable. O offset padrão é `Vector3.new(1.75, 0, 0)`. **Touch e gamepad não têm Shift Lock nativo.** [MouseLockController.lua](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/bd07b7fa/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/MouseLockController.lua)
- [DOC] Com `AutoRotate = true`, o personagem gira aos poucos para a direção do movimento. Com `false`, fica parado, a menos que uma força gire o HRP. A rotação de personagens de jogador também depende de `UserGameSettings.RotationType`: com `CameraRelative`, o personagem olha para a câmera em 1ª pessoa ou Shift Lock. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
- [COMUNIDADE] Há anos a comunidade pede para "forçar Shift Lock" e não há API oficial para isso. As soluções usam `MouseBehavior = LockCenter` + `CameraOffset` + alinhamento do HRP. Um relato aponta que só LockCenter não gira o personagem. Não li todas as respostas. [Thread](https://devforum.roblox.com/t/how-can-i-force-shift-lock/239206), [outra](https://devforum.roblox.com/t/force-shift-lock-without-changing-camera-module/1534089)

#### Top-down e ortográfica

- [DOC] A página de câmera, no commit de 2026-12-02, recomenda ortográfica para 2D, isométrica e top-down. Ela diz que a projeção "is a Studio beta, so published games can't use it yet". Os dados do beta (data, limites, bugs) estão no 05. [Camera](https://create.roblox.com/docs/workspace/camera)
- [DOC] Existe uma página de vídeo oficial, "How to make a top-down camera system (MOBAs/RTS)", que cita a ortográfica. Só confirmei que a página existe no repositório, não o conteúdo do vídeo. [Vídeo](https://create.roblox.com/docs/videos/how-to-make-a-top-down-camera-system-mobas-rts-on-roblox)

#### Módulos de comunidade (câmera)

| Módulo | Licença | Último push | Uso | Avaliação |
|---|---|---|---|---|
| [Quenty/NevermoreEngine](https://github.com/Quenty/NevermoreEngine) | MIT | 2026-12-02, 646★ | Pacotes `camera` (stack de câmera), `camerainfo`, `firstpersoncharactertransparency`, `spring` | Mantido. É um framework grande e acopla ao loader dele |
| [Sleitnick/RbxCameraShaker](https://github.com/Sleitnick/RbxCameraShaker) | MIT | 2023-07-06, 131★ | Shake com presets | Estável, mas sem manutenção recente |
| [EgoMoose/gravity-camera](https://github.com/EgoMoose/gravity-camera) | MIT | 2025-01-09 | Fork do PlayerModule para up vector customizado | Mostra como fazer um fork. Pode ficar defasado em relação ao PlayerModule com IAS |
| [EgoMoose/rbx-wallstick](https://github.com/EgoMoose/rbx-wallstick) | MIT | 2026-11-02, 52★ | Prende o personagem a superfícies, com câmera ajustada | Mantido. Útil para gravidade e paredes |

Repos de lock-on e viewmodel com 0–8★ ([skyzwrl/camera-system](https://github.com/skyzwrl/camera-system), [JonathanKwak/R6-viewmodel-arms](https://github.com/JonathanKwak/R6-viewmodel-arms)) não têm adoção que comprove qualidade. Não os recomendo.

### Inferences

**First-person**
- Base: `CameraMode = LockFirstPerson`. Em vez de abrir um fork, faça o head bob escrevendo `Humanoid.CameraOffset` num loop do cliente. É o caminho do code sample oficial e não disputa com o CameraModule. Como o offset é relativo ao HRP, o bob lateral acompanha o yaw do corpo, e em 1ª pessoa o corpo segue a câmera via `CameraRelative`. Zere o offset fora do chão, em VR e com "reduzir movimento" ligado (ver 05).
- Viewmodel: use um modelo local, preso por `RenderStepped` ou por bind em Camera+1 a `camera.CFrame * offset` **depois** de bob e recoil. Os braços do personagem real continuam escondidos pelo `TransparencyController`. Se você mostrar os braços reais, a escrita em `LocalTransparencyModifier` precisa vir depois desse controller (ver 05). Os outros jogadores veem o corpo real com animação de 3ª pessoa: separe as duas camadas.
- FOV de arma: faça o ADS interpolando `Camera.FieldOfView` com `dt` e não toque no FOV base do usuário. Não há FOV separado para o viewmodel (05). Compense com escala e distância. Para o ADS não ficar "rápido demais" com mouse, escale o delta de mira por `FOV_ads/FOV_base` em um aim próprio. `MouseDeltaSensitivity` não altera a sensibilidade escolhida pelo usuário na câmera padrão, então não garante esse efeito (ver Gaps).
- Mobile: em `LockFirstPerson`, o arrasto de câmera divide a tela com o thumbstick. Botões de fogo e ADS precisam ficar fora da zona de câmera. Gamepad: assistência de mira é sua, porque não há aim assist nativo documentado (05).

**Over-the-shoulder**
- Mouse: `CameraOffset = (x≈1.5–2, y, 0)` + `MouseBehavior = LockCenter` + `AutoRotate = false` + yaw do HRP alinhado ao yaw da câmera por `AlignOrientation` ou CFrame no cliente. Assim você reproduz o Shift Lock sem depender de `DevEnableMouseLock`, que a doc já descreve como caminhando para deprecation (05).
- Touch e gamepad: como o MouseLockController não existe nesses inputs [ESPELHO], o modo ombro precisa da sua lógica de alinhamento. Ative sempre por estado (mirando, em combate), não pelo input.
- Shoulder swap, colisão de câmera junto à parede e ajuste fino pedem Scriptable, porque `CameraOffset` entra **antes** do Popper. Em parede próxima, o ombro empurra a câmera para dentro do muro (ver colisão no 05).
- Fork ou substituição: até 2026-12 o PlayerModule não expõe API pública de câmera (05). Prefira um override em Camera+1 a um fork. Faça fork, ou um `require("@rbx/PlayerModule")` com o módulo padrão desligado, só se precisar mexer na entrada de câmera.

**Lock-on**
- Use `AutoRotate = false` enquanto houver alvo e gire o HRP para o alvo só no yaw, com taxa limitada (`AlignOrientation` no cliente dono). Use a câmera padrão em Scriptable, ou um override em Camera+1, que posiciona a câmera atrás do jogador mirando o ponto médio jogador–alvo. Como o ControlModule usa o CFrame da câmera, "frente" passa a ser a direção do alvo, e strafe circular sai de graça.
- Ao soltar o lock, devolva `AutoRotate = true` e reinicie a velocidade do SmoothDamp. Seleção e histerese estão no 05.

**2D lateral**
- Câmera: siga o tutorial em Camera+1 ou use Scriptable, com profundidade fixa e look-ahead. Movimento: o ControlModule ainda gera componente Z, porque W/S apontam "para dentro" da câmera lateral. Projete o vetor no eixo X: desligue `ControlModule.Enabled` e chame `Humanoid:Move(Vector3.new(x,0,0), false)` com input IAS, ou corrija o drift de Z com `LinearVelocity` em `VelocityConstraintMode.Plane`/`Line` (o enum existe: Line, Plane, Vector [DUMP]) ou zerando Z do HRP no servidor/dono. A física continua 3D: restrinja também NPCs e projéteis ao plano.
- Ortográfica: use no máximo para protótipo no Studio. Para publicar, use perspectiva com FOV baixo (~15–25) e distância maior, como no tutorial isométrico. Teste a precisão de profundidade.

**Top-down e isométrica**
- Use Scriptable com pitch fixo e yaw fixo ou em passos de 90°. O movimento em diagonal da tela deve sair do yaw da câmera, que o ControlModule já aplica. Para click-to-move, use `Camera:ViewportPointToRay` + raycast.
- Oclusão: telhados e paredes entre a câmera e o personagem devem ficar transparentes por `LocalTransparencyModifier`, aplicado por tags ou zonas, e não por raycast a cada frame. Em top-down, o Popper padrão não ajuda.
- Streaming: a câmera longe do personagem pede Frustum Streaming ou `RequestStreamAroundAsync` (05).

**Câmeras fixas e de trilho**
- Zonas: volumes com tag (`CollectionService`) + `Workspace:GetPartBoundsInBox` ou checagem de ponto contra a zona. A câmera vira Scriptable, com corte seco ou blend curto.
- **Preservar a direção do input em cortes:** o ControlModule recalcula a direção pelo CFrame novo e o jogador inverte no meio do corredor. Desligue o ControlModule (`Enabled = false`) e calcule o movimento a partir de uma "câmera de referência" que só muda quando o stick volta ao neutro ou gira mais de ~45°. Outra opção é fazer um fork só de `calculateRawMoveVector`. Esse "direction hold" é a técnica clássica de câmeras fixas. A Roblox não documenta isso: é [INFERÊNCIA] a partir do [ESPELHO].
- Mobile: o arrasto de câmera não tem efeito numa câmera fixa. Use a área para gestos ou esconda essa expectativa na UI.

Exemplo mínimo de direction hold. É original e **não foi executado no Studio**.

```lua
-- LocalScript. Depende de ControlModule desligado e de moveInput: Vector2 vindo da IAS.
local RunService = game:GetService("RunService")
local cam = workspace.CurrentCamera
local refYaw: CFrame? = nil

local function yawOf(cf: CFrame): CFrame
	local look = cf.LookVector * Vector3.new(1, 0, 1)
	if look.Magnitude < 1e-3 then
		return CFrame.identity
	end
	return CFrame.lookAt(Vector3.zero, look.Unit)
end

RunService:BindToRenderStep("DirHold", Enum.RenderPriority.Input.Value + 1, function()
	local humanoid = getHumanoid() -- função sua
	local v = moveInput -- Vector2 da IAS
	if v.Magnitude < 0.2 then
		refYaw = nil -- neutro: a próxima entrada adota a câmera atual
		humanoid:Move(Vector3.zero, false)
		return
	end
	refYaw = refYaw or yawOf(cam.CFrame)
	humanoid:Move(refYaw:VectorToWorldSpace(Vector3.new(v.X, 0, -v.Y)), false)
end)
```

### Gaps
- Não achei data nem anúncio de quando a ortográfica, ou `ViewStretch`, vai funcionar em jogos publicados. A doc de 2026-12-02 ainda diz Studio beta.
- Não confirmei se a câmera padrão lê `GetMouseDelta`, ou seja, se `MouseDeltaSensitivity` afeta a rotação dela. A doc é ambígua. Teste antes de usar para sensibilidade de ADS.
- Não há API oficial para "forçar Shift Lock" nem para lock-on. Não encontrei status anunciado de deprecation **com data** para `DevEnableMouseLock`; só a frase da doc (05).
- Não achei módulo open-source de lock-on, câmera de trilho ou viewmodel com adoção ampla e manutenção recente.
- Não verifiquei, em hardware real, como `CameraOffset` interage com `CameraMode` e a escala HeadScale de avatares muito pequenos.

---

## Movimento por contexto: obby/precisão, dash de combate, traversal, natação, horror e competitivo

### Takeaway
Para precisão, a alavanca mais forte e barata é **Avatar Settings → Consistent Gameplay**, que dá altura igual e Single Collider. Junto com `UseJumpPower=false` + `JumpHeight`, isso elimina a variação de pulo e de hitbox entre avatares. O dash oficial, no exemplo da CCL, é um `ApplyImpulse` proporcional à massa. `ApplyImpulse` em parte de dono-servidor só funciona chamado do servidor; no personagem, que pertence ao cliente, o cliente aplica e a física replica. Climbing nativo depende de TrussPart ou "escada" de parts, a 70% da WalkSpeed. Wall run, mantle e slide são customizados, por CCL custom ability (beta) ou por mover constraints. A natação nativa só existe em Terrain water.

### Cited Findings

#### Obby e precisão

- [DOC] O preset **Consistent Gameplay** das Avatar Settings "sets all avatars to the same height with the same box collider". A aba Movement tem Collision = Default (OuterBox), **Single Collider** (tamanho configurável e hit/touch por parts ou colliders) e Legacy (InnerBox, só por compatibilidade). Também tem Animation Packs (Player Choice, Standard R15, Standard R6) e Abilities (Legacy Humanoid ou CCL). [Avatar Settings](https://create.roblox.com/docs/studio/avatar-settings)
- [ANÚNCIO] Avatar Settings entrou como "initial release" em **2025-07-21**, sem rótulo de beta. Ressalvas do post:
  - Single Collider cria uma `CollisionPart` invisível sob o HRP em runtime.
  - Scripts que esperam HRP, UpperTorso ou LowerTorso colidíveis precisam mudar.
  - Cálculos de altura devem usar o valor das Settings, porque a escala pode ainda não ter sido aplicada.
  - **StarterCharacter não é afetado.**
  - O update de 2025-08-19 corrigiu Custom Height e Build não aplicados. Alguns avatares UGC ainda podem parecer menores que a altura escolhida.
  
  [Post](https://devforum.roblox.com/t/introducing-avatar-settings-more-control-for-developers-better-expression-for-players/3828640)
- [DOC] `Humanoid.UsesAvatarCollider` fica true quando um collider das Avatar Settings, como SingleCollider, faz toda a colisão. Nesse caso, as partes do corpo não colidem, exceto em Dead. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid). [DUMP] Ela é `Hidden` e só leitura para scripts. `Enum.AvatarSettingsCollisionMode` = Default, SingleCollider, Legacy. `Humanoid:ApplyAvatarRules` está **deprecated** em favor de `ApplyAvatarRulesAsync`.
- [DOC] O doc diz que Avatar Settings muda defaults que não ficam visíveis fora da interface das settings nem acessíveis por script. [Avatar Settings](https://create.roblox.com/docs/studio/avatar-settings)
- [DOC] `UseJumpPower` vem de `StarterPlayer.CharacterUseJumpPower`, default **true**. Com false, `JumpHeight` garante a altura do pulo. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid). [DUMP] O default de classe de `JumpHeight` é 7,2.

#### Dash e esquiva

- [DOC] A CCL custom ability de exemplo é um **Dash**: `StartsWhen = All(Sensor.Ground, Not("DashCooldown"))`, `DashWindow` de 0,2 s, `DashCooldown` de 1,0 s. O `OnStart` aplica `ApplyImpulse(RootLookVector * 80 * AssemblyMass)`. [Custom abilities](https://create.roblox.com/docs/characters/character-controller-library/custom-abilities)
- [DOC] **Conflito de status:** a página índice da CCL, no commit de 2026-12-02, mostra o BetaAlert "The CCL is currently in beta". O 05 registrou a base da CCL como released e as custom abilities como Studio Beta. Trate a CCL inteira como beta até confirmar. [CCL](https://create.roblox.com/docs/characters/character-controller-library)
- [DOC] `ApplyImpulse` é instantâneo, aplicado no centro de massa, e o efeito depende da massa. Em parte de dono-servidor, precisa ser chamado de Script do servidor. Em parte de dono-cliente por ownership automático, pode vir do cliente ou do servidor. Chamado do cliente numa parte do servidor, **não faz nada**. [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart)
- [DOC] `LinearVelocity` mantém velocidade constante ao longo de um vetor, uma linha ou um plano 2D. Ela cobre a maioria dos usos do `BodyVelocity`, que está deprecated. [Mover constraints](https://create.roblox.com/docs/physics/mover-constraints). [DUMP] `VelocityConstraintMode` = Line, Plane, Vector (default Vector). `ForceLimitsEnabled` tem default true.
- [DOC] O cliente dono de uma parte pode mandar física falsa: teleportar, atravessar paredes. `Touched` segue o ownership, então o cliente pode disparar `Touched` que o servidor não viu. `SetNetworkOwner(nil)` deve ser usado com moderação, porque causa jitter. [Network ownership](https://create.roblox.com/docs/physics/network-ownership)

#### Traversal

- [DOC] Humanoids sobem escadas de Parts ou TrussParts a **70% da WalkSpeed**. O evento `Climbing` nem sempre dispara com 0 ao parar. Desligue com `SetStateEnabled`. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
- [DOC] TrussPart tem tamanho fixo de `2×2×n`, com n par até 512, e não aceita Decal nem Texture. Para uma escada visual própria, use uma TrussPart invisível alinhada a um mesh com `CanCollide=false`. [TrussPart](https://create.roblox.com/docs/reference/engine/classes/TrussPart)
- [DOC] A CCL tem sensores `Sensor.Climb` (superfície escalável no alcance) e `Sensor.Water`/`Sensor.WaterSurface`. A documentação de condições usa labels como "WallClimbing" num exemplo de `Any()`. Não há ability de wall climb pronta documentada. [CCL](https://create.roblox.com/docs/characters/character-controller-library)
- [DUMP] `ClimbController`, `SwimController`, `GroundController`, `AirController` e `ControllerManager` existem sem tag de beta. O 05 registra o status do ControllerManager.

#### Natação

- [DOC] Pôr o estado `Swimming` fora d'água faz o Humanoid ir automaticamente para `GettingUp`. Na prática, a natação nativa depende de Terrain water. [Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid)
- [DOC] `SwimController` é o controller do ControllerManager durante a natação, com pitch e roll configuráveis (`PitchMaxTorque`, `PitchSpeedFactor`, `RollMaxTorque`, `RollSpeedFactor`), escalados por `BaseTurnSpeed`. [SwimController](https://create.roblox.com/docs/reference/engine/classes/SwimController)

#### Horror e competitivo

- [DOC] A doc de VR registra um conflito de conforto (05). Para horror, a regra que pesa é a de conteúdo, vista na seção de feedback.
- SA e predição: o status está no 05 (SA released em 2026-07-09, opt-in, dependente da NGR em beta).

#### Módulos de comunidade (movimento)

| Módulo | Licença | Último push | Uso |
|---|---|---|---|
| [EgoMoose/rbx-wallstick](https://github.com/EgoMoose/rbx-wallstick) | MIT | 2026-11-02 | Andar em paredes e tetos com gravidade relativa |
| [howmanysmall/Janitor](https://github.com/howmanysmall/Janitor) / [Sleitnick/RbxUtil](https://github.com/Sleitnick/RbxUtil) (Trove, Signal) | MIT | 2026-07-28 / 2026-11-21 | Limpar constraints e conexões de habilidades temporárias |

Não achei módulo de wall run ou mantle com licença clara e manutenção ativa.

### Inferences

**Obby**
- Para precisão, ligue Consistent Gameplay + Single Collider e `CharacterUseJumpPower=false` com `JumpHeight` fixo. Altura, hitbox e pulo ficam iguais para todos. O custo é a liberdade de avatar, que pesa muito na cultura Roblox. Um meio-termo é Custom Scale com faixa estreita.
- Num obby, use altura de pulo e WalkSpeed **fixas e conhecidas**, publique-as no design do nível (gaps < alcance com margem) e meça com o collider real.
- Sombra e indicador de pouso não existem nativos. Faça um raycast para baixo do HRP a cada frame no cliente e posicione um decal ou uma part fina, sem colisão e sem query, no ponto de contato. Esconda quando a distância passar de um limite. Use só no cliente e exclua do raycast o personagem e o próprio indicador.
- Checkpoints e kill bricks: o `Touched` de dono-cliente é confiável para *feedback*, mas o servidor decide progresso (ver ownership). Coyote time e buffer estão no 05.

**Dash e i-frames**
- **Sem SA** (padrão): o cliente aplica `ApplyImpulse` ou uma `LinearVelocity` curta no próprio HRP, para resposta imediata, e manda um RemoteEvent ao servidor. O servidor valida cooldown, estado e deslocamento máximo pela posição seguinte e abre a janela de i-frames no **tempo do servidor**. Para compensar latência, ele também aceita hits que chegam até ~RTT/2 depois do fim da janela. O cliente só ganha a física de graça.
- **Com SA**: a habilidade precisa rodar no código de simulação compartilhado (CCL ou `BindToSimulation`) para que a predição e a reconciliação não puxem o jogador de volta (05). As i-frames viram estado simulado e replicado, não um remote.
- `ApplyImpulse` ou `LinearVelocity`: o impulso é simples, mas o atrito do Humanoid e o controle de movimento corroem a velocidade, e a distância varia com o chão. A `LinearVelocity` com `MaxForce` alto por 0,15–0,25 s dá distância previsível. Remova-a ao fim (Janitor/Trove) e restaure o controle. Para dash estritamente horizontal, use `VelocityConstraintMode.Plane` e preserve a gravidade.

**Traversal**
- Escada: TrussPart invisível + mesh. Ajuste a velocidade de subida por `WalkSpeed`, já que subir é 0,7×.
- Wall run: detecte a parede com um raycast lateral durante o estado Freefall. Aplique `LinearVelocity` no plano da parede com gravidade reduzida (`VectorForce` contrária, parcial) e limite o tempo. Saia com um impulso para fora da parede.
- Mantle: com um raycast frontal na altura do peito e outro de cima para baixo à frente, ache a borda. Desligue o controle e faça tween/`AlignPosition` do HRP até o topo, com a animação. Em Humanoid, desligue `Climbing` para evitar conflito.
- Slide: troque o collider ou a HipHeight e aplique uma `LinearVelocity` decrescente. A CCL custom ability (beta) é o lugar "oficial" para essas habilidades e dá predição com SA. Fora da CCL, tudo isso é dono-cliente e precisa de validação de distância no servidor.

**Natação**
- Natação nativa vem por Terrain water. Para água em parts, como piscinas estilizadas, implemente "nado" próprio: com o Humanoid em `Physics`/PlatformStand ou com ControllerManager + SwimController, use uma `VectorForce` de empuxo e mude o estado por zona.
- Feedback de entrada na água: veja a seção de feedback.

**Horror**
- Stamina e sprint: o servidor mantém a stamina, e o cliente prediz o `WalkSpeed` para resposta imediata. Ao zerar, aplique a penalidade com histerese (por exemplo, volta a correr só a partir de 30%), para evitar flicker.
- O ritmo vem de WalkSpeed baixa, aceleração lenta (o Humanoid não tem aceleração configurável nativa; ver 05) e câmera mais pesada. Desligue o Shift Lock se o design pedir vulnerabilidade.
- Use a respiração como feedback de stamina: o volume de um `AudioPlayer`/`Sound` segue a stamina, em vez de só uma barra.

**Competitivo**
- Use SA quando o custo de cheat de movimento for alto (speed, teleport, fly). Fora dele, o servidor precisa validar o deslocamento por tick. Com Consistent Gameplay, a hitbox é igual para todos, o que é um requisito de fairness.

### Gaps
- O status exato da CCL é contraditório (doc: beta; 05: base released). Não achei anúncio que resolva isso em 2026-12-02.
- Não há números oficiais de altura e tamanho do Single Collider em Consistent Gameplay. O post e a doc não dão dimensões.
- Não achei guia oficial de wall run, mantle ou slide, nem módulo comunitário confiável.
- Não achei doc sobre i-frames com SA. A recomendação acima é inferência.
- Água em parts: não há solução oficial. Não verifiquei como `Sensor.Water` da CCL trata parts.

---

## Feedback por contexto: hits replicados, recompensas e moeda, UI, destruição e ganchos de horror

### Takeaway
Hit feedback em multiplayer tem duas camadas: a **predição local** do atacante (som, flash, hit stop), sem esperar o servidor, e a **confirmação** do servidor por RemoteEvent confiável (dano, morte, números). VFX cosméticos frequentes cabem em `UnreliableRemoteEvent` (URE), com limite de 1.000 bytes, sem ordem e descartados se ninguém estiver ouvindo. Em recompensas, o risco é de **política**, não de técnica:
- Itens aleatórios pagos exigem odds visíveis e checagem de `PolicyService`.
- A Roblox proíbe urgência falsa e linguagem de pressão com menores.
- Desde as contas Roblox Kids/Select, jogos para menores de 16 passam por avaliação.

Debris de destruição deve ser cosmético e local. O debris físico replicado herda os problemas de network ownership.

### Cited Findings

#### Replicação de feedback

- [DOC] A URE é assíncrona, sem ordem e sem garantia, e não faz yield. Serve para efeitos efêmeros e dados contínuos.
  - Ela compartilha com a RemoteEvent o limite de ~**500 req/s por cliente**, por tipo de remote.
  - Payload acima de **1.000 bytes** é descartado.
  - Do cliente para o servidor, o excesso é **descartado**, não atrasado.
  - Sem listener conectado, a mensagem é descartada na hora, sem fila.
  - Não há ordem em relação a RemoteEvents. A doc recomenda timestamp ou número de sequência.
  
  [UnreliableRemoteEvent](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent), [Remote events](https://create.roblox.com/docs/scripting/events/remote)
- [DUMP] `UnreliableRemoteEvent` está presente sem tags de beta ou deprecated.

#### Recompensas, moeda e política

- [DOC] **Itens aleatórios pagos** são itens aleatórios comprados com Robux direta ou indiretamente, por exemplo com moeda do jogo comprada com Robux. As categorias são capsule (roleta, ovo, baú), enhancement (poção de duração aleatória, upgrade com chance), combination e probability modifiers (luck boost, **pity systems**, rate-up). Regras:
  - Mostre todos os resultados e odds numéricas em %, somando exatamente 100%, com regra de arredondamento e aviso.
  - Se houver muitos itens, um pop-up acessível com rótulo textual ("Info", "Details") resolve. **Um ícone (i) sozinho não basta.**
  - Atualize as odds restantes quando um resultado só pode sair uma vez.
  - Itens que melhoram as odds precisam ter o efeito explicado numericamente e as odds atualizadas enquanto estiverem ativos.
  - Recompensas aleatórias **não pagas**, como um baú aberto com uma chave achada, não exigem divulgação.
  
  [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items)
- [DOC] Quando `PolicyService:GetPolicyInfoForPlayerAsync()` retorna `ArePaidRandomItemsRestricted = true`, aplique um destes tratamentos:
  - caminho gratuito;
  - ordem pré-determinada e divulgada;
  - venda direta pelo valor esperado;
  - remover ou esconder;
  - bloquear com mensagem;
  - tirar o usuário da área.
  
  Com `IsPaidItemTradingAllowed = false`, o usuário não pode trocar resultados pagos. [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items), [PolicyService](https://create.roblox.com/docs/reference/engine/classes/PolicyService). [COMUNIDADE/busca] O resultado de busca dá a página com update de 2026-10-15. Uma listagem do DevForum mencionaria um thread "Clarifying Requirements for Paid Random Items" de 2026-10-16, mas **não consegui confirmar nem ler esse thread**.
- [DOC] **Dark patterns proibidos e desencorajados:**
  - Descontos devem ser genuínos (não "sempre em promoção") e justos (sem janelas curtas para pressionar).
  - Sem falsa escassez nem countdown falso ou que reinicia.
  - Usuários nunca devem ser enganados, confundidos ou pressionados.
  - Com menores, evite "GET IT NOW", "LAST CHANCE, ACT NOW" e "BUY BEFORE IT'S GONE!". Prefira "View Item", "See Price" ou "Open Shop".
  
  [Monetization](https://create.roblox.com/docs/production/monetization)
- [DOC] **Contas por idade:** Roblox Kids (5–8: conteúdo Minimal/Mild), Roblox Select (9–15, ou idade autodeclarada ≥9 até a verificação: até Moderate 9+) e Roblox (16+ com idade verificada). Para alcançar menores de 16, o jogo precisa de:
  - criador com idade verificada e 2FA;
  - questionário de conteúdo completo com rating Minimal, Mild ou Moderate (9+);
  - assinatura ou taxa;
  - avaliação: trial com usuários 16+, **100 plays únicos de usuários altamente engajados em 60 dias** e revisão de segurança.
  
  A revisão expressa custa 50.000 Robux, reembolsáveis. Não encontrei a data de lançamento desse sistema no doc. [Kids and Select](https://create.roblox.com/docs/production/publishing/kids-and-select)

#### Ganchos de horror e violência (só o que toca feedback)

- [DOC] No questionário de content ratings, a categoria **Fear** separa scary de horrifying e pede a frequência: not often, often ou very often. A frequência alta tende a subir o rating. Os exemplos citados incluem jumpscares, sustained tension, psychological horror e eerie audio. Violência, sangue e gore exigem intensidade, frequência e realismo. Assets realistas ou excessivos podem ser moderados independentemente do rating. [Content ratings](https://create.roblox.com/docs/production/promotion/content-ratings)
- [DOC] A doc de segurança aponta `PolicyService` como o meio de adaptar anúncios e itens aleatórios pagos por idade e local. Ela pede para evitar, em jogos para menores de 18, ambientes que acontecem sobretudo em espaços privados. [Safety](https://create.roblox.com/docs/safety)

#### Destruição

- [DOC] A rede atribui automaticamente ao cliente próximo as parts soltas. Parts de dono-cliente aceitam física forjada, e o `Touched` delas pode ser forjado. `SetNetworkOwner(nil)` deve ser usado com moderação por causa do jitter. Studio mostra o dono das parts em "Network owners". [Network ownership](https://create.roblox.com/docs/physics/network-ownership)

#### Módulos de comunidade (feedback)

| Módulo | Licença | Último push | Uso | Nota |
|---|---|---|---|---|
| [littensy/ripple](https://github.com/littensy/ripple) | MIT | 2026-07-18, 144★ | Springs e tweens para UI (pop de moeda, contador) | Mantido |
| [fraktality/spr](https://github.com/fraktality/spr) | MIT | 2024-07-31, 151★ | Spring de propriedades em uma linha | Estável, pouco ativo |
| [TeamSwordphin/ShapecastHitbox](https://github.com/TeamSwordphin/ShapecastHitbox) | MIT | 2025-08-12, 22★ | Hitbox de melee por shapecast, sucessor do RaycastHitbox | Adoção ainda pequena |
| [Swordphin/raycastHitboxRbxl](https://github.com/Swordphin/raycastHitboxRbxl) (RaycastHitboxV4) | MIT | 2024-08-03, 69★ | Hitbox de melee por raycast | Legado. Prefira o sucessor ou shapecast próprio |
| Nevermore `soundplayer`, `particles`, `ragdoll` ([repo](https://github.com/Quenty/NevermoreEngine)) | MIT | 2026-12-02 | Som, partículas, ragdoll | Acoplado ao framework |
| FastCast ([docs repo](https://github.com/EtiTheSpirit/FastCastAPIDocs)) | MPL-2.0 (docs) | 2020-09-04 | Projéteis com raycast | **Sem manutenção**. O repositório PartCache original do mesmo autor retornou 404 na API do GitHub |

### Inferences

**Combate: quem toca o quê**
- **Atacante (cliente)**: toca na hora som de swing/disparo, animação, hit stop local, flash e háptica ao detectar o hit localmente. É a predição. Se o servidor rejeitar, não desfaça o efeito cosmético: só não mostre o dano.
- **Servidor**: valida alcance, cooldown, linha de visão e i-frames. Manda um RemoteEvent **confiável** com o resultado (dano, kill, crítico) para atacante e vítima, porque número de dano e morte não podem se perder.
- **Vítima (cliente)**: recebe a confirmação e toca hit react, vinheta, câmera e háptica. Não use previsão local de "fui atingido", porque falso positivo frustra mais que atraso.
- **Observadores**: só cosmético, com efeitos de impacto por URE (posição em `Vector3` + ID do efeito em um `buffer` pequeno). O servidor agrega por frame e envia uma mensagem só. Descarte efeitos fora do alcance visual e mensagens velhas, pelo número de sequência.
- Com SA, efeitos ligados ao estado simulado (atordoamento, knockback) seguem a predição do SA. Os puramente visuais continuam fora da simulação.

**Recompensas e moeda**
- Pickup: toque o som e a partícula no cliente na hora do contato. Para a moeda "voar" até o contador de UI, use `Camera:WorldToViewportPoint` + tween de um `ImageLabel` com spring (ripple/spr) e só então incremente o número. O servidor credita a moeda, e o contador local reconcilia com o valor replicado (Attribute ou ValueObject), sem mostrar um valor que depois "volta".
- Feedback e política: num resultado **pago** aleatório, a apresentação não pode esconder as odds. Animações de "quase ganhou" e brilho de raridade que distorcem a percepção de chance batem no espírito de "never misled, confused, or pressured" [INFERÊNCIA, sem regra explícita sobre near-miss]. Telas pós-recompensa não devem empurrar a compra seguinte com urgência falsa nem countdown que reinicia (regra explícita).
- Para menores (Kids/Select), deixe o feedback de recompensa no gameplay (progresso, coleção) e não no gasto. Integre `PolicyService` antes de exibir qualquer roleta, ovo ou luck boost pago.

**UI**
- Use botões com resposta em ≤1 frame (escala ou cor no `Activated` ou no press da IAS), som curto, e háptica só em gamepad e mobile (05). Respeite o reduzir-movimento do usuário (05) nos tweens de pop e shake de UI.

**Destruição**
- O servidor decide *o que* quebrou e manda uma mensagem compacta (ID + seed + ponto de impacto). Cada cliente gera o debris **local**, com seed determinística, sem replicação e com vida curta: pooling, `CanQuery/CanTouch=false`, limite global de peças por cliente e queda de qualidade com FPS. Debris replicado do servidor exige ownership (automático e explorável, ou do servidor com jitter) e custa banda.
- Se o debris afetar gameplay (cobertura, bloqueio), mantenha só peças grandes e poucas no servidor, ancore-as depois de assentarem e deixe os fragmentos pequenos só no cliente.

**Ganchos de horror**
- Jumpscares frequentes, tensão sustentada e áudio sinistro aumentam o rating de **Fear** e podem tirar o jogo das contas Kids/Select. A frequência de sustos é uma decisão de design com efeito de **distribuição**. Combine flash e estrobo com as regras de flash do 05.

Exemplo mínimo de efeito cosmético por URE com sequência. É original e **não foi executado no Studio**.

```lua
-- Servidor: envia impactos cosméticos agregados (ID do efeito + posição) com número de sequência.
local fx = game:GetService("ReplicatedStorage"):WaitForChild("ImpactFx") :: UnreliableRemoteEvent
local seq, pending = 0, {}

local function queueImpact(effectId: number, pos: Vector3)
	table.insert(pending, { effectId, pos })
end

game:GetService("RunService").Heartbeat:Connect(function()
	if #pending == 0 then
		return
	end
	seq += 1
	fx:FireAllClients(seq, pending) -- manter abaixo de 1.000 bytes: limitar #pending
	pending = {}
end)

-- Cliente: descarta pacotes atrasados ou fora de ordem.
-- local last = 0
-- fx.OnClientEvent:Connect(function(s, list) if s <= last then return end last = s ... end)
```

### Gaps
- Não consegui ler o thread de 2026-10-16 sobre itens aleatórios pagos nem identificar o que mudou na página de 2026-10-15.
- Não encontrei regra explícita da Roblox sobre animações de near-miss ou "teasing" em loot pago. A recomendação acima é inferência.
- Não achei limite numérico oficial de parts físicas, de debris ou de mudanças de ownership por segundo. Não achei guia oficial de destruição. O "destruction" de Roblox (ex.: `BreakJoints`, `Explosion`) não foi revisado aqui.
- Não confirmei a data de lançamento das contas Roblox Kids/Select nem da avaliação de 100 plays.
- Não verifiquei se `UnreliableRemoteEvent` muda de comportamento com SA/NGR (beta).

---

## Checklist de cobertura por contexto

### Takeaway
A cobertura é boa nos pontos com doc oficial e código espelhado: integração com PlayerModule, Shift Lock, Avatar Settings, ApplyImpulse, URE e política de loot. Os pontos fracos são as datas de alguns recursos (CCL, Kids/Select), wall run, mantle e destruição, que não têm fonte oficial, e os módulos comunitários de alta qualidade para lock-on, câmeras fixas e viewmodel.

### Cited Findings
Cada linha remete às fontes das seções acima.

| Contexto | APIs/status | PlayerModule e fork | Mobile e gamepad | Bugs e alternativas | Situação |
|---|---|---|---|---|---|
| First-person | ✔ | ✔ (TransparencyController no 05; CameraOffset) | ◐ (layout de touch inferido) | ◐ (sem módulo de viewmodel confiável) | Parcial |
| Over-the-shoulder | ✔ | ✔ (MouseLockController [ESPELHO]) | ✔ (Shift Lock só com KBM) | ◐ (forçar Shift Lock só por soluções da comunidade) | Bom |
| Lock-on | ✔ (AutoRotate) | ◐ | ◐ | ✘ (sem módulo) | Parcial |
| 2D lateral | ✔ (tutorial, VelocityConstraintMode) | ✔ (ControlModule usa o CFrame da câmera) | ◐ | ◐ | Bom |
| Top-down e isométrica | ✔ (ortográfica Studio beta) | ◐ | ◐ | ◐ (sem data de release da ortográfica) | Parcial |
| Fixa e trilho | ◐ (sem API dedicada) | ✔ (direction hold inferido do espelho) | ◐ | ✘ | Parcial |
| Obby e precisão | ✔ (Consistent Gameplay, 2025-07-21) | n/a | n/a | ◐ (sem dimensões do collider) | Bom |
| Dash e esquiva | ✔ (ApplyImpulse, LinearVelocity, CCL beta?) | n/a | n/a | ◐ (i-frames com SA não documentadas) | Parcial |
| Traversal | ✔ (Truss, 70% WalkSpeed) | n/a | n/a | ✘ (wall run e mantle sem fonte) | Parcial |
| Natação | ◐ (Terrain e SwimController) | n/a | n/a | ✘ (água em parts) | Parcial |
| Horror (movimento) | ◐ (só inferência sobre WalkSpeed) | n/a | n/a | n/a | Fraco |
| Competitivo | ✔ (SA no 05; Consistent Gameplay) | n/a | n/a | ◐ | Bom |
| Hits replicados | ✔ (URE: limites e descarte) | n/a | n/a | ◐ (hitbox modules de baixa adoção) | Bom |
| Recompensas e política | ✔ (loot pago, PolicyService, dark patterns, Kids/Select) | n/a | n/a | ◐ (thread de 2026-10-16 não lido) | Bom |
| UI feedback | ◐ (só módulos e inferência) | n/a | n/a | ✔ (ripple, spr) | Parcial |
| Destruição | ◐ (ownership) | n/a | n/a | ✘ (limites numéricos, PartCache 404) | Fraco |
| Horror (feedback) | ✔ (rating Fear) | n/a | n/a | n/a | Bom |

Legenda: ✔ coberto com fonte; ◐ parcial ou inferido; ✘ lacuna.

### Inferences
- Prioridade para fechar lacunas: (1) status da CCL e das custom abilities; (2) data de liberação da ortográfica; (3) limites de física e debris; (4) i-frames sob SA.
- O que escrevi sobre o PlayerModule depende do espelho de 2026-12-01. Revalide `calculateRawMoveVector` e `MouseLockController` a cada update do Studio.

### Gaps
- Nada aqui foi testado no Studio nem em device real: Luau e números são hipóteses para playtest.
- Não li threads de bugs específicos (por exemplo, LockFirstPerson com acessórios, ou CameraOffset com escala de avatar). Por limite de tempo e chamadas, não houve busca sistemática de bug reports por contexto.
