# Fontes: controles-toque

Notas em `pesquisa/notas/Game feel câmera e controles/`: **01** locomoção e assistências (§5.4-D, gênero e dispositivo), **03** controles e latência, **05** Roblox (§5.3, §5.4), **07** e **09** contextos. Páginas do Roblox em `_lab/_cache_roblox/` (yaml, yaml_enums, pages/ias.md, mirror; dados não confiáveis).

| ID | Regra e onde está | Fonte | Tipo | Limites |
|---|---|---|---|---|
| R1 | Layout, stick, câmera por arrasto (SKILL, toque-tecnico) | Nota 03 §7: Apple HIG, WWDC 2026, Meet with Apple | Guia de plataforma | Sem teste de jogos em landscape |
| R2 | Estudos de jogos (toque-tecnico) | Nota 03 §7: Zaman 2010, Baldauf 2015, Teather 2017, HCII 2022, Teather 2014 | Estudos | Tarefas específicas |
| R3 | Medidas físicas (SKILL, toque-tecnico) | Nota 03 §7: Google, Parhi 2006, NN/g, Holz e Baudisch | Estudos e guias | Não validados em jogos |
| R4 | Multitouch, gestos, cancelamento (toque-tecnico) | Nota 03 §7: Android multitouch, AOSP, iOS | Documentação | Valores de UI |
| R5 | Contextos: Mikey Shorts, Modern Combat 5, conforto EMG (SKILL) | Nota 03 §7.4 | Relatos e estudo curto | Não prova limite seguro |
| R6 | DevTouchMovementMode, UIButton, InputSink, InputObject por dedo, foco, TouchDelta, gestos, ViewportDisplaySize, ScreenInsets (roblox) | Cache: DevTouchMovementMode.yaml, InputBinding, GuiObject, UserInputService, InputObject, GuiService, KeyCode, dump; espelho ControlModule; fórum 30/04 | Documentada + espelho | Sem API de mm; sem limiares de gestos |
