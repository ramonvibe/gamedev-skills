# Mouse e teclado no Roblox

Leia **só em projetos Roblox**, junto com `references/roblox.md` da skill
`game-controls`, se existir. Fontes: Creator Docs, enum KeyCode, guia do IAS e API dump
conferidos em 04/12/2026 (**✓**); código padrão do PlayerModule em espelho comunitário,
commit `bd07b7fa` (**[espelho]**). **Nada aqui foi executado no Studio.**

## Duas APIs, duas unidades

| API | Unidade | Como converter |
|---|---|---|
| IAS, binding `KeyCode.MouseDelta` | **✓ Velocidade em pixels por segundo** (descrição do enum) | `GetState() × escala × dt` **uma vez** por frame |
| `UserInputService:GetMouseDelta()` | **✓ Deslocamento em pixels no último frame renderizado**, só com o mouse travado por `MouseBehavior` | × graus por pixel, **sem dt** |

- **Conflito na doc:** o texto do guia do IAS diz que `MouseDelta` "reporta pixels" e
  sugere `Scale = 0.01`, mas o código do mesmo guia trata o estado como taxa ("radianos
  por segundo no estado 1") e multiplica por `dt`. O enum descreve velocidade. Siga a
  **velocidade × dt uma vez** e confirme com o teste de FPS abaixo.
- **✓ `GetMouseDelta`** já inclui a sensibilidade escolhida pelo jogador nas
  configurações e `MouseDeltaSensitivity`. Não multiplique de novo por uma
  sensibilidade "do Roblox".
- **✓ `UserInputService.MouseDeltaSensitivity`** escala o delta, mas **não** muda o
  ícone do mouse nem a sensibilidade de câmera escolhida pelo usuário na câmera padrão.
  Não serve para compensar o ADS na câmera padrão; numa câmera própria, aplique a sua
  razão de zoom.
- **✓ `MouseBehavior`**: Default, LockCenter, LockCurrentPosition.

## Teste obrigatório de FPS

O jogador pode limitar o FPS nas configurações. Com a mesma passada física do mouse a
30, 60 e 120 fps, o giro total deve ser o mesmo. Se mudar, há `dt` sobrando (em
`GetMouseDelta`) ou faltando (no IAS).

## Shift Lock e câmera

- **[espelho]** O Shift Lock padrão (`MouseLockController`) só fica disponível com
  `PreferredInput == KeyboardAndMouse`, `DevEnableMouseLock` ligado e o modo
  `MouseLockSwitch` escolhido pelo jogador; o offset padrão é `Vector3.new(1.75, 0, 0)`.
- **✓ `Camera.FieldOfView` é vertical.** Para a tabela de zoom de `mouse.md`, converta
  com o aspect ratio do viewport ou use a regra 0% (razão de tangentes), que não depende
  do eixo.

## Teclado

- **✓ `ClampMagnitudeToOne`** (padrão true) evita W+D mais rápido em bindings
  compostos do IAS. Desligue só para eixos independentes (freecam).
- **✓ KeyCodes seguem a posição física**; **✓ `GetStringForKeyCode`** devolve o rótulo
  do layout do jogador. Use nos prompts.
- SOCD: o IAS não documenta política para teclas opostas. Registre os estados brutos
  de cada tecla e aplique a sua regra uma vez.
- **✓ `PrimaryModifier`** precisa ser pressionado **antes** da tecla principal: avise
  isso no prompt de chords.

## Exemplo: câmera própria com IAS

Espera uma `InputAction` Direction2D `Look` com binding `MouseDelta`, câmera
`Scriptable` e mouse travado (`LockCenter`). Não executado no Studio. A escala
converte px/s em graus por segundo.

```lua
local RunService = game:GetService("RunService")
local look = game:GetService("ReplicatedStorage").Inputs.Camera.Look :: InputAction
local GRAUS_POR_PIXEL = 0.12 -- sensibilidade; exponha em opções
local yaw, pitch = 0, 0

RunService:BindToRenderStep("CameraLook", Enum.RenderPriority.Camera.Value, function(dt)
	local taxa = look:GetState() :: Vector2 -- px/s
	yaw -= taxa.X * GRAUS_POR_PIXEL * dt -- dt uma vez: volta a pixels
	pitch = math.clamp(pitch - taxa.Y * GRAUS_POR_PIXEL * dt, -80, 80)
	workspace.CurrentCamera.CFrame = CFrame.new(workspace.CurrentCamera.CFrame.Position)
		* CFrame.fromOrientation(math.rad(pitch), math.rad(yaw), 0)
end)
```

Confira sinais e escala no Studio antes de expor inversão e sensibilidade. Se um
binding de gamepad usar a mesma ação, ele tem outra unidade (fração do stick): use
`Scale` por binding para igualar as duas em graus por segundo.

## Lacunas

- A conversão interna de `MouseDelta` em px/s (janela de tempo, suavização) não está
  documentada.
- Não há API pública para CPI do mouse; cm/360 só pode ser informado como estimativa
  pedida ao jogador.
