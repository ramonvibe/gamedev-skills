# Gamepad no Roblox

Leia **só em projetos Roblox**, junto com `references/roblox.md` da skill
`game-controls`, se existir. Fontes: Creator Docs e API dump conferidos em 04/12/2026
(**✓**); leituras do código padrão do PlayerModule feitas na pesquisa (**[espelho]**,
podem mudar sem aviso). **Nada aqui foi executado no Studio.**

## Dead zone: não empilhe

- **Dump:** `InputBinding.Deadzone` existe, é pública, do tipo `NumberRange`, com
  padrão **0,1–1**. **Não aparece na página da classe** em 04/12/2026: forma (radial ou
  axial), fórmula e significado do segundo número **não estão documentados**.
- **[espelho]** O PlayerModule novo usa dead zone de movimento `0.2–1` atrás de uma
  flag de valor desconhecido; o módulo legado de gamepad usa 0,2.
- **Consequência:** ao ler `Thumbstick1` ou `Thumbstick2` pelo IAS, **não aplique outra
  dead zone por padrão**. Meça `GetState()` perto do centro, na diagonal e no máximo,
  em vários controles. Se precisar da sua, proteja o uso com teste de versão.
- Lendo o stick bruto pelo UIS (não IAS), use a scaled radial de `sticks.md`. O
  tratamento bruto do UIS também não foi confirmado: meça antes.

## Curva e escala

- **✓ `InputBinding.ResponseCurve`**: curva **quadrática** de 1 a 10 (1 = sem
  mudança; maior = curva mais intensa). Só vale em **Direction2D** com `Thumbstick1`
  ou `Thumbstick2`. A doc indica uso em câmera, para precisão em inclinações pequenas.
  A fórmula exata não é publicada: plote a saída antes de expor como opção.
- **✓ `Scale`** multiplica todas as componentes; **✓ `Vector2Scale`** escala X e Y
  separadamente em Direction2D. Use para yaw e pitch diferentes.
- **✓ `ClampMagnitudeToOne`** (padrão true) limita direções compostas a 1 só quando
  passam de 1.
- Converta para velocidade angular explícita: o guia oficial usa
  `CAMERA_SENSITIVITY` em **rad/s** com estado 1 e multiplica `GetState()` por `dt`.
  Ofereça a sensibilidade em graus por segundo na tela de opções.

## Gatilhos como botão

**✓** Em ação Bool, `PressedThreshold` 0,5 e `ReleasedThreshold` 0,2 (o release deve
ser menor ou igual ao press). Para gatilho "leve", baixe os dois mantendo a diferença.

## Câmera e mira

- **[espelho]** Shift Lock só existe com `PreferredInput == KeyboardAndMouse`. No
  gamepad, mira de ombro e alinhamento do personagem são lógica sua, ativada por
  estado (mirando), não por input.
- Não há aim assist nativo documentado. Use `aim-assist`.
- ADS: faça blend da velocidade ao longo da mudança de FOV, a partir do FOV
  renderizado atual.

## Prompts

**✓ `GetImageForKeyCode`** devolve o ícone do controle conectado (Xbox, PlayStation,
Windows). **✓ `PreferredInput`** inclui `MicroGamepad`. Teste ícones com controles de
cada família.

## Exemplo: stick próprio com scaled radial (UIS)

Use só se **não** estiver lendo pelo IAS. Não executado no Studio.

```lua
local INNER, OUTER = 0.15, 0.95 -- meça nos seus controles

local function stickRadial(v: Vector2): Vector2
	local m = v.Magnitude
	if m <= INNER then
		return Vector2.zero
	end
	local t = math.clamp((m - INNER) / (OUTER - INNER), 0, 1)
	return v.Unit * t -- troque t por uma curva f(t) com f(0)=0 e f(1)=1
end
```

## Lacunas

- Fórmula de `InputBinding.Deadzone` e de `ResponseCurve`.
- Dead zone aplicada ao valor bruto do UIS.
- Giroscópio de gamepad (ver `controles-gyro`).
