# Fontes: game-controls

Notas em `pesquisa/notas/Game feel câmera e controles/`: **01** locomoção e assistências (§5.4-D, gênero e dispositivo), **03** controles e latência, **05** Roblox (§5.3, §5.4), **07** e **09** contextos. Páginas do Roblox em `_lab/_cache_roblox/` (yaml, yaml_enums, pages/ias.md, mirror; dados não confiáveis).

| ID | Regra e onde está | Fonte | Tipo | Limites |
|---|---|---|---|---|
| R1 | Mapeamento, critérios, custo de latência dos padrões, tap/hold (mapeamento) | Nota 03 §1: Apple HIG, Android, XAG 107, Bycer, Chrome 300 ms, ZMK | Guias de plataforma e relatos | Sem janelas validadas para jogos |
| R2 | Cadeia, estudos por tarefa, jitter, feedback, protocolo (latencia) | Nota 03 §2: NVIDIA, Wimmer 2019, Mick West, Deber, Jota, Liu/Claypool, Spjut, Schmid, Halbhuber, Normoyle, Kaaresoja, YALMD | Estudos e fabricante | Épocas e métodos diferentes; sem limiar único |
| R3 | Estado × transições, fixed timestep, SOCD, reset, prompts (amostragem) | Nota 03 §3: XInput, GameInput, Android MotionEvent, Tomsu, Fiedler, Evo, Valve CS2, SDL, Steam Input | Documentação e relatos | Sem valor de hysteresis; rollover não pesquisado |
| R4 | Matriz de sintomas e teste com jogadores (diagnostico) | Nota 03 §8; Insomniac (GDC 2012); Eg 2018 | Síntese | Árvore não validada |
| R5 | Dead Space e vulnerabilidade (SKILL) | Nota 01, gênero e dispositivo: entrevista de Bagwell | Fala do desenvolvedor | Um jogo |
| R6 | IAS, contextos, thresholds, reset, foco, prompts, InputSink, ping (roblox) | Cache: InputContext, InputAction, InputBinding, UserInputService, GuiObject, ContextActionService, Player, guia do IAS; fórum sobre remapping (nota 05) | Documentada | Nada executado no Studio |
