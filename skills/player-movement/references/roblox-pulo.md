# Exemplos de pulo no Roblox

Leia **só em projetos Roblox**, para programar gravidade, altura variável, coyote time
ou buffer. Antes, confirme `Workspace.AuthorityMode` e o controller usado.

**Nenhum exemplo foi executado no Studio, e os tipos não foram verificados.** Os
números são exemplos para teste, não recomendações do Roblox. As APIs foram conferidas
na documentação e no dump 0.748 em 01/12/2026. "SA" significa Server Authority.

**Sumário:** gravidade e altura variável · coyote e buffer · coyote e buffer em SA

## Gravidade e altura variável

**Cliente, só com física controlada pelo cliente e fora do SA. Não executado no Studio.**
Coloque o LocalScript em `StarterCharacterScripts`. Ele precisa da ação Bool
`ReplicatedStorage.Inputs.Gameplay.Jump`, com os mesmos botões do pulo padrão e em um
contexto sem Sink. O cliente controla o resultado: isto **não é uma proteção contra
trapaça**.

```lua
--!strict
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

-- Exemplos: ajuste e meça altura, tempo e alcance.
local RISE, FALL, HANG = 1.0, 1.25, 0.7 -- multiplicadores da gravidade
local HANG_SPEED = 8 -- studs/s, dos dois lados do ápice
local MIN_HOLD = 0.06 -- segundos
local RELEASE_CUT = 0.5 -- 1 desliga o corte

local character = script.Parent
local humanoid = character:WaitForChild("Humanoid") :: Humanoid
local root = character:WaitForChild("HumanoidRootPart") :: BasePart
local jump = ReplicatedStorage:WaitForChild("Inputs"):WaitForChild("Gameplay")
	:WaitForChild("Jump") :: InputAction

local attachment = Instance.new("Attachment")
attachment.Name = "JumpGravityAttachment"
attachment.Parent = root

local force = Instance.new("VectorForce")
force.Name = "JumpGravity"
force.Attachment0 = attachment
force.RelativeTo = Enum.ActuatorRelativeTo.World
force.ApplyAtCenterOfMass = true
force.Force = Vector3.zero
force.Parent = root

local pressedAt = -math.huge
local jumpedAt = -math.huge
local canCut = false

jump.Pressed:Connect(function()
	pressedAt = os.clock()
end)

humanoid.StateChanged:Connect(function(_, new)
	if new == Enum.HumanoidStateType.Jumping then
		jumpedAt = os.clock()
		-- Só corta um pulo feito pela ação, e não pelo botão padrão de toque ou auto-jump.
		canCut = jump:GetState() == true or jumpedAt - pressedAt <= 0.2
	elseif new ~= Enum.HumanoidStateType.Freefall then
		canCut = false
	end
end)

RunService.PreSimulation:Connect(function()
	local state = humanoid:GetState()
	local airborne = state == Enum.HumanoidStateType.Jumping
		or state == Enum.HumanoidStateType.Freefall
	local velocity = root.AssemblyLinearVelocity
	local multiplier = 1

	if airborne then
		if math.abs(velocity.Y) < HANG_SPEED and jump:GetState() == true then
			multiplier = HANG
		elseif velocity.Y > 0 then
			multiplier = RISE
		else
			multiplier = FALL
		end
		if canCut and velocity.Y <= 0 then
			canCut = false
		elseif canCut and jump:GetState() ~= true
			and os.clock() - jumpedAt >= MIN_HOLD then
			canCut = false -- corta uma única vez
			root.AssemblyLinearVelocity =
				Vector3.new(velocity.X, velocity.Y * RELEASE_CUT, velocity.Z)
		end
	end

	force.Force = Vector3.yAxis * root.AssemblyMass
		* workspace.Gravity * (1 - multiplier)
end)
```

- Um valor de `0.2` s liga o toque ao pulo. Se o buffer for maior, use uma janela maior
  ou, de preferência, o **ID do pedido**.
- **Corte e hang só funcionam com a ação.** O botão padrão de toque e o auto-jump não
  têm corte **nem hang**. Com `HANG` menor que 1, esse pulo fica **mais baixo e curto**
  que o pulo segurado no teclado ou gamepad, e uma fase pode ficar impossível no toque.
  Antes de publicar, ligue **todos os dispositivos à mesma ação**, com um botão de toque
  próprio, e meça a altura em cada um. Até lá, desligue os dois: `HANG_SPEED = 0` e
  `RELEASE_CUT = 1`.
- `Freefall` também inclui quedas e knockback. Decida se a gravidade maior e o hang
  valem neles: segurar o botão ao cair de uma borda também ativa o hang.
- Ao lançar o personagem, faça `canCut = false`. Senão, soltar o botão pode cortar o
  lançamento.
- O hang muda altura e tempo. Meça o ápice, a subida, a descida e todos os vãos.
- Não some este código a outro sistema de gravidade ou corte. Teste água, escada, seat,
  dash, respawn, plataformas, mudança de massa e trocas de network owner.
- **Não use este código em SA.** `VectorForce.Force` e `AssemblyLinearVelocity` têm
  *Simulation Access*, mas os eventos e `os.clock()` usados aqui não servem para a
  simulação. Nela, guarde o estado em atributos e use `time()`.

## Coyote e buffer

**Cliente, só com física controlada pelo cliente e fora do SA. Não executado no Studio.**
Use o mesmo local e a mesma ação do exemplo anterior. O pulo padrão continua cuidando do
chão e do botão segurado. Este script cuida do **coyote** e do **toque solto antes do
pouso**.

```lua
--!strict
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

-- Exemplos em segundos e studs/s: ajuste para o movimento.
local COYOTE, BUFFER, REARM = 0.10, 0.12, 0.10
local MAX_RISE = 10

local character = script.Parent
local humanoid = character:WaitForChild("Humanoid") :: Humanoid
local root = character:WaitForChild("HumanoidRootPart") :: BasePart
local jump = ReplicatedStorage:WaitForChild("Inputs"):WaitForChild("Gameplay")
	:WaitForChild("Jump") :: InputAction

local supportedAt = -math.huge
local pressedAt = -math.huge
local jumpedAt = -math.huge

local function consumeJump(now: number)
	jumpedAt = now
	supportedAt = -math.huge
	pressedAt = -math.huge
end

jump.Pressed:Connect(function()
	pressedAt = os.clock()
end)

humanoid.StateChanged:Connect(function(_, new)
	if new == Enum.HumanoidStateType.Jumping then
		consumeJump(os.clock())
	elseif new == Enum.HumanoidStateType.Dead
		or new == Enum.HumanoidStateType.Seated then
		supportedAt, pressedAt = -math.huge, -math.huge
	end
end)

RunService.PreSimulation:Connect(function()
	local now = os.clock()
	local state = humanoid:GetState()
	local supported = (state == Enum.HumanoidStateType.Running
		or state == Enum.HumanoidStateType.Landed)
		and humanoid.FloorMaterial ~= Enum.Material.Air
		and now - jumpedAt >= REARM -- o chão não volta na decolagem
	local airborne = state == Enum.HumanoidStateType.Freefall
	local rising = root.AssemblyLinearVelocity.Y > MAX_RISE

	if supported then
		supportedAt = now
	elseif airborne and rising and now - supportedAt <= COYOTE then
		consumeJump(now) -- saiu do chão subindo: um pulo pode não ter sido visto
	end

	local buffered = now - pressedAt <= BUFFER
	local coyote = airborne and not rising and now - supportedAt <= COYOTE
	local releasedBuffer = supported and jump:GetState() ~= true

	if buffered and (coyote or releasedBuffer)
		and humanoid:GetStateEnabled(Enum.HumanoidStateType.Jumping) then
		consumeJump(now) -- gasta antes de pular; o evento pode chegar depois
		humanoid:ChangeState(Enum.HumanoidStateType.Jumping)
	end
end)
```

- **Por que `MAX_RISE`?** `Jumping` dura pouco, e o script pode não ver um pulo padrão.
  Se o personagem sair do chão subindo rápido, o exemplo supõe que houve um pulo e gasta
  **o pedido e o direito**. Só bloquear o coyote durante a subida não basta: um teto
  baixo zera a velocidade dentro da janela. Em um modelo simples a 60 Hz, com tetos de
  0,5 a 2 studs, só bloquear a subida deu um segundo pulo; esta versão não deu. O modelo
  lê a velocidade antes da batida. **No Studio, teste também uma batida no mesmo passo.**
- **Limites de `MAX_RISE`:** 10 fica abaixo dos cerca de 34 studs/s que sobram 0,10 s
  depois do pulo padrão (7,2 studs, gravidade padrão). Outro impulso ou gravidade muda
  essa conta. A velocidade é medida **no mundo**: uma rampa, um lançador ou uma
  plataforma que sobe pode tirar o coyote e o buffer. Em uma plataforma que desce
  rápido, um pulo não visto pode ficar abaixo do limite. Se o jogo tiver plataformas
  assim, use uma única lógica para todos os pulos.
- **`MAX_RISE` não protege o buffer solto (`releasedBuffer`).** Só o consumo e o `REARM`
  fazem isso. Um toque muito curto no chão pode acionar o pulo padrão e este script no
  mesmo passo. Confirme que sai um só pulo, com a altura normal.
- O horário vale a partir da chegada do evento, não do toque físico. O coyote também
  depende da frequência do `PreSimulation`.
- O botão padrão de toque não dispara a sua ação. Para incluí-lo, crie um botão ligado à
  ação e confirme que ele não gera um segundo pulo.
- Remova o direito em teleporte, knockback, queda voluntária e outros estados do jogo.
- **Não foi confirmado** como `ChangeState(Jumping)` altera `vy` durante uma queda, nem a
  ordem com um pulo padrão no mesmo passo. Compare a altura dos dois pulos. Teste toque,
  hold, queda, dois toques, bordas, rampas, pouco apoio, FPS baixo, queda rápida,
  latência, água, escada, seat, morte, respawn e plataformas. Se o resultado mudar,
  use uma única lógica para todos os pulos.

## Coyote e buffer em SA

**Servidor e cliente, só em `AuthorityMode.Server`. Não executado no Studio.** O módulo
usa apenas membros com *Simulation Access* dentro do callback. Siga o exemplo oficial e
coloque uma cópia de `Inputs` em cada Player. Depois, passe a ação **dentro desse
Player**:

```lua
--!strict
-- ModuleScript em ReplicatedStorage
local RunService = game:GetService("RunService")

-- Exemplos em segundos e studs/s: use os mesmos dos dois lados.
local COYOTE, BUFFER, REARM = 0.10, 0.12, 0.10
local MAX_RISE = 10
local NONE = -1000 -- muito antes de time() começar

local JumpAssist = {}

local function readTime(root: BasePart, name: string): number
	local value = root:GetAttribute(name)
	return if type(value) == "number" then value else NONE
end

function JumpAssist.bind(
	humanoid: Humanoid, root: BasePart, jump: InputAction
): RBXScriptConnection
	return RunService:BindToSimulation(function(_dt: number)
		local now = time()
		local state = humanoid:GetState()
		local held = jump:GetState() == true
		local supportedAt = readTime(root, "JA_SupportedAt")
		local pressedAt = readTime(root, "JA_PressedAt")
		local jumpedAt = readTime(root, "JA_JumpedAt")

		-- Na primeira leitura, o valor é nil: um botão já segurado não é um toque novo.
		if held and root:GetAttribute("JA_Held") == false then
			pressedAt = now
		end
		if state == Enum.HumanoidStateType.Jumping then
			jumpedAt, supportedAt, pressedAt = now, NONE, NONE
		elseif state == Enum.HumanoidStateType.Dead
			or state == Enum.HumanoidStateType.Seated then
			supportedAt, pressedAt = NONE, NONE
		end

		local supported = (state == Enum.HumanoidStateType.Running
			or state == Enum.HumanoidStateType.Landed)
			and humanoid.FloorMaterial ~= Enum.Material.Air
			and now - jumpedAt >= REARM
		local airborne = state == Enum.HumanoidStateType.Freefall
		local rising = root.AssemblyLinearVelocity.Y > MAX_RISE
		if supported then
			supportedAt = now
		elseif airborne and rising and now - supportedAt <= COYOTE then
			-- Saiu do chão subindo: um pulo pode não ter sido visto.
			jumpedAt, supportedAt, pressedAt = now, NONE, NONE
		end

		local coyote = airborne and not rising and now - supportedAt <= COYOTE
		local shouldJump = now - pressedAt <= BUFFER
			and (coyote or (supported and not held))
			and humanoid:GetStateEnabled(Enum.HumanoidStateType.Jumping)

		if shouldJump then
			jumpedAt, supportedAt, pressedAt = now, NONE, NONE
		end
		root:SetAttribute("JA_Held", held)
		root:SetAttribute("JA_SupportedAt", supportedAt)
		root:SetAttribute("JA_PressedAt", pressedAt)
		root:SetAttribute("JA_JumpedAt", jumpedAt)
		if shouldJump then
			humanoid:ChangeState(Enum.HumanoidStateType.Jumping)
		end
	end, Enum.StepFrequency.Hz60)
end

return JumpAssist
```

1. Faça as chamadas **fora** de outro callback da simulação. O servidor chama `bind` para
   cada personagem. O cliente chama **só para o personagem local**, porque não recebe os
   inputs dos outros.
2. Espere a cópia dos inputs e as partes do personagem. Guarde a conexão e chame
   `Disconnect()` quando o personagem sair, nos dois lados. Evite ligar duas vezes o
   mesmo personagem.
3. O servidor precisa validar as regras próprias do jogo. **Não use
   `Humanoid.Health` no callback:** ele não tem acesso indicado. Use estados ou atributos
   próprios da simulação.
4. Reserve quatro vagas entre os primeiros 64 atributos e confira de novo se a ordem
   mudar. **Não crie `JA_Held` antes da primeira leitura.** Com `false`, um botão já
   segurado viraria um toque novo.
5. O callback lê o botão **uma vez por passo**. Um toque que começa e termina entre duas
   leituras pode não ser visto. Teste toques muito curtos. Não use `Pressed` na
   simulação para tentar corrigir isso.
6. Nesta versão, o controle padrão cuida do pulo comum. Confirme se ele e o módulo usam
   a mesma ação e não pulam duas vezes. Teste também os limites de *Simulation Access*
   na versão do projeto. Os limites de `MAX_RISE` e do buffer solto, explicados acima,
   também valem aqui.

Teste primeiro com ping baixo. Depois, adicione latência, jitter e perda. Confirme que a
resimulação não gera outro pulo e que cliente e servidor aceitam os mesmos toques.
