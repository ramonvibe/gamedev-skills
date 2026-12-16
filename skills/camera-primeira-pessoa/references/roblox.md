# Primeira pessoa no Roblox

Leia **só em projetos Roblox**, junto com `references/roblox.md` da skill `camera-base`,
se existir. Fontes: Creator Docs, API dump e um espelho comunitário do código padrão do
PlayerModule (commit `bd07b7fa`, 01/12/2026), conferidos em 04/12/2026. **✓** marca
frases conferidas na documentação ou no dump; **[espelho]** marca leituras do código
interno, que pode mudar sem aviso. **Nada aqui foi executado no Studio.**

## Base

- **✓ `CameraMode = LockFirstPerson`** prende a câmera em primeira pessoa e esconde o
  personagem para o próprio jogador, **exceto Tools equipadas**.
- **✓** Com `AutoRotate` ligado e `RotationType` CameraRelative, o personagem gira para
  a direção da câmera em primeira pessoa.
- **✓ `FieldOfView` é vertical.** Não há FOV separado para o viewmodel; compense com
  escala e distância do modelo.

## Head bob e camadas

- **✓ `Humanoid.CameraOffset`** é relativo ao HumanoidRootPart. **✓** O exemplo oficial
  "Walking-Camera-Bobble-Effect" faz o bob por essa propriedade, sem disputar a câmera
  com o CameraModule.
- Zere o offset fora do chão, em VR e quando o jogador pedir menos movimento.
- Como o offset segue o yaw do corpo, o bob lateral acompanha o personagem, não a câmera.

## Viewmodel

- Use um modelo **só no cliente**, posicionado em `camera.CFrame * offset` **depois** do
  bob e do recoil, com `BindToRenderStep` em `Enum.RenderPriority.Camera.Value + 1`.
- Outros jogadores veem o corpo real com animações de terceira pessoa. **Separe as duas
  camadas.**
- Se mostrar os braços reais, escreva `LocalTransparencyModifier` depois do controlador
  padrão de transparência. A ordem exata não foi confirmada; teste.

## Mira e FOV

- Faça o zoom de mira interpolando `FieldOfView` com `dt`, sem mudar o FOV base do
  jogador.
- **✓ `UserInputService.MouseDeltaSensitivity`** muda o `GetMouseDelta`, mas **não** a
  sensibilidade de câmera escolhida pelo jogador. Para mira mais lenta ao dar zoom, use o
  seu próprio controle de olhar e escale o delta por `FOV_mira / FOV_base`.
- **Toque:** em primeira pessoa, arrastar para olhar divide a tela com o thumbstick.
  Deixe os botões de tiro e mira fora da área de olhar.
- Não há aim assist nativo documentado para gamepad.

## Não confirmado

- Se a câmera padrão usa `MouseDeltaSensitivity`.
- Como `CameraOffset` interage com avatares muito pequenos.
- Não há módulo de viewmodel com boa adoção e manutenção.

## Fontes

[Camera](https://create.roblox.com/docs/workspace/camera),
[Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid) e
[UserInputService](https://create.roblox.com/docs/reference/engine/classes/UserInputService).
