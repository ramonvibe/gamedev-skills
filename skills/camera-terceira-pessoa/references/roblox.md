# Terceira pessoa e ombro no Roblox

Leia **só em projetos Roblox**, junto com `references/roblox.md` da skill `camera-base`,
se existir. Fontes: Creator Docs, API dump e um espelho comunitário do código padrão do
PlayerModule (commit `bd07b7fa`, 01/12/2026), conferidos em 04/12/2026. **✓** marca
frases conferidas na documentação ou no dump; **[espelho]** marca leituras do código
interno, que pode mudar sem aviso. **Nada aqui foi executado no Studio.**

## Câmera padrão

- **✓** A câmera padrão já faz terceira pessoa e pode ir para a primeira. **✓** Para
  ombro, isométrica e mira com luneta, a documentação sugere ajustar propriedades ou
  **substituir a câmera**.
- Prefira um ajuste em `Enum.RenderPriority.Camera.Value + 1` a copiar e alterar o
  PlayerModule. Faça isso só se precisar mudar a entrada de câmera.

## Shift Lock e ombro

- **[espelho]** O Shift Lock nativo só fica disponível com `PreferredInput`
  KeyboardAndMouse, `DevEnableMouseLock` ligado, o modo escolhido pelo jogador, sem
  ClickToMove e sem movimento Scriptable. **Toque e gamepad não têm Shift Lock nativo.**
- **[espelho]** O deslocamento padrão é `Vector3.new(1.75, 0, 0)`.
- **Ombro com mouse:** `CameraOffset` lateral + `MouseBehavior = LockCenter` +
  `AutoRotate = false` + yaw do HumanoidRootPart alinhado à câmera, por
  `AlignOrientation` ou `CFrame` no cliente. Segundo relatos, só `LockCenter` não gira
  o personagem.
- **Toque e gamepad:** faça a mesma lógica sem depender do Shift Lock. Ligue o ombro pelo
  **estado**, como mirando ou em combate, não pelo dispositivo.
- **Troca de ombro e paredes:** `CameraOffset` entra antes da colisão padrão. Perto da
  parede, o ombro pode empurrar a câmera para dentro do muro. Para trocar de ombro e
  colidir bem, use uma câmera `Scriptable` própria.

## Rotação do personagem

- **✓ `Humanoid.AutoRotate`** começa ligado e gira o personagem para onde ele anda. Com
  `false`, ele só gira se algo girar o HumanoidRootPart.

## Não confirmado

- Não há API oficial para forçar o Shift Lock.
- Não há data de obsolescência para `DevEnableMouseLock`.

## Fontes

[Camera](https://create.roblox.com/docs/workspace/camera),
[Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) e
[MouseLockController no espelho](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/bd07b7fa/scripts/PlayerScripts/StarterPlayer/PlayerModule/CameraModule/MouseLockController.lua).
