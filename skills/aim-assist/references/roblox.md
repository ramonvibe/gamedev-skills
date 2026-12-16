# Aim assist no Roblox

Leia **só em projetos Roblox**, junto com `references/roblox.md` das skills
`game-controls` e `controles-gamepad`, se existirem. Fontes: Creator Docs e API dump
conferidos em 04/12/2026 (**✓**). **Nada aqui foi executado no Studio.**

## O que existe

- Não encontrei aim assist nem lock-on de mira prontos e documentados na câmera padrão.
  A ajuda é sua.
- **✓ `UserInputService.PreferredInput`** (KeyboardAndMouse, Gamepad, Touch,
  MicroGamepad) permite escolher a força por dispositivo. Ele muda durante a sessão:
  recalcule a força quando mudar e registre o valor usado em cada disparo.

## Onde aplicar

- **No cliente**, sobre o input da câmera: multiplique a velocidade do `Look`
  (`GetState()`) pelo fator de fricção **antes** de aplicar à câmera. Não mexa em
  `InputBinding.Scale` a cada frame.
- **Mira pela câmera estável:** calcule o ponto de mira antes de shake e recoil
  visual; depois confira do cano até o ponto, para não atravessar paredes.
- **✓ Linha de visão** com `workspace:Raycast` e `RaycastParams` excluindo o próprio
  personagem. Sem visão, sem ajuda.
- **Servidor decide o acerto.** A ajuda muda input e apresentação; o servidor valida
  distância, oclusão e tempo. Desvio de tiro, se existir, também é calculado e
  validado no servidor.

## Exemplo: fricção contínua

Não executado no Studio. Reduz o giro perto do alvo, sem puxar.

```lua
local RAIO_GRAUS = 4 -- cone onde a fricção age; ajuste no playtest
local FORCA = 0.45 -- 0 = sem ajuda; 1 = para totalmente no centro

-- angulo: graus entre a direção da câmera e a direção até o alvo válido
local function fatorFriccao(angulo: number?): number
	if angulo == nil or angulo >= RAIO_GRAUS then
		return 1
	end
	local t = angulo / RAIO_GRAUS -- 0 no centro, 1 na borda
	local suave = t * t * (3 - 2 * t) -- sem degrau na borda do cone
	return 1 - FORCA * (1 - suave)
end
```

Use `taxa = look:GetState() * fatorFriccao(angulo)`. Escolha o alvo com filtros,
pontuação e hysteresis (ver `tecnicas.md`) e recalcule `angulo` a cada frame. Com
`FORCA` por dispositivo, mouse pode usar 0.

## Lacunas

- Nenhum valor de referência do Roblox para cone ou força.
- Interação com a câmera padrão: se você não usa câmera Scriptable própria, a fricção
  exige interceptar o input da câmera padrão; confira a versão atual do PlayerModule.
