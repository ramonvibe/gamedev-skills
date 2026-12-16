---
name: juice-combate
description: >-
  Ajusta o feedback de combate pela sensação: poder de quem bate, peso do que é
  atingido, justiça ao levar dano, fechamento no kill e escalada contra chefes. Cobre
  melee, tiro e magia, golpes leves e pesados, acerto, kill, dano recebido, ordem das
  camadas no contato, oclusão de efeitos, números de dano e feedback replicado em
  multiplayer. Use quando o golpe parece fraco, o kill não se destaca, o jogador não
  sabe se acertou, o dano recebido parece injusto ou os efeitos escondem a luta. Use
  junto com game-juice. Serve para Roblox e outras engines. Não use para dano, frame
  data, hitboxes ou equilíbrio.
---

# Juice de combate

**Amplifique o resultado, não o input.** Em um experimento pré-registrado com 1.699
pessoas em um action RPG (Kao e colegas, CHI 2024), feedback ligado ao **acerto e ao
kill** aumentou competência, curiosidade e sensação de efeito. Amplificar o feedback do
**swing**, com ou sem acerto, reduziu esses motivos. A explicação dos autores: o brilho do
golpe engolia os efeitos de acerto e de kill. Para hit stop, shake, partículas, som e
conforto, use `game-juice`.

## Limites e caminho rápido

- Hit stop, knockback e recoil podem mudar regras. Informe o efeito em DPS, cancels e
  PvP. A decisão é da pessoa.
- O estudo usou um só gênero e sessões curtas. As regras por arma abaixo são
  inferência; não há números publicados por estúdios para cada tipo de arma.

## Sensação → técnicas

| Evento e sensação | O que cria | O que quebra |
|---|---|---|
| **Melee:** peso no contato | Pausa no instante do impacto, reação do alvo e som no frame de contato; rastro pequeno | Rastro grande cobrindo o acerto |
| **Tiro:** confirmação à distância | Três momentos: disparo curto, trajeto legível e impacto com hit marker e som de confirmação próprios | Alvo distante sem marcador; som de disparo igual ao de acerto |
| **Magia:** poder na carga | Antecipação longa e crescente; impacto com cor e forma diferentes da carga | Carga e impacto se fundem |
| **Leve × pesado:** contraste | Pesado com mais antecipação, que também avisa o oponente, e impacto mais longo e grave; leve com cadência e variações curtas | Os dois iguais; o contraste importa mais que os valores |
| **Acerto × kill:** fechamento | Kill com camada **exclusiva**, que o acerto nunca usa: som próprio, dissolução, drop | Kill que só soma "mais do mesmo" |
| **Dano recebido:** justiça | Informação: direção, quantidade e ameaça. Indicador direcional, borda contida, som de dor e vibração curta | Shake forte que tira o controle; dano recebido com mais festa que dano causado |
| **Chefe:** escalada | Avisos legíveis de padrão, marcos de fase com pausa ou troca de música, kill final único | Gastar o orçamento em golpes comuns |

**Ordem típica no contato** (inferência):
1. Input aceito no mesmo frame: início da animação e som curto de ação.
2. Contato: pausa, som de impacto e flash no alvo, **no mesmo instante**.
3. Reação do alvo: recuo ou atordoamento.
4. Partículas e marcas.
5. Número de dano e UI.
6. Se for kill, a camada exclusiva e depois o drop.

O primeiro Diablo usava um som especial para anéis raros caindo, reconhecido antes da
imagem. Som de resultado também vale para o combate.

## Como testar

1. **Frame congelado:** pause a qualquer momento e pergunte "quem acertou quem? alguém
   morreu?".
2. **Sem som** e **só com som:** de olhos fechados, dá para saber se acertou ou matou?
3. **Multidão:** grave 10 minutos contra muitos inimigos e conte kills escondidos por
   efeitos.
4. **A/B entre grupos:** compare tempo de jogo voluntário e competência relatada.
   Comparar as duas versões lado a lado infla diferenças.

## Plataforma

Em **Roblox**, leia `references/roblox.md` antes de escrever código: o feedback é
dividido entre atacante, servidor, vítima e observadores.

## Armadilhas

- **"Não sei se acertei."** O efeito do swing cobre o acerto. Diminua o swing e dê ao
  acerto uma forma própria.
- **Kill sem graça.** O kill usa as mesmas camadas do acerto. Crie uma camada exclusiva.
- **O jogador se sente punido.** O dano recebido tem mais efeito que o causado.
- **Números cobrem a luta.** Agrupe, limite e afaste do alvo em multidões.
- **Cansaço após horas.** O mesmo som de acerto sempre. Use microvariação de tom e
  amostras, sem mudar o significado.

## Conclusão

- [ ] Acerto, kill, bloqueio e dano recebido são distinguíveis em um frame, sem som.
- [ ] O swing não esconde o acerto nem o kill.
- [ ] O kill tem uma camada exclusiva.
- [ ] O dano recebido informa direção e ameaça sem tirar o controle.
- [ ] Testes de frame congelado e de som foram feitos ou listados como pendentes.
