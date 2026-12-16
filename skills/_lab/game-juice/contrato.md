# Contrato: game-juice

Status em 04/12/2026: **Rascunho conferido** no hash `79a3f258bd81`. Virou base, com mapa de especializações e perfis de sensação (nota 08). Itens 1 a 5 dos ajustes pendentes resolvidos em 04/12 (item 5: verificador 0 erros, links OK, diff sem mudanças contra a versão salva, nomes de skills atualizados no contrato). Sem testes com modelos, Studio ou jogadores. A versão `1c8ce3f191fc` era Verificada.

- **Trabalho:** planejar, implementar, ajustar ou diagnosticar o impacto e o feedback de uma ação do jogo.
- **Resultado:** evento com camadas, tempos, prioridades e opções de conforto definidos; implementação, se pedida; checagens feitas e pendentes.
- **Terminou quando:** o evento essencial é entendido sem depender de um só canal, o input continua funcionando, os tempos não mudam com o FPS, os estados voltam ao normal e o pior caso foi verificado ou marcado como não verificado.
- **Aciona:** "o golpe parece fraco", "falta impacto", "deixa mais juicy", hit stop, screen shake, squash and stretch, feedback de coleta, vibração, efeitos demais escondendo a ação.
- **Não aciona:** dano e frame data (combat-design); atraso do botão sem relação com o efeito (game-controls); pulo flutuante (player-movement); câmera que treme sem querer (camera-base); criar o VFX (game-vfx) ou o som (sound-design); acessibilidade do jogo inteiro (game-accessibility).
- **Entradas:** objetivo, estilo, gênero, câmera, plataforma e versão, rede, dispositivos, evento e jogo em execução, se houver. Agente alvo: portátil, usado no Claude Code.
- **Obrigatório:** conforto, clareza do evento essencial, separação entre visual e regra, input durante pausas, limite de sobreposição, retorno ao estado normal.
- **Padrão que pode mudar:** pausa por personagem, trauma com curva, ruído contínuo, colisor separado do visual.
- **A pessoa decide:** estilo, exagero, tom e mudanças no equilíbrio do jogo.
- **Riscos:** flashes, enjoo, dor por vibração, mudança de combate sem querer, exploits em jogos online.
- **Permissões:** nenhuma. Sem rede, scripts ou dependências.
- **Lacuna: hipótese.** Sem testes sem a skill. Espera-se que a IA some efeitos sem hierarquia, some pausas, altere a câmera base, use valores soltos como se fossem padrões e esqueça o conforto.

## Ajustes pendentes (recuperados do histórico em 04/12/2026)
**Itens 1 a 5 resolvidos em 04/12** (o 4 com HapticEffect e a página de técnicas de SA conferidos): as afirmações conferem com as fontes (J18) e *Uncharted 3* está na nota 02 (J17).

1. `conforto.md` e J10/J11 afirmam mais do que foi conferido: CIE > 0,2 e a fórmula, HDR/BT.1702, SC 2.3.2 e 2.3.3, XAG 118 (padrões espaciais e pessoas afetadas), XAG 110 e 117. Conferir ou reduzir.
2. Android "10–20 ms" vem só da nota 04; o trecho não foi achado na página.
3. `camera-shake.md`: *Uncharted 3*, colisão da pose final e alvo móvel vieram do relatório da nota 02. Conferir e incluir em `fontes.md`.
4. `roblox.md`: comparar com a câmera; `GetWaveformKeys` só com `Type = Custom`; ordem de `SetWaveformKeys` não confirmada; SA dá *Simulation Access* a `Play`, `Stop`, `AdjustSpeed` e `TimePosition`, e efeitos devem ler o estado fora da simulação e desfazer previsões erradas.
5. Revisão final, links, limites do piloto, verificador, diff, nova versão e registros. **Feito em 04/12**; a versão `2026-12-04-79a3f258bd81` continua a atual.
