# Controles no Roblox

Leia **só em projetos Roblox**. Fontes: Creator Docs (classes, enums e guia do Input
Action System) e API dump, conferidos em 04/12/2026. **✓** marca frases conferidas;
**[fórum]** marca posts de staff ou anúncios. **Nada aqui foi executado no Studio.**
Detalhes de stick, mouse, toque e gyro ficam no `references/roblox.md` de cada
especialização.

**Sumário:** qual API · contextos e prioridade · ações e bindings · bordas × estado ·
reset sem ação · prompts e dispositivos · UI que consome input · latência · exemplo ·
lacunas

## Qual API

- **✓ Use o Input Action System (IAS)** em trabalho novo: `InputContext` →
  `InputAction` → `InputBinding`. A doc diz que `ContextActionService:BindAction` e
  métodos relacionados **não são recomendados para trabalho novo e têm deprecation
  planejada**.
- `UserInputService` (UIS) continua atual para estado do dispositivo, foco da janela e
  eventos brutos.

## Contextos e prioridade

- **✓** `InputContext.Priority` padrão 1000; contextos de prioridade maior rodam antes.
- **✓** `Sink = true` impede que contextos de prioridade **menor** recebam os mesmos
  bindings; contextos de **mesma** prioridade ainda recebem. O guia sugere Priority 2000
  com Sink para agir antes dos contextos padrão.
- Modele o dono do input com contextos: menu modal com prioridade alta e Sink;
  gameplay abaixo. Habilite e desabilite contextos ao trocar de modo.

## Ações e bindings

- **✓ Tipos:** Bool, Direction1D, Direction2D, Direction3D e ViewportPosition.
- **✓ `Pressed` e `Released`** só existem em Bool. `StateChanged` dispara a cada
  mudança, mas **não repete** enquanto o valor fica igual: um stick parado fora do
  centro dispara uma vez. Para movimento e câmera, leia `GetState()` a cada frame e
  multiplique por `dt` (o guia faz isso).
- **✓ `PressedThreshold` 0,5 e `ReleasedThreshold` 0,2** em entradas analógicas
  ligadas a Bool (gatilhos): é uma hysteresis pronta. O press precisa ser maior ou
  igual ao release.
- **✓ `ClampMagnitudeToOne`** (padrão true) limita a 1 a direção composta, **só** se
  passar de 1: W+D não anda mais rápido. Desligue para eixos independentes.
- **✓ `PrimaryModifier`** exige que o modificador seja pressionado **antes** da tecla
  principal.
- **✓ `InputAction:Fire` está deprecated**; use `InputBinding:Fire` em binding do tipo
  Scriptable para input gerado por script.
- **✓ `UIButton`** liga um `GuiButton` a uma ação Bool (botão de toque).
- Crie ações pelo sentido ("Atacar") com um binding por dispositivo.

## Bordas × estado

- Pulo, tiro, tap e buffer: `Pressed`. Movimento, mira e hold: `GetState()` por frame.
- Se um tap e um hold dividem a ação, use o tempo do `Pressed` e do `Released` e
  decida o tap no release (exemplo abaixo).

## Reset sem ação

- **✓ `InputAction.Enabled = false`** reseta o estado da ação.
- **✓ Desabilitar um `InputContext`** dispara um **sinal final de "fim"** se uma tecla
  estiver pressionada ou uma direção não for zero. Seu código vai receber um
  `Released`: marque o motivo (`cancelando = true`) antes de desabilitar e não trate
  esse release como tap ou confirmação.
- **✓ `UserInputService.WindowFocusReleased`** e `WindowFocused` avisam a perda e a
  volta do foco. Chame o reset na perda; na volta, exija novo press em ações perigosas.
- Abra menu, morra ou troque de modo → mesmo reset. Limpe holds, buffers e cargas.

## Prompts e dispositivos

- **✓ `UserInputService.PreferredInput`**: KeyboardAndMouse, Gamepad, Touch ou
  MicroGamepad. Muda durante a sessão com a interação mais recente. Atualize prompts
  quando mudar, mas **continue aceitando todos os dispositivos**.
- **✓ `InputAction.PreferredBinding`** devolve o binding do dispositivo atual: use para
  escolher o ícone.
- **✓ `GetStringForKeyCode`** respeita o layout do teclado do jogador.
  **✓ `GetImageForKeyCode`** devolve o ícone do controle conectado (Xbox, PlayStation,
  Windows).
- **[fórum]** Não há tela oficial de remapping para jogadores (staff disse em outubro
  de 2026 que pretende pesquisar). As propriedades dos bindings podem mudar em runtime.
  Salve KeyCodes por **nome validado** e valide de novo ao carregar.

## UI que consome input

- **✓ `gameProcessedEvent`** (eventos do UIS) indica que a engine já tratou o input,
  em geral na UI. Se um **início** vier com true, não inicie a ação do jogo. Ainda
  escute o release de ações já iniciadas, para não prender input.
- **✓ `GuiObject.InputSink`**: None, Activate ou All. Padrão Activate em `ImageButton`
  e `TextButton` (consome o press e o release que o ativam, deixa passar movimento do
  mouse) e None nos demais. Sink de UI e Sink de `InputContext` são controles
  diferentes.

## Latência

- **✓ `Player:GetNetworkPing()`** devolve o RTT em **segundos**, sem processamento. Não
  mede input até a tela; não há API para isso.
- Responda no frame do input com pose, som e efeito locais. Tire `task.wait`, remotes e
  carregamento do caminho crítico. Faça preload. Quando a ação depende do servidor,
  mostre logo um estado "tentando".

## Exemplo: tap ou hold com reset

Não executado no Studio. Espera uma `InputAction` Bool chamada `Interagir`.

```lua
-- LocalScript
local UserInputService = game:GetService("UserInputService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local acao = ReplicatedStorage.Inputs.Gameplay.Interagir :: InputAction
local HOLD_S = 0.35 -- ajuste por playtest; não é padrão validado
local inicio: number? = nil
local holdAtivo = false
local cancelando = false

local function tap() print("tap") end
local function holdInicio() print("hold início") end
local function holdFim(cancelado: boolean) print("hold fim", cancelado) end

acao.Pressed:Connect(function()
	inicio = os.clock()
	holdAtivo = false
end)

game:GetService("RunService").Heartbeat:Connect(function()
	if inicio and not holdAtivo and os.clock() - (inicio :: number) >= HOLD_S then
		holdAtivo = true
		holdInicio()
	end
end)

acao.Released:Connect(function()
	if inicio == nil then return end
	if cancelando then
		if holdAtivo then holdFim(true) end -- nunca vira tap
	elseif holdAtivo then
		holdFim(false)
	else
		tap()
	end
	inicio, holdAtivo = nil, false
end)

local function resetInput()
	cancelando = true
	acao.Enabled = false -- reseta o estado
	if inicio ~= nil then -- caso o release não chegue
		if holdAtivo then holdFim(true) end
		inicio, holdAtivo = nil, false
	end
	acao.Enabled = true
	cancelando = false
end

UserInputService.WindowFocusReleased:Connect(resetInput)
```

`os.clock()` mede quando o script **viu** o evento, não quando o dedo apertou. Um
engasgo grande ainda pode transformar tap em hold; teste com FPS baixo.

## Lacunas

- Não há latência de input até a tela documentada nem API para medi-la.
- O comportamento do sinal final ao desabilitar contexto foi conferido só na doc; teste
  no Studio com cada dispositivo.
- Não há janelas de tap, hold ou double tap documentadas para jogos.
