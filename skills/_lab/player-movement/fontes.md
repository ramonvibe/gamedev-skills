# Fontes: player-movement

Notas: **01** = `01_locomocao_e_assistencias.md` e **05** = `05_roblox.md`, em `pesquisa/notas/Game feel câmera e controles/`. Os links estão em `references/valores-documentados.md` e `references/roblox.md`.

| ID | Regra e onde está | Fonte | Tipo | Aplicação e exceções | Quando conferir |
|---|---|---|---|---|---|
| M1 | Razões e distâncias em vez de valores isolados (SKILL, locomocao) | Nota 01 §5.1-A: DiGRA 2016 e deduções | Estudo e suposição | Três jogos; os modelos foram ajustados à mão | Ao medir o jogo |
| M2 | Equações de locomoção e pulo (locomocao, pulo) | Nota 01; Pittman, GDC 2016, e deduções | Documentada e suposição | Aceleração constante por trecho, sem colisão | Ao mudar o modelo |
| M3 | Contas de queda com `k = 2`, hang, corte, coyote, inversão, lerp, dash e erro por integrador | `check_move.py`, 01/12/2026 | Testada (só as contas) | O hang foi integrado com passo de 10⁻⁵ s. A fórmula do corte bateu com uma integração de 10⁻⁶ s em três casos (`contas_corte_coyote.py`). Sem teste em engine | Ao mudar a fórmula |
| M4 | Superfícies e plataformas (superficies) | Nota 01 §5.1-B: Celeste, TowerFall, Quake III e Monteiro | Prática relatada e suposição | Ordem e colisão mudam com a engine | Teste no jogo |
| M5 | Peso, cancels e animação (peso-animacao) | Nota 01 §5.1-C | Prática relatada e estudo lido só no resumo | Sem duração ideal comprovada | Ao mudar a animação ou o combate |
| M6 | Pedido e direito gastos juntos (SKILL, assistencias-tempo) | Nota 01 §5.4-B e E: código de Celeste e dedução | Prática relatada; a regra geral é suposição | Em rede, usar a mesma ordem nos dois lados | Teste das combinações |
| M7 | Valores de jogos (valores-documentados e exemplos) | Nota 01 | Prática relatada, medição e fontes secundárias | Só exemplos; conflitos mantidos | Antes de citar |
| M8 | Correção e atração (assistencias-espaco) | Nota 01 §5.4-C e D | Prática relatada e suposição | Sem valores confiáveis em 3D | Teste no jogo |
| M9 | Passo fixo e erros com o FPS (simulacao) | Nota 01: Fiedler, Pittman, Quake III, Howling Moon e contas | Documentada e suposição | A suavização exige alvo constante no intervalo | Ao mudar o tick |
| M10 | Diagnóstico, medidas e playtest (diagnostico) | Nota 01 | Suposição, com base em estudos | Não é um método comprovado | Após uso real |
| M11 | APIs marcadas com ✓ e *Simulation Access* (roblox, roblox-pulo) | Creator Docs (`main`) e dump 0.748, abertos em 01/12/2026 | Documentada | Só os fatos marcados. `simulationAccess` não prova o rollback de todo estado interno | Antes de programar e a cada mudança da API |
| M12 | Outros fatos do Roblox (roblox) | Nota 05 | Documentada e prática relatada | Não conferidos de novo, exceto os do M11 | Antes de usar |
| M13 | Coyote e buffer fora do SA (roblox-pulo) | Nota 05, com `REARM`, `MAX_RISE` e detecção da saída do chão subindo | Suposição | **Não executado no Studio** | Testar no Studio |
| M14 | Coyote e buffer em SA (roblox-pulo) | Código original com base nas páginas de SA | Suposição | **Não executado no Studio.** Um toque entre leituras pode se perder. Servidor cheio não testado | Testar no Studio e publicado |
| M15 | Gravidade por fase e corte do pulo (roblox-pulo) | Código original, a partir do exemplo de gravidade da nota 05 | Suposição | **Não executado no Studio.** Não serve para SA; não corta pulos do botão de toque padrão | Testar no Studio |

## Conflitos do Roblox
- Exemplos oficiais de SA usam `Players:GetPlayers()`, `Player.Character` e `RunService:IsServer()` no callback. Na referência aberta, esses membros não indicam *Simulation Access*. O módulo recebe as referências prontas.
- A nota 05 não tinha confirmado quais membros podiam ser usados em SA. A lista veio do campo `simulationAccess` nos arquivos YAML oficiais.

## Não usado como regra
Veja "Não usar" em `references/valores-documentados.md`. A expressão de erro acumulado do slide de Pittman também não foi usada.
