# Fontes: controles-mouse-teclado

Notas em `pesquisa/notas/Game feel câmera e controles/`: **01** locomoção e assistências (§5.4-D, gênero e dispositivo), **03** controles e latência, **05** Roblox (§5.3, §5.4), **07** e **09** contextos. Páginas do Roblox em `_lab/_cache_roblox/` (yaml, yaml_enums, pages/ias.md, mirror; dados não confiáveis).

| ID | Regra e onde está | Fonte | Tipo | Limites |
|---|---|---|---|---|
| R1 | Raw input, equação, sem dt, perdas (mouse, SKILL) | Nota 03 §5: Microsoft WM_INPUT/RAWMOUSE; fóruns Unreal/Godot | Documentação e relatos | — |
| R2 | Sensibilidade (SKILL) | Nota 03 §5: Boudaoud, Spjut e Kim 2022 (15 jogadores) | Estudo do fabricante | Só targeting |
| R3 | Zoom (mouse) | Nota 03 §5: derivação geométrica; Ubisoft 2019 (histórico) | Derivação | Sem comparação revisada |
| R4 | Smoothing e aceleração (mouse) | Nota 03 §5: Casiez 2008 (2D) | Estudo | Não é FPS |
| R5 | Amnesia e interação física (SKILL) | Nota 07 | Relato | Um jogo |
| R6 | MouseDelta px/s, GetMouseDelta, MouseDeltaSensitivity, MouseBehavior, Shift Lock (roblox) | Cache: KeyCode.yaml, UserInputService.yaml, pages/ias.md, mirror/MouseLockController.lua | Documentada + espelho | Conflito texto × código no guia do IAS |
