# Hit stop, câmera lenta e contatos múltiplos

**Sumário:** quando usar · tipos · quem para · implementação · escala · multi-hit ·
input e equilíbrio · online · valores documentados · testes

## Quando usar

O golpe pode passar pelo contato rápido demais para ser lido. A pausa segura essa
pose e interrompe o movimento esperado, o que pode sugerir resistência.

Ela não corrige pose ruim, contato fora do lugar, pausa atrasada ou alvo que não
reage. Também pode não combinar com golpes que **atravessam** o alvo ou com jogos
que dependem de movimento contínuo. Em *Kingdom Under Fire: The Crusaders*, por
exemplo, as lâminas leves paravam quem atacava, mas as armas pesadas atravessavam
o alvo sem travar. **Mais peso não exige mais pausa.**

## Tipos

| Tipo | Bom para | Custos |
|---|---|---|
| **Pausa global** | Um jogador, evento raro e pausa curta | Para ameaças e ritmo, pode parecer queda de FPS e precisa de exceções |
| **Câmera lenta global** | Finalização ou ação importante | Muda física, áudio e controles por mais tempo |
| **Por personagem** | Combate corpo a corpo, coop e luta | Relógios diferentes deixam as colisões mais complexas |
| **Tempos diferentes** para autor e alvo | Arma presa, alvo resistente ou leve | Muda a vantagem e a chance de punição |
| **Só visual** | Competitivo, online e eventos frequentes | A imagem pode se afastar da hitbox e precisa alcançá-la |
| **Sem pausa** | Projéteis, hordas, cortes limpos e jogos fluidos | Outras camadas precisam confirmar o contato |

## Quem para

Decida cada item. A coluna do meio é só um ponto de partida:

| Elemento | Ponto de partida | Pergunta |
|---|---|---|
| Autor | Para no corpo a corpo; costuma continuar com projéteis | A arma encontrou resistência? |
| Alvo | Para ou assume a pose de dor | Tem armadura, bloqueio ou invencibilidade? |
| Projétil | Some, atravessa ou fica preso | Ele existe depois do contato? |
| Outros inimigos e projéteis | Continuam em uma pausa local | Isso pune ou protege quem parou? |
| VFX do contato | Começa na hora, com relógio próprio | Se congelar no primeiro frame, dá para vê-lo? |
| Câmera | Usa o relógio da câmera | A imagem parece travada? |
| Som e vibração | Tempo real | Mudar o tom é intencional? |
| UI e menus | Relógio próprio | Dá para pausar durante o efeito? |
| Timers do jogo | Decida um por um | Cooldown, status, i-frames e combo param? |

Uma vibração visual pequena ajuda a pausa a não parecer travamento. A hurtbox não
deve acompanhá-la. Na coluna traduzida de Sakurai sobre *Smash*, ela diminui durante
a pausa, é horizontal no chão (para os pés não entrarem no cenário) e vertical no
ar. O autor vibra menos que o alvo, e a distância da câmera afeta a força.

## Implementação

```text
ao_confirmar_contato(c):
    se c.id já foi processado: retorna
    marcar c.id
    d = limitar(base + ganho * forca_normalizada, minimo, maximo)
    d = d * modificador_golpe * fator_repeticao(c.autor)
    autor.pausa = max(autor.pausa, d * escala_autor)   # usa a maior, não a soma
    alvo.pausa  = max(alvo.pausa,  d * escala_alvo)
    emitir_feedback(c)                                 # relógio próprio

a_cada_tick(dt):
    ler_input()                                        # também durante a pausa
    atualizar_buffer(regra_do_buffer, dt)
    para cada personagem:
        usado = min(personagem.pausa, dt)
        personagem.pausa -= usado
        simular(personagem, dt - usado)                # preserva o resto do tick
```

- Preservar o resto do tick mantém a duração. Em uma conta com 30, 60, 120 e 144
  passos por segundo, uma pausa de 0,07 s tirou sempre 0,07 s da simulação. Em uma
  engine, colisões e integração ainda podem mudar o resultado.
- Se a simulação só aceita **ticks inteiros**, arredonde a pausa ao criá-la, sempre
  da mesma forma. Não use `dt` parcial só em alguns sistemas.
- Em jogos determinísticos, tudo que altera uma pausa de regra precisa vir do estado
  da simulação. Opções locais e distância da câmera só mudam a parte visual.
- Calcule a duração antes da vibração para as duas acabarem juntas:
  `progresso = 1 - restante / total`. Se a pausa aumentar, atualize o total.

## Escala

O dano bruto pode enganar: em RPGs, ele cresce com o nível. Considere dano
relativo, tipo e carga do golpe, ponto fraco, massa e resultado. Limite os extremos
e teste a curva com **todos** os golpes. Uma curva linear pode deixar os comuns
parecidos e guardar a diferença para casos raros. Um crítico pode se destacar pela
pose e pelo som, sem uma pausa maior.

## Multi-hit e grupos

Em 60 ticks por segundo:
- Um golpe em 5 alvos, com 6 ticks por alvo, para **500 ms** se somar as pausas e
  **100 ms** se usar a maior.
- Um ataque de 8 acertos, com 4 ticks em cada, para cerca de **533 ms**, mesmo que
  cada acerto pareça leve.

Escolha uma pausa por ataque, uma pausa cheia só no primeiro ou no último acerto,
pausas internas leves ou um limite de `tempo_parado / janela`. Meça DPS, duração,
tempo sem controle e exposição a outros inimigos. Ao agrupar, preserve dano,
direção e número de acertos.

## Input e equilíbrio

Continue lendo botões apertados e soltos e a direção. O buffer pode seguir:

- **tempo real:** é simples, mas a pausa pode gastar a janela toda;
- **tempo do personagem:** guarda a intenção, mas pode executar um comando antigo;
- **regra mista:** aumenta a janela até um limite claro.

A pausa pode facilitar cancels, carga e mudança de direção. Em um caso simples, se o
autor para por `dA` e o alvo por `dV`, a vantagem do autor muda em **`dV - dA`**.
Revise também hitstun, blockstun, i-frames, projéteis e a punição por um terceiro
jogador. A coluna traduzida de Sakurai cita esse risco como motivo para limitar a
pausa em partidas com várias pessoas.

## Online: decisões de design

1. **Só visual:** as regras e a posição oficial continuam. Segure a pose e depois
   alcance o estado real. Se a pausa dura `d` e a recuperação dura `c`, a animação
   usa a velocidade `1 + d/c`. Com 50 e 100 ms, ela roda a **1,5×**. Limite a
   distância até a hitbox e não use isso em poses que orientam defesas precisas.
2. **Regra por personagem:** todos usam o mesmo início e duração. Revise ataques de
   terceiros e pausas em sequência.
3. **Pose mantida com movimento:** use pose, som e kick sem parar a posição. Pode
   servir para jogos rápidos ou com muita gente.

Nunca pare o mundo oficial por um golpe comum. Quem só assiste não deve perder o
controle. Se a confirmação chegar tarde, **não repita a pausa inteira**: corrija o
resultado de forma discreta. Em rollback, VFX e sons podem ser recriados ou divergir
um pouco, mas **as regras do jogo não podem**.

## Valores documentados

São exemplos para entender escala e contexto, **não padrões para copiar**. As
conversões para ms são contas.

| Jogo e contexto | Valor | Cuidado |
|---|---|---|
| *Nuclear Throne*, 30 FPS, 320×240 | 10–20 ms por acerto | Entrevista citada por terceiro. É menos que um frame de 33,3 ms, e a fonte não explica como foi feito |
| *Celeste*, código do jogador | `.05` no dash, com taxa de tempo acima de 0,25; `.1` em lançamento por explosão; `.05` ao sair do dream block; `.01` ao quebrar spinner | Nem toda pausa vem de um golpe. Esse arquivo não define a unidade nem o arredondamento |
| *Street Fighter II* antigos, 60 FPS | cerca de 14 frames (233 ms) em qualquer força | Medição da comunidade |
| Vários jogos de luta, 60 FPS | leve 9, médio 11, forte 13 frames (150, 183 e 217 ms) | Generalização da comunidade, sem amostra definida |
| Projétil em *Street Fighter IV*, 60 FPS | 8 frames (133 ms) | Comentário que cita um guia |
| *Guilty Gear Xrd -SIGN-* | leve 7, pesado cerca de 10 frames | Artigo sem método nem FPS. Só dá para converter se o FPS for conhecido |
| *Dragon Ball FighterZ*, ultimate do Goku | cerca de 1 s no alvo | Momento de cinema, não golpe comum; citado em um artigo |
| *Smash Ultimate*, fórmula básica sem spirits | `floor(dano × 0,65 + 6)` antes dos modificadores; 15% dá 15 frames (250 ms a 60 FPS) | Wiki da comunidade |
| Tetos em *Smash*, 60 FPS | 20 frames em Melee e 30 de Brawl em diante, com exceções (333 e 500 ms) | Wiki da comunidade |

- A mesma wiki diz que *Ultimate* reduz certas pausas, acima de 10 frames, com 3 ou
  mais jogadores: de 0,925 com 3 até 0,75 com 8. A fórmula completa não foi
  confirmada.
- A documentação do Workshop de *Rivals of Aether* separa a pausa base, o aumento
  pelo dano do alvo e uma pausa extra **só no alvo**, que pode ser negativa.
- O único teste de duração encontrado usou 0 a 0,7 s com 15 ou 16 pessoas por cena.
  Em duas cenas, as respostas agradáveis tiveram média de 0,37 e 0,39 s, e a fronteira
  com as desagradáveis ficou em 0,537 e 0,55 s. Uma terceira cena não permitiu
  calcular essa fronteira. As condições eram muito diferentes de um combate rápido.
  **Não use 0,4 s como valor ideal.**

## Testes

Teste 30, 60 e 120 FPS; 1, 5 e 20 alvos; multi-hit; morte durante a pausa; golpes
simultâneos; projétil; bloqueio; parry; input antes, durante e no último tick; menu;
câmera lenta; pausas sobrepostas; ataque de um terceiro; e contato repetido ou
atrasado pela rede.
