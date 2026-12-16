# Toque no Roblox

Leia **só em projetos Roblox**, junto com `references/roblox.md` da skill
`game-controls`, se existir. Fontes: Creator Docs, enums e API dump conferidos em
04/12/2026 (**✓**); código padrão do PlayerModule em espelho comunitário, commit
`bd07b7fa` (**[espelho]**); anúncios no fórum (**[fórum]**). **Nada aqui foi executado
no Studio nem em aparelho.**

**Sumário:** stick e pulo padrão · botões próprios · posse do dedo · foco · arrasto e
gestos · tamanho físico · safe area · câmera em primeira pessoa · exemplo · lacunas

## Stick e pulo padrão

- **✓ `StarterPlayer.DevTouchMovementMode`**: UserChoice (padrão: o jogador escolhe),
  DynamicThumbstick, ClickToMove, Scriptable. Thumbstick, DPad e Thumbpad estão
  **deprecated** ("use DynamicThumbstick").
- **✓ DynamicThumbstick** aparece quando o jogador toca a **parte de baixo** da tela; o
  pulo é um botão separado.
- **[espelho]** O modo padrão do jogador cai em DynamicThumbstick. Pulo é tratado pelo
  `TouchJump`; com a Character Controller Library ativa, um controlador de habilidades
  de toque entra no lugar (atrás de flag).
- **[fórum, 30/04/2026]** O layout padrão do stick e do pulo mudou (cerca de 60 px das
  laterais). Não copie esse número como layout fixo; revise sobreposições com a sua UI.
- **Scriptable** desliga o movimento padrão: o stick passa a ser todo seu.

## Botões próprios

- **✓ `InputBinding.UIButton`** liga um `GuiButton` a uma ação Bool do IAS. O mesmo
  `Pressed`/`Released` serve a teclado, gamepad e toque.
- **✓ `GuiObject.InputSink`** padrão Activate em botões: o press e o release que ativam
  o botão não passam para o mundo, mas outros inputs passam.
- **✓ `gameProcessedEvent = true`** no início do toque indica que a UI tratou: não
  inicie ação do jogo. Ainda escute o fim de ações já iniciadas.

## Posse do dedo

- **✓** Em `TouchStarted`, `TouchMoved` e `TouchEnded`, o `InputObject` é **o mesmo
  objeto durante toda a vida do toque**; comparar os objetos identifica o dedo. Use-o
  como chave do dono.

## Foco

- **✓ Eventos de toque só disparam com a janela em foco.** Se o app for para segundo
  plano com o dedo na tela, o `TouchEnded` pode não chegar. Em
  `UserInputService.WindowFocusReleased`, cancele todos os donos (sem disparar ações).

## Arrasto e gestos

- **✓ `KeyCode.TouchDelta` no IAS é velocidade em px/s**: multiplique por `dt` uma vez
  para voltar a pixels. Em `TouchMoved`, **✓** `InputObject.Delta`
  (Vector3) é a mudança entre movimentos: deslocamento, sem `dt`.
- **✓** UIS tem TouchTap, TouchTapInWorld, TouchLongPress, TouchPan, TouchPinch,
  TouchRotate e TouchSwipe. A velocidade do pan e do pinch vem em px/s. A doc **não**
  publica limiares (slop, tempo do long press): se o gesto decide gameplay, faça o seu
  reconhecedor com `TouchStarted/Moved/Ended`.

## Tamanho físico

- **✓ `GuiService.ViewportDisplaySize`** só diz Small, Medium ou Large.
  `ViewportSizeInMM` existe no dump, mas é restrito a scripts internos
  (RobloxScriptSecurity). **Não há API pública de milímetros ou DPI.**
- Consequência: escolha tamanhos por classe de tela (Small/Medium/Large) e valide com
  régua em aparelhos pequenos e grandes. Ofereça escala ajustável. Não dimensione pela
  largura da tela.

## Safe area

- **✓ `ScreenGui.ScreenInsets`** padrão `CoreUISafeInsets` (evita notch e a UI do
  Roblox). Também existem None, DeviceSafeInsets e TopbarSafeInsets.
- **✓ `GuiService:GetInsetArea`** devolve a região de um tipo de inset.

## Câmera em primeira pessoa

Em `LockFirstPerson`, o arrasto de câmera divide a tela com o stick. Tiro e mira ficam
fora da zona de câmera, ou o botão de tiro também arrasta a mira. Shift Lock não existe
no toque ([espelho]): mira de ombro é lógica sua.

## Exemplo: zona de câmera com posse por dedo

Não executado no Studio. Gira yaw e pitch por arrasto na metade direita, sem `dt`
(`Delta` é deslocamento). Sensibilidade em graus por pixel, porque não há mm.

```lua
local UserInputService = game:GetService("UserInputService")
local GRAUS_POR_PX = 0.25 -- ajuste por classe de tela
local donoCamera: InputObject? = nil
local yaw, pitch = 0, 0

UserInputService.TouchStarted:Connect(function(toque, processado)
	if processado or donoCamera then return end
	local tela = workspace.CurrentCamera.ViewportSize
	if toque.Position.X > tela.X * 0.5 then
		donoCamera = toque
	end
end)

UserInputService.TouchMoved:Connect(function(toque)
	if toque ~= donoCamera then return end -- outro dedo não mexe na câmera
	yaw -= toque.Delta.X * GRAUS_POR_PX
	pitch = math.clamp(pitch - toque.Delta.Y * GRAUS_POR_PX, -80, 80)
end)

UserInputService.TouchEnded:Connect(function(toque)
	if toque == donoCamera then donoCamera = nil end
end)

UserInputService.WindowFocusReleased:Connect(function()
	donoCamera = nil -- cancela sem ação
end)
```

Aplique `yaw` e `pitch` na sua câmera em `RenderPriority.Camera`. Sem slop, o primeiro
movimento já gira: se o mesmo lado tiver botões de tap, deixe o botão consumir o toque
(`processado`) ou adicione um slop.

## Lacunas

- Limiares dos gestos do UIS.
- Comportamento do `TouchEnded` quando o app volta do segundo plano.
- Tamanho físico de cada classe de `ViewportDisplaySize`.
