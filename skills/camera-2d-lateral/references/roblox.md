# Câmera lateral no Roblox

Leia **só em projetos Roblox**, junto com `references/roblox.md` da skill `camera-base`,
se existir. Fontes: Creator Docs, API dump e um espelho comunitário do código padrão do
PlayerModule (commit `bd07b7fa`, 01/12/2026), conferidos em 04/12/2026. **✓** marca
frases conferidas na documentação ou no dump; **[espelho]** marca leituras do código
interno, que pode mudar sem aviso. **Nada aqui foi executado no Studio.**

## Câmera

- **✓** O tutorial oficial de câmera lateral **não usa Scriptable**. Ele mantém a câmera
  padrão e sobrescreve `camera.CFrame` a cada frame com `BindToRenderStep` em
  `Enum.RenderPriority.Camera.Value + 1`, a uma profundidade fixa de 24 studs no
  exemplo, olhando para o personagem 2 studs acima.
- **✓ A projeção ortográfica é beta do Studio, e jogos publicados ainda não podem
  usá-la.** Para publicar, use perspectiva com FOV baixo e mais distância.
- O tutorial **não prende o personagem a um plano.**

## Movimento segue a câmera

- **[espelho]** O ControlModule padrão converte o input em direção de mundo pelo
  `CFrame` **atual** da câmera. Se a câmera muda, a direção muda junto.
- **[espelho]** O código está em transição: `ControlModule:Enable()` e `Disable()` avisam
  que serão removidos, e a alternativa citada no próprio aviso é
  `require("@rbx/PlayerModule").ControlModule.Enabled`. A troca depende de uma flag cujo
  valor não é público. **Confira a documentação atual antes de escolher como desligar o
  movimento padrão.**

## Preso ao plano

- Em vista lateral, W e S apontam "para dentro" da tela e geram movimento em Z.
- **Opção 1:** desligue o movimento padrão e chame
  `Humanoid:Move(Vector3.new(x, 0, 0), false)` com o input lido por você.
- **Opção 2:** corrija o Z com `LinearVelocity` em modo `Line` ou `Plane` (**✓** o enum
  `VelocityConstraintMode` tem Line, Plane e Vector), ou zere o Z no dono da física.
- **A física continua 3D:** prenda também NPCs e projéteis ao plano.

## Pixel e limites

- Arredonde só a posição final da câmera em studs por pixel, se o estilo pedir. A
  pesquisa não achou uma solução oficial de pixel perfect.
- Limites de fase podem ser partes com tag, lidas no cliente.

## Fontes

[Tutorial de câmera](https://create.roblox.com/docs/tutorials/use-case-tutorials/input-and-camera/control-the-users-camera),
[Camera](https://create.roblox.com/docs/workspace/camera) e
[LinearVelocity](https://create.roblox.com/docs/reference/engine/classes/LinearVelocity).
