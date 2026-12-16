---
name: camera-terceira-pessoa
description: >-
  Ajusta câmeras em terceira pessoa livres, orbitais e no ombro pelo gênero e pela
  sensação: horror no ombro, shooter de cobertura, ação estilizada, action-adventure
  narrativa, plataforma 3D e exploração. Cobre distância, altura, ombro, pitch,
  recentralização, modos de mira, troca de ombro, colisão com paredes, oclusão,
  cortes e blends. Use quando a câmera entra na parede, esconde inimigos, gira sozinha,
  atrapalha a mira ou não passa intimidade, tensão ou liberdade. Use junto com
  camera-base. Serve para Roblox e outras engines. Não use para primeira pessoa,
  lock-on, câmera fixa, cutscenes ou screen shake.
---

# Câmera em terceira pessoa

Distância, altura e ombro decidem **qual relação o jogador vê**: personagem e inimigo
(horror no ombro), personagem e mundo (plataforma e ação), personagem e mira (shooter)
ou o rosto e o corpo do personagem (intimidade). Para suavização, conforto e
diagnóstico, use `camera-base`.

## Limites e caminho rápido

- **A câmera faz parte do design de inimigos e da dificuldade.** No remake de *Resident
  Evil 2*, a nova câmera mudou o Licker, que passou a usar o espaço em 360°. No remake de
  *Silent Hill 2*, a câmera livre deixou James forte demais, e os inimigos mudaram.
  Mudar a câmera exige revisar IA, spawns e direção de ataque. Informe isso.
- **Corrija paredes antes de ajustar sensação.** Câmera dentro da parede quebra qualquer
  sensação.

## Sensação → técnicas

Ponto de partida relativo, não valores. A tabela é inferência da pesquisa.

| Subgênero e sensação | Distância | Altura | Ombro | FOV | Controle do jogador |
|---|---|---|---|---|---|
| **Horror no ombro:** tensão | Curta; personagem grande no quadro | Ombro | Lateral fixo, troca manual | Mais estreito ao mirar | Livre; lento ou pesado é aceitável |
| **Shooter de cobertura:** controle | Curta a média | Ombro | Lateral; troca em cobertura | Zoom ao mirar | Livre e responsivo |
| **Ação estilizada:** estilo | Média, aproximando "até onde o jogo aguenta" | Média | Centro ou leve | Médio | Livre, com enquadramento de inimigos |
| **Narrativa:** intimidade | Curta a média | Ombro | Lateral | Médio | Livre; sem cortes |
| **Plataforma 3D:** precisão | Média a longa | Alta para ver sombra e chão | Centro | Médio | Limitado ou paralelo por trecho |
| **Exploração:** liberdade | Longa em paisagens; curta em interiores | Variável | Centro | Maior em áreas abertas | Livre |

**O que cria cada sensação, segundo devs:**

- **Tensão no horror:** Yoshiaki Hirabayashi queria ver "o mordedor e o mordido" ao
  mesmo tempo; câmeras fixas eram "mais afastadas e menos intensas". *Dead Space* trocou
  a primeira pessoa pelo ombro para o jogador se importar com Isaac.
- **Mira:** Cliff Bleszinski descreve a câmera puxando para o ombro ao mirar e critica
  personagens que bloqueiam o cursor ou a linha de visão.
- **Estilo:** Hideaki Itsuno pediu a câmera o mais perto possível da ação **sem
  prejudicar a jogabilidade** em *Devil May Cry 5*.
- **Intimidade:** Cory Barlog aproximou a câmera de *God of War* (2018) para conhecer
  Kratos, sem cortes, e preferiu que o jogador visse a paisagem do próprio ponto de vista.
- **Precisão em plataforma 3D:** a Nintendo configurou centenas de câmeras à mão em
  *Super Mario Galaxy 2*. Desde *3D Land*, usa câmera paralela a distância e direção
  fixas, com "menos chance de se perder". Koizumi duvida de deixar o jogador definir o
  ângulo.
- **Liberdade:** Jenova Chen notou que jogadores ajustam a câmera "muito e rápido" e
  buscou um controle mais intuitivo em *Journey*.

**O que quebra:** ombro perto demais em hordas, com ameaças fora do quadro; câmera livre
em plataforma 3D sem sombra ou marcas no chão; horror com câmera que gira sozinha para
mostrar o monstro, roubando o susto e a agência; câmera narrativa que corta ou gira sozinha
em um momento emocional.

**Como testar:**
- Tensão: medo e "foi justo?" de 1 a 7, e danos vindos de fora do quadro.
- Intimidade: peça para descrever o personagem e o estado dele depois da sessão.
- Liberdade: mapa de calor da direção da câmera, visitas a lugares opcionais e "me
  perdi".
- Precisão: erros de pulo por profundidade, com câmera livre e com câmera guiada.

## Fluxo

1. **Escolha o perfil** e escreva a relação que o quadro precisa mostrar.
2. **Monte o rig e os modos** com `references/rig-modos-mira.md`: pitch, distância,
   recentralização, mira, espaços apertados, cortes e parallax do tiro.
3. **Resolva paredes e oclusão** com `references/colisao-oclusao.md`.
4. **Teste com o pior caso** e confira o efeito em IA, spawns e dificuldade.

## Plataforma

Em **Roblox**, leia `references/roblox.md` antes de escrever código. Em outra engine,
confira sweeps, near plane, ordem do frame e quem decide a rotação do personagem.

## Armadilhas

- **Mira e câmera não concordam perto de paredes.** Parallax do ombro. Confira o tiro a
  partir da arma e mostre quando ele está bloqueado.
- **O combate ficou fácil depois de mudar a câmera.** O jogador vê mais que antes.
  Revise inimigos, spawns e direções de ataque.
- **A câmera "luta" com o jogador.** A recentralização começa cedo ou forte demais. Espere
  o input parar e permita desligar.
- **Na parede, o ombro empurra a câmera para dentro do muro.** O offset entra antes da
  colisão. Calcule a colisão depois do offset.

## Conclusão

- [ ] O perfil, a relação mostrada e a sensação foram escritos.
- [ ] Distância, altura, ombro e FOV têm donos únicos e valores registrados.
- [ ] Paredes, portas, quinas e objetos finos foram testados com a pose final.
- [ ] Mudanças em IA, spawns ou dificuldade foram listadas e aprovadas.
- [ ] A sensação foi testada com pessoas, ou o teste ficou pendente.

**Lacunas:** não há valores primários de distância, altura ou FOV de jogos lançados.
