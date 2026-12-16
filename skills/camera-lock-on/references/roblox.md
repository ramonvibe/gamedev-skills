# Lock-on no Roblox

Leia **só em projetos Roblox**, junto com `references/roblox.md` da skill `camera-base`,
se existir. Fontes: Creator Docs, API dump e um espelho comunitário do código padrão do
PlayerModule (commit `bd07b7fa`, 01/12/2026), conferidos em 04/12/2026. **✓** marca
frases conferidas na documentação ou no dump; **[espelho]** marca leituras do código
interno, que pode mudar sem aviso. **Nada aqui foi executado no Studio.**

Não há API de lock-on nem módulo comunitário com boa adoção. Tudo abaixo é desenho
próprio.

## Montagem

- **✓** Enquanto houver alvo, use `Humanoid.AutoRotate = false` e gire o
  HumanoidRootPart só no yaw, com taxa limitada, por `AlignOrientation` no cliente dono.
- Posicione a câmera atrás do jogador, mirando um ponto entre jogador e alvo, com uma
  câmera `Scriptable` ou um ajuste em `Enum.RenderPriority.Camera.Value + 1`.
- Como o movimento padrão segue a câmera, "frente" passa a ser a direção do alvo, e o
  strafe em círculo sai de graça. Confira com alvo colado.
- Ao soltar, volte `AutoRotate = true` e zere a velocidade guardada da suavização.

## Movimento segue a câmera

- **[espelho]** O ControlModule padrão converte o input em direção de mundo pelo
  `CFrame` **atual** da câmera. Se a câmera muda, a direção muda junto.
- **[espelho]** O código está em transição: `ControlModule:Enable()` e `Disable()` avisam
  que serão removidos, e a alternativa citada no próprio aviso é
  `require("@rbx/PlayerModule").ControlModule.Enabled`. A troca depende de uma flag cujo
  valor não é público. **Confira a documentação atual antes de escolher como desligar o
  movimento padrão.**

## Rede

- O alvo é escolhido no cliente para responder na hora, mas **dano e acerto são do
  servidor**. Valide alcance e linha de visão.
- Em chefes grandes, marque pontos de mira com `Attachment` em partes do modelo.

## Fontes

[Humanoid](https://create.roblox.com/docs/reference/engine/classes/Humanoid),
[AlignOrientation](https://create.roblox.com/docs/reference/engine/classes/AlignOrientation)
e [ControlModule no espelho](https://github.com/MaximumADHD/Roblox-Client-Tracker/blob/bd07b7fa/scripts/PlayerScripts/StarterPlayer/PlayerModule/ControlModule/init.lua).
