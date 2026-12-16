---
name: player-movement
description: >-
  Cria, ajusta e diagnostica a movimentação do personagem: corrida, aceleração,
  freio, giro, pulo, gravidade, pulo duplo, wall jump, dash, rampas, degraus,
  plataformas móveis e peso do movimento. Também cobre as assistências de
  movimento: coyote time, input buffering, correção de cantos e bordas, mantle e
  atração até um alvo. Use quando o personagem parecer escorregadio, flutuante,
  pesado, travado ou injusto, quando o pulo falhar, sair duplicado ou mudar com o
  FPS, ou quando pedirem "game feel" do movimento ou métricas de pulo para as
  fases. Serve para Roblox e outras engines. Não use para shake, partículas e som
  de impacto, câmera, mapeamento, deadzone, aim assist ou atraso do controle em
  geral, dano e frame data, navegação de NPCs, montar fases, criar clipes de
  animação nem netcode completo. Para obby e precisão em 3D, traversal ou shooter
  competitivo, use também a skill especializada.
---

# Player Movement

O jogador sente a **relação** entre tempos, distâncias e espaço da fase, não um
número isolado. *Super Meat Boy* leva cerca de 0,5 s para chegar à velocidade máxima,
mas para em 1 frame ao soltar. Um valor copiado de outro jogo perde o sentido quando
mudam a escala, o tick, a câmera ou a fase.

## Limites e caminho rápido

- **Ajuste pequeno:** reproduza o problema, grave o antes, mude **uma** variável, meça
  de novo e confira as fases que dependem dela. Não troque o controller inteiro.
- **Descubra a causa antes de mexer nos números.** "Floaty" ou "lento" pode vir do
  input, das regras, da física, da animação, da câmera ou só da leitura visual.
- **Altura, distância e velocidade são métricas de fase.** Se a mudança afetar vãos,
  atalhos, perseguições ou PvP, informe o que muda. A decisão é da pessoa.
- **Assistência não esconde bug.** Se o chão falha por 1 tick em uma junção, corrija o
  contato em vez de aumentar o coyote time.
- A fantasia e o desafio do projeto vêm antes do gênero. Se a sensação desejada não
  estiver clara, proponha 2 ou 3 direções com comportamentos mensuráveis.
- **Não existe valor ideal universal.** Registre todo valor inicial como uma hipótese
  para playtest, com unidade, escala, tick e motivo.

## Fluxo

### 1. Entenda o movimento atual

Jogue ou veja o jogo rodando, se puder. Anote:

- altura e largura do personagem, obstáculos, vãos e visão à frente;
- tick, ordem do passo, colisão e quem controla a posição em jogos online;
- dispositivos, câmera e estados: chão, ar, parede, água, escada, dash e ataque;
- a sensação desejada, como uma frase que possa ser testada: "responde na hora, mas
  muda de direção com peso".

Para comparar jogos ou versões, use **alturas do personagem** para distâncias e
**segundos** para tempos. Só depois converta para ticks.

### 2. Defina as metas

| Parte | Defina e meça |
|---|---|
| Arranque | Tempo até 90% da velocidade e distância percorrida |
| Parada | Tempo e **distância** após soltar, comparados com a menor plataforma |
| Inversão e giro | Tempo, skid, raio e perda de velocidade; corpo e direção separados |
| Pulo | Altura mínima e máxima, subida, descida, alcance e velocidade de impacto |
| Ar | Quanto dá para corrigir em um pulo completo, não só a aceleração |
| Ações | Início, duração, distância, saída, custo e quando o controle volta |
| Resposta | Input → primeira pista, deslocamento, efeito e volta do controle |

Cuidado com a velocidade: com a mesma aceleração, **dobrá-la dobra os tempos e
quadruplica a distância de parada**. Para manter os tempos, multiplique aceleração e
freio pelo mesmo fator da velocidade. Para manter a distância de parada, use o
quadrado desse fator. Não dá para manter os dois.

### 3. Monte em camadas

Faça uma camada por vez em uma fase de teste e meça de novo a cada passo:

1. Tick, colisão e contato com o chão confiáveis.
2. Arranque, parada, inversão e velocidade acima do limite.
3. Pulo: escolha altura e tempo e **calcule** a gravidade e o impulso.
4. Controle no ar, altura variável, hang, gravidade de queda e velocidade terminal.
5. Rampas, degraus, plataformas e ações especiais.
6. Animação, som, câmera e contato, **sem alterar a simulação por acidente**.
7. Assistências para erros **observados**, uma por vez.

Leia só o necessário:

| Se envolver | Leia |
|---|---|
| Arranque, freio, inversão, giro, diagonais ou momentum | `references/locomocao.md` |
| Pulo, gravidade, hang, altura variável, pulo duplo, wall jump ou dash | `references/pulo.md` |
| Rampas, degraus, plataformas móveis ou atravessáveis | `references/superficies.md` |
| Peso, antecipação, cancels, root motion ou motion warping | `references/peso-animacao.md` |
| Coyote time, buffer ou **duas assistências ativas juntas** | `references/assistencias-tempo.md` |
| Cantos, bordas, mantle, snap ou atração até um alvo | `references/assistencias-espaco.md` |
| Tick, integração, FPS, ordem do passo ou interpolação | `references/simulacao.md` |
| Problema sem causa clara, medição ou playtest | `references/diagnostico.md` |
| Sensação desejada, gênero, público ou dispositivo | `references/contexto.md` |
| Números de jogos lançados, estudos ou fontes em conflito | `references/valores-documentados.md` |

### 4. Use assistências com regras claras

Escolha pelo **erro observado**:

| O jogador | Considere |
|---|---|
| Aperta cedo | Buffer, ou conversão curta depois do input |
| Aperta tarde | Coyote time ou uso do estado anterior |
| Erra por pouco espaço | Hitbox favorável ou correção pequena |
| Erra um pouco a direção | Guardar ou interpretar a intenção, sempre com uma saída |
| Não percebe a distância | Câmera, sombra, contraste ou indicador antes da física |

Separe duas coisas:

- **Pedido:** este toque no botão, com ID, validade e contexto.
- **Direito:** poder pular do chão, do coyote, da parede ou no ar.

Em cada tick, **uma única etapa** escolhe e gasta juntos um pedido e um direito
compatível. Ela também remove os direitos em conflito antes de outro sistema rodar.
Gastar só um deles pode causar pulo duplo sem querer ou usar a carga errada. O código
publicado de *Celeste* gasta o pedido e zera o coyote juntos. Usar isso como regra
geral é uma inferência de engenharia.

Toda assistência precisa de limite, motivo de aceite ou recusa no debug, opção para
desligar no teste e exceções. A fase **não deve exigir** o alcance extra: ele é margem
de erro, não métrica.

### 5. Confira as combinações

Teste cada sistema sozinho, depois em pares e com todos ligados. Quando existirem,
inclua sempre estes trios: buffer × coyote × pulo no ar; dash × coyote × rampa; e
correção × snap × plataforma móvel.

## Plataforma

Identifique a engine, a versão, o tick e quem controla o personagem. Em **Roblox**,
leia `references/roblox.md` antes de escrever código ou citar limites. Para gravidade,
altura variável, coyote ou buffer, leia também `references/roblox-pulo.md`. Em outra
engine, use este núcleo e confira colisão, unidades, ordem do passo e rede na
documentação oficial. O pseudocódigo desta skill não foi testado em uma engine.

## Armadilhas

- **O personagem ficou rápido, mas escorrega.** A distância de parada cresceu com o
  quadrado da velocidade. Recalcule o freio e meça-a na menor plataforma.
- **O pulo muda com o FPS.** Multiplicar por `dt` não basta: integração, limites de
  fase e colisão também dependem do passo. Compare o estado em cada tick.
- **O pulo ficou mais alto depois do hang.** Gravidade menor perto do topo aumenta
  altura **e** tempo. Recalcule o impulso ou a gravidade.
- **A queda rápida quebrou um vão.** Ela não muda a altura, mas encurta o tempo e o
  alcance. Meça os vãos de novo.
- **Um toque gerou dois pulos.** Siga o ID do pedido e do direito. Dois pulos com um só
  ID são um bug. Um ID novo pode ser um toque válido.
- **O personagem tem peso, mas demora.** O custo veio antes da primeira reação. Mostre
  a reação cedo e leve parte do peso para a trajetória, o contato e a recuperação.
- **A correção atravessou uma parede fina.** Só o destino foi testado. Teste também o
  caminho, com o volume inteiro.

## Conclusão

Verifique o que se aplica e mostre a evidência:

- [ ] As metas têm unidade, tolerância e medidas de **antes e depois**.
- [ ] Os mesmos inputs, marcados por tempo ou tick, dão o resultado previsto em 30,
      60, 120 e 240 FPS e com frames irregulares, dentro da tolerância.
- [ ] Cada janela foi testada logo antes, no limite e logo depois, com IDs.
- [ ] Nenhum pedido ou direito foi usado duas vezes, nem após pausa, morte, teleporte
      ou troca de estado.
- [ ] Rampas, junções, quinas, teto baixo e plataformas móveis foram testados quando
      existem.
- [ ] Nenhuma correção passou do limite ou atravessou algo, inclusive a soma dos
      ajustes de uma ação.
- [ ] Os vãos foram conferidos **sem** contar com as assistências.
- [ ] Online: duplicatas, atraso, correção do servidor e resimulação foram testados.
- [ ] Todos os dispositivos suportados foram testados, ou os que faltam foram listados.

Separe: **funciona**, **faz o previsto**, **é claro e responde bem** e **causa a
sensação pretendida**. Só jogadores podem confirmar a última. Se não puder rodar o
jogo, diga o que falta testar. Se duas mudanças não melhorarem o problema, volte à
última versão boa e investigue a causa.
