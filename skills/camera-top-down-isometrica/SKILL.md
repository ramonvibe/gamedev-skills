---
name: camera-top-down-isometrica
description: >-
  Projeta câmeras top-down e isométricas pelo gênero e pela sensação: twin-stick,
  ARPG, tática por turnos, RTS e estratégia, e jogos cozy ou de simulação. Cobre raio
  de decisão, zoom, rotação em passos, ângulo isométrico, look-ahead para a mira,
  oclusão de paredes e tetos, contornos, andares, seleção pelo cursor e mover a câmera
  pela borda. Use ao criar a câmera de um jogo visto de cima, quando inimigos ficam
  fora da tela, paredes escondem unidades, o jogador perde o grid ou a câmera quebra a
  calma. Use junto com camera-base. Serve para Roblox e outras engines. Não use para
  2D lateral, câmera em terceira pessoa ou UI de estratégia.
---

# Câmera top-down e isométrica

Quanto mais **informação simultânea** o gênero exige, mais a câmera se afasta, menos ela
gira e mais depende de contorno e UI. Comece pelo **raio de decisão**: quantos metros ou
tiles o jogador precisa ver para decidir bem. Derive zoom e ângulo dele. Para
suavização, conforto e diagnóstico, use `camera-base`.

## Limites e caminho rápido

- **Zoom e ângulo mudam a dificuldade.** Ver mais inimigos facilita. Informe o efeito. A
  decisão é da pessoa.
- Não escolha o ângulo pela beleza e depois remende a leitura com UI.

## Sensação → técnicas

A tabela é inferência da pesquisa, salvo onde há fonte.

| Gênero e sensação | Zoom | Rotação | Oclusão | Leitura |
|---|---|---|---|---|
| **Twin-stick:** reação | Fixo ou leve por arma | Nenhuma | Quase nunca | Câmera puxa para a mira; inimigos fora da tela indicados |
| **ARPG:** poder contra hordas | Faixa estreita; afasta em multidões | Nenhuma ou fixa | Recorte ou fade de paredes | Contorno opcional; avisos no chão |
| **Tática por turnos:** clareza | 2 ou 3 níveis | Passos de 90° | Essencial; esconda só o que cobre unidades e tiles | Prévia da ação antes de confirmar |
| **RTS e estratégia:** controle | Contínuo, até ícones | Geralmente nenhuma | Baixa | Ícones e cores por facção |
| **Cozy e simulação:** calma | Curto, fixo ou poucos níveis | Nenhuma ou passos | Fade suave | Horizonte ou céu visível; nada urgente fora do quadro |

**Evidência:**
- **Twin-stick:** Mark Venturelli recomenda um leve zoom e mover a câmera **um pouco na
  direção da mira**, com sensibilidade menor no modo de mira precisa.
- **ARPG:** no beta de *Diablo IV*, jogadores reclamaram da câmera perto demais para
  grupos, e uma reportagem de 2024 relatou mais zoom out. A Blizzard oferece contornos
  coloridos para ler a tela de relance.
- **Tática:** Justin Ma, de *Into the Breach*: "sacrificaríamos ideias legais pela
  clareza, sempre". O jogo mostra o que cada inimigo fará antes de agir.
- **Estratégia:** em *Supreme Commander*, unidades chegam a cerca de 100 vezes o tamanho
  da menor, então nenhum zoom único servia. Há quem critique jogar afastado em um "mar
  de ícones".
- **Cozy:** o mundo curvo de *Animal Crossing* mantém o céu visível sem o jogador
  controlar a câmera. *A Short Hike* usa transições suaves entre zonas.

**O que quebra:** ARPG perto demais em hordas; rotação livre em tática, que faz perder o
grid; zoom de estratégia que torna a arte das unidades irrelevante; câmera cozy que
treme ou anda rápido.

**Como testar:** danos vindos de fora da tela; tempo para achar uma unidade; erros de
seleção por altura; "me perdi" depois de girar; escala de calma e estresse em cozy;
frequência de ajustes manuais de câmera, em que muitos ajustes indicam incômodo.

## Fluxo

1. **Escolha o gênero** e escreva a sensação e o raio de decisão.
2. **Defina projeção, ângulo, zoom e rotação** com `references/tecnicas.md`.
3. **Resolva oclusão e andares:** esconda só o que cobre algo importante.
4. **Teste** a maior multidão na menor tela, o zoom máximo e mínimo e cada rotação.

## Plataforma

Em **Roblox**, leia `references/roblox.md` antes de escrever código: a projeção
ortográfica ainda não funciona em jogos publicados. Em outra engine, confira projeção
ortográfica, raios do cursor e recorte de paredes.

## Armadilhas

- **O jogador anda na diagonal errada.** O movimento não usa o yaw da câmera. Converta o
  input pelo yaw.
- **Paredes escondem a unidade.** A oclusão é tratada por raio a cada frame ou não
  existe. Use zonas ou tags e esconda só o que cobre.
- **O clique seleciona o andar errado.** O raio não sabe a altura. Defina andar e altura
  na seleção.
- **A calma some.** A câmera segue com tremor ou rápido demais. Desacelere e remova shake.

## Conclusão

- [ ] Gênero, sensação e raio de decisão estão escritos.
- [ ] O zoom cobre a maior multidão na menor tela.
- [ ] Oclusão, andares e seleção foram testados.
- [ ] Movimento e mira seguem o yaw da câmera.
- [ ] A sensação foi testada com pessoas, ou o teste ficou pendente.

**Lacunas:** não há fontes primárias sobre a câmera de *Hades*, XCOM ou *Stardew Valley*.
