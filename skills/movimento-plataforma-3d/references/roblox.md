# Plataforma 3D e obby no Roblox

Leia **só em projetos Roblox**. Fontes: nota 09 da pesquisa e Creator Docs conferidos em
02/12/2026. As frases com **✓** foram conferidas de novo; o ✓ vale só para a própria
frase. **Nada aqui foi executado no Studio.**

## Pulo igual para todos

- **✓** O preset **Consistent Gameplay** de Avatar Settings dá a todos a mesma altura e a
  mesma caixa de colisão. **✓** A opção **Single Collider** usa uma caixa de tamanho fixo.
- Segundo o anúncio de 21/07/2025: Single Collider cria uma `CollisionPart` invisível;
  scripts que esperam colisão no tronco precisam mudar; **StarterCharacter não é
  afetado**; alguns avatares UGC podem parecer menores que a altura escolhida.
- **✓ `CharacterUseJumpPower` começa em true.** **✓** Com `UseJumpPower = false`, vale
  `JumpHeight`. Para um obby, use altura de pulo e `WalkSpeed` fixas e meça com o
  collider real.
- O custo é a liberdade do avatar, que importa muito no Roblox. A decisão é da pessoa.

## Sombra de pouso

O Roblox não tem uma sombra de pouso pronta. Exemplo original, **não executado no
Studio**:

```lua
--!strict
-- LocalScript em StarterCharacterScripts.
local RunService = game:GetService("RunService")
local MAX_DIST = 60 -- studs; exemplo para teste

local character = script.Parent
local root = character:WaitForChild("HumanoidRootPart") :: BasePart

local marker = Instance.new("Part")
marker.Name = "LandingMarker"
marker.Shape = Enum.PartType.Cylinder -- o eixo do cilindro é X
marker.Size = Vector3.new(0.05, 3, 3)
marker.Anchored = true
marker.CanCollide = false
marker.CanQuery = false
marker.CanTouch = false
marker.CastShadow = false
marker.Color = Color3.new(0, 0, 0)
marker.Parent = workspace.CurrentCamera -- só no cliente

local params = RaycastParams.new()
params.FilterType = Enum.RaycastFilterType.Exclude
params.FilterDescendantsInstances = { character, marker }

local connection = RunService.PreRender:Connect(function()
	local hit = workspace:Raycast(root.Position, Vector3.new(0, -MAX_DIST, 0), params)
	if hit then
		local p = hit.Position + hit.Normal * 0.03
		-- Gira 90° para o eixo X do cilindro apontar ao longo da normal.
		marker.CFrame = CFrame.lookAt(p, p + hit.Normal) * CFrame.Angles(0, math.rad(90), 0)
		marker.Transparency = 0.5
	else
		marker.Transparency = 1
	end
end)

character.AncestryChanged:Connect(function(_, parent)
	if parent == nil then
		connection:Disconnect()
		marker:Destroy()
	end
end)
```

- Teste em rampas, água, plataformas móveis, outros jogadores e chão escuro. Decida se
  a sombra realista do personagem também aparece.
- Para mostrar altitude, mude o tamanho ou a transparência com a distância.

## Câmera e regras

- Confira se algum modo de câmera gira sozinho durante o pulo, inclusive no toque.
- **Checkpoints e kill bricks:** `Touched` de peças controladas pelo cliente serve para
  feedback, mas **o servidor decide o progresso**. O cliente dono da física pode
  falsificar posição e contatos.
- Coyote time e buffer estão em `player-movement`.

## Fontes

[Avatar Settings](https://create.roblox.com/docs/studio/avatar-settings),
[anúncio](https://devforum.roblox.com/t/introducing-avatar-settings-more-control-for-developers-better-expression-for-players/3828640),
[Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid),
[StarterPlayer](https://create.roblox.com/docs/reference/engine/classes/StarterPlayer) e
[network ownership](https://create.roblox.com/docs/physics/network-ownership).
