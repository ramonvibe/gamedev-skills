# Câmera fixa e em trilho no Roblox

Leia **só em projetos Roblox**, junto com `references/roblox.md` da skill `camera-base`,
se existir. Fontes: Creator Docs, API dump e um espelho comunitário do código padrão do
PlayerModule (commit `bd07b7fa`, 01/12/2026), conferidos em 04/12/2026. **✓** marca
frases conferidas na documentação ou no dump; **[espelho]** marca leituras do código
interno, que pode mudar sem aviso. **Nada aqui foi executado no Studio.**

## Movimento segue a câmera

- **[espelho]** O ControlModule padrão converte o input em direção de mundo pelo
  `CFrame` **atual** da câmera. Se a câmera muda, a direção muda junto.
- **[espelho]** O código está em transição: `ControlModule:Enable()` e `Disable()` avisam
  que serão removidos, e a alternativa citada no próprio aviso é
  `require("@rbx/PlayerModule").ControlModule.Enabled`. A troca depende de uma flag cujo
  valor não é público. **Confira a documentação atual antes de escolher como desligar o
  movimento padrão.**

Em câmeras fixas, isso faz o personagem **inverter** no corte.

## Zonas

- Marque volumes com `CollectionService` e teste o personagem contra eles, por
  `WorldRoot:GetPartBoundsInBox` ou por um teste de ponto próprio.
- Use `CameraType = Scriptable`, com corte seco ou transição curta. **✓** Em Scriptable,
  atualize também `Focus`.
- Dê histerese às zonas: margem maior para sair que para entrar.

## Direção mantida

Exemplo original, **não executado no Studio**. Supõe o movimento padrão desligado e um
`moveInput: Vector2` lido por você, por exemplo de uma `InputAction`.

```lua
--!strict
local Players = game:GetService("Players")
local RunService = game:GetService("RunService")

local NEUTRAL = 0.2
local REAIM_DEG = 60 -- troca a referência se o input girar mais que isso
local camera = workspace.CurrentCamera
local moveInput = Vector2.zero -- atualizado pelo seu código de input
local refYaw: CFrame? = nil
local lastDir: Vector2? = nil

local function yawOf(cf: CFrame): CFrame
	local look = cf.LookVector * Vector3.new(1, 0, 1)
	if look.Magnitude < 1e-3 then
		return CFrame.identity
	end
	return CFrame.lookAt(Vector3.zero, look.Unit)
end

RunService:BindToRenderStep("DirectionHold", Enum.RenderPriority.Input.Value + 1, function()
	local character = Players.LocalPlayer.Character
	local humanoid = character and character:FindFirstChildOfClass("Humanoid")
	if not humanoid then
		return
	end
	local v = moveInput
	if v.Magnitude < NEUTRAL then
		refYaw, lastDir = nil, nil
		humanoid:Move(Vector3.zero, false)
		return
	end
	local dir = v.Unit
	if lastDir and math.deg(math.acos(math.clamp(dir:Dot(lastDir), -1, 1))) > REAIM_DEG then
		refYaw = nil
	end
	if refYaw == nil then
		refYaw = yawOf(camera.CFrame)
		lastDir = dir -- direção no momento em que a referência foi adotada
	end
	local ref = refYaw :: CFrame
	humanoid:Move(ref:VectorToWorldSpace(Vector3.new(v.X, 0, -v.Y)), false)
end)
```

- `lastDir` guarda a direção do momento em que a referência foi adotada. Assim, um giro
  lento e longo também troca a referência quando passa do limite.
- Teste: corredor com corte no meio, várias zonas seguidas e gamepad, teclado e toque.
- **Toque:** arrastar para girar a câmera não faz nada em câmera fixa. Use a área para
  outra coisa ou esconda essa expectativa.

## Fontes

[Camera](https://create.roblox.com/docs/workspace/camera),
[Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) e
[ControlModule no espelho](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/bd07b7fa/scripts/PlayerScripts/StarterPlayer/PlayerModule/ControlModule/init.lua).
