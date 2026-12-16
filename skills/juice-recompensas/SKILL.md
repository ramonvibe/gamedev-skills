---
name: juice-recompensas
description: >-
  Projeta o feedback de recompensas e progressão: coleta de moedas e itens, raridade
  em níveis, revelação de baús, pacotes e ovos, números que sobem, level up, unlocks e
  loops de simulator, tycoon e incremental, com limites éticos para dinheiro real e
  menores de idade. Use quando coletar parece sem graça, tudo brilha igual, a revelação
  decepciona, os números viram ruído ou a recompensa envolve Robux ou loot pago. Use
  junto com game-juice. Serve para Roblox e outras engines. Não use para economia,
  preços, taxas de drop ou equilíbrio.
---

# Juice de recompensas

A apresentação **muda a percepção** do resultado. Em um estudo com 96 pessoas jogando
caça-níqueis (Dixon e colegas, 2014), com som os jogadores superestimaram as vitórias em
24%; sem som, em 15%. É o mesmo poder que torna o juice de recompensa eficaz e
eticamente sensível, sobretudo com crianças e dinheiro real. Para técnicas gerais, use
`game-juice`.

## Limites e caminho rápido

- **Nunca celebre uma perda líquida.** Fanfarra para uma duplicata sem valor ou para
  "ganhar" menos do que se gastou é o equivalente das "perdas disfarçadas de vitórias"
  dos caça-níqueis.
- **A antecipação deve ser honesta** sobre o nível real.
- **Sem quase-ganho fabricado** em sistemas aleatórios pagos.
- **Em jogos para menores:** sem celebração de compra, sem timers de oferta e sem loja
  depois da derrota.
- Taxas de drop, preços e economia são decisões da pessoa. Em *Diablo III*, a Blizzard
  dizia que mudanças de 0,01% no drop alteravam muito o equilíbrio.

## Sensação → técnicas

| Evento e sensação | O que cria | O que quebra |
|---|---|---|
| **Coleta comum:** satisfação | Feedback curto; em sequência, o tom sobe; o item voa até o contador, que reage | Item comum com intensidade alta, sem espaço para os raros |
| **Raridade:** surpresa | Código **redundante**: cor, forma, ícone, som, luz e duração. Cada nível ganha uma camada que os de baixo nunca usam. O primeiro Diablo tinha um som de "algo bom caiu" | Raridade só por cor (daltonismo); tudo brilha |
| **Revelação:** antecipação | Curta em loops repetidos e pulável depois de vista; o sinal antecipado indica o nível real | Em *Hearthstone*, o brilho antes da carta virava decepção com lendárias duplicadas; a Blizzard mudou os pacotes para não dar lendária comum duplicada |
| **Números:** magnitude | Tamanho e cor pela magnitude relativa; agrupe sequências; limite os da tela | Números cobrindo a cena |
| **Level up e unlock:** progresso | Marco com camada própria, pausa curta e apresentação do que abriu; pode ser acelerado | Interromper o fluxo toda vez |
| **Simulator, tycoon e incremental:** crescimento | Mostre a **taxa** por segundo, não só o total; celebre ordens de grandeza; agrupe coletas quando os números ficarem enormes | O mesmo som 10.000 vezes |

**Ordem** (inferência): confirmação imediata → item vai ao destino → contador reage →
camada de marco, se cruzou um. Para raros: som de raridade → luz → nome e atributos.

**Celebração construída:** em *Peggle*, o último pino ganhou camadas sucessivas (chamas,
arco-íris, "Ode to Joy" em câmera lenta) e é **raro**. A música começou como placeholder
e ficou porque os jogadores adoraram.

## Ética e evidência

- Em um estudo com 60 jogadores de *Candy Crush*, quase-vitórias excitaram mais que
  derrotas comuns. Não fabrique quase-ganhos em sistemas pagos.
- Reguladores: a FTC multou a Epic em 245 milhões de dólares por botões confusos que geravam
  compras; o ICO do Reino Unido pede nada de nudges contra o interesse da criança e
  pausas para salvar; a ACM, da Holanda, exige preço em moeda real e proíbe incitar
  menores a comprar.
- A academia discorda sobre rotular "dark patterns". Avalie **efeito e público**: há
  dinheiro? há crianças? o feedback distorce o valor?
- Os estudos usaram adultos e apostadores. O efeito em crianças é plausível, não
  demonstrado.

## Como testar

1. **Memória:** depois da sessão, peça para estimar quantos raros ou quanto ganhou e
   compare com a telemetria. Grande superestimação é alerta se houver dinheiro.
2. Identifique o nível em escala de cinza e sem som.
3. Sessão longa para medir cansaço.
4. Telemetria de quem pula a animação de level up ou de abertura.
5. Revisão ética antes de lançar para menores.

## Plataforma

Em **Roblox**, leia `references/roblox.md` antes de criar qualquer recompensa ligada a
Robux: há regras obrigatórias de divulgação de chances e de idade.

## Armadilhas

- **Nada parece raro.** Inflação de juice. Baixe o teto dos comuns.
- **O jogador desconfia da revelação.** O brilho antecipado mente. Ligue-o ao nível real.
- **Números enormes viram ruído.** Agrupe e mostre a taxa.
- **A celebração trava o jogo.** Deixe acelerar e pular.

## Conclusão

- [ ] Cada nível de raridade tem pelo menos uma camada exclusiva e código redundante.
- [ ] Nenhuma perda líquida é celebrada, e a antecipação é honesta.
- [ ] Contador, coleta e destino estão ligados visualmente.
- [ ] Recompensas pagas seguem as regras da plataforma e foram revisadas para menores.
- [ ] Os testes de memória e cansaço foram feitos ou listados como pendentes.
