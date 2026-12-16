# Contrato: player-movement

Status em 04/12/2026: **Rascunho conferido** no hash `d13f4fb0a768` (a versão `aace0557601e` era Verificada; as seções novas de contexto ainda precisam de releitura final). Sem testes com modelos, no Studio ou com jogadores.

- **Trabalho:** criar, ajustar ou diagnosticar a movimentação do personagem e suas assistências.
- **Resultado:** metas com unidade, controller ou ajuste implementado, se pedido, medidas antes e depois, regras de consumo e lista do que falta testar.
- **Terminou quando:** as metas foram medidas no tick real, as janelas e combinações foram testadas, nenhum pedido ou direito foi usado duas vezes e as fases foram conferidas, ou cada item foi marcado como não verificado.
- **Aciona:** "o pulo está flutuante", "o personagem escorrega", "às vezes o pulo não sai", coyote time, input buffer do pulo, dash, wall jump, rampas, plataforma móvel, "o pulo muda com o FPS".
- **Não aciona:** impacto e efeitos (game-juice); câmera (camera-base); mapeamento, deadzone, aim assist e atraso geral do controle (game-controls); frame data e dano (combat-design); navegação de NPCs (npc-ai); montar fases (level-design); criar clipes (game-animation); netcode completo (game-networking).
- **Entradas:** sensação desejada, gênero, fases, escala, tick, câmera, dispositivos, autoridade, rede e jogo em execução, se houver. Agente alvo: portátil, usado no Claude Code.
- **Obrigatório:** unidade e escala, métricas das fases, consumo único de pedido e direito, caminho de colisão conferido e tempos que não dependem do FPS.
- **Padrão que pode mudar:** passo fixo, ordem em camadas, pedidos com ID e consumo em uma etapa.
- **A pessoa decide:** sensação, desafio, métricas que mudam fases ou PvP, e quais ajudas usar.
- **Riscos:** mudar vãos, equilíbrio e PvP sem avisar; confiar no cliente; adotar Server Authority sem teste.
- **Permissões:** nenhuma. Sem rede, scripts ou dependências.
- **Lacuna: hipótese.** Sem testes sem a skill. Espera-se que a IA use valores soltos, só multiplique por `dt`, ative assistências sem regra de consumo e esqueça como hang e queda mudam as métricas.

## Divisão
- Buffer de ataques: aqui ficam a estrutura, o consumo e as interações com movimento. Frame data, janelas e equilíbrio ficarão em `combat-design`.
- Aim assist (5.4-D da nota 01) foi para a skill `aim-assist` em 04/12/2026.

## Histórico
- `97661e957397` (01/12): **não usar.** Foi registrada como Verificada por engano. No exemplo de SA, um botão já segurado virava um toque novo. Com `Jumping` perdido e teto baixo, os dois exemplos de coyote podiam dar um segundo pulo.
- `aace0557601e` (01/12): corrige os dois casos, explica a diferença de hang no toque, separa os itens ✓ da pesquisa e inclui detalhes da nota 01. Em um modelo simples do coyote com `Jumping` perdido, a regra antiga deu um segundo pulo com tetos de 0,5, 1 e 2 studs, e a nova não deu. O modelo está em `contas_corte_coyote.py`; ele não é o Humanoid e não testa uma batida no mesmo passo da saída do chão.

## Falta testar
Modelos e acionamento; Studio e tipos do Luau; jogadores; aparelhos reais; servidor cheio. Releitura final parcial: foram relidos parte do SKILL.md, `assistencias-tempo`, `simulacao`, `roblox` e `roblox-pulo`.
- `d13f4fb0a768` (02/12): ganha o mapa sensação → técnicas, seções de combate, stealth, terror e cozy marcadas como hipóteses, e a indicação das especializações `movimento-plataforma-3d`, `movimento-traversal` e `movimento-competitivo`. O status volta a **Rascunho conferido** até a releitura final dessas seções.
