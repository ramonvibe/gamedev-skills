# Coyote time, buffer e interações

Onde não houver um jogo citado, trate como recomendação de engenharia. Não foi encontrado
um estudo que isole coyote ou buffer e defina uma duração ideal.

**Sumário:** coyote time · buffer · escolhas do buffer · pulo curto guardado · outras
ajudas · prioridade · interações · online · testes

## Coyote time

Aceita um pulo logo depois da **perda válida** do chão. É um direito de uso único.

Guarde `origem`, `velocidade_do_apoio`, `normal`, `tick_de_saida`, `tick_limite` e
`disponivel`. Crie o direito na passagem do chão para o ar. Remova-o ao pular, em
lançamentos, na morte, no teleporte e em certas trocas de estado. Defina também quando
o chão devolve o direito, para que ele não volte durante a decolagem.

**Ajuste três coisas juntas:**

1. **Distância extra:** `x_extra ≈ vx × T`. A velocidade muda o alcance da ajuda.
2. **Queda antes do pulo:** `queda = ½g·T²` e `vy = −gT`. Dobrar o tempo **quadruplica**
   a queda.
3. **Altura final:** trocar `vy` pelo impulso mantém o impulso, mas não recupera a
   altura perdida. **Não some** a uma velocidade de queda se a altura precisa ser
   constante. Reduzir a gravidade diminui a perda. Reposicionar o personagem elimina a
   perda, mas pode causar um salto visual ou atravessar algo.

Em *Psychonauts 2*, o coyote do chão dura 0,20 s. Nos primeiros 0,15 s, a gravidade cai
para 25% do padrão, então o pulo tardio começa quase na altura da borda. O sistema
também guarda ações de outros estados, como trilho e levitação. Um pulo na janela usa o
pulo **do estado anterior**, testado antes do novo estado.

**Tempo ou espaço?** Para erros de tempo, prefira tempo. Para alinhar colisão e arte,
prefira espaço. O efeito de uma janela espacial muda com a velocidade. Os 8 px extras
de *Canabalt*, sozinhos, equivalem a 80 ms a 100 px/s e 10 ms a 800 px/s.

**Pode prejudicar:** queda voluntária, stealth, velocidade alta com borda nítida,
knockback, piso destruído e pulo no ar que deveria ser guardado. Trate cada motivo de
saída separadamente.

## Buffer

Guarda um pedido enquanto a ação ainda não é possível. Não use só um booleano "apertou
pulo":

```text
ao_pressionar(acao):
    pedidos.adicionar(id, acao, tick, expira_em = tick + janela[acao],
                      direcao = congelar_se_preciso(acao),
                      contexto = filtros_de_validade(acao))

a_cada_tick, depois de atualizar os contatos:
    remover_expirados_ou_invalidos(pedidos)
    escolha = resolver(prioridade, recencia, contexto, direitos)
    se houver escolha:
        transacao:
            gastar_pedido(escolha.id)
            gastar_direito(escolha.direito)   # chão, coyote, parede, ar ou cancel
            remover_direitos_em_conflito()
            executar_uma_vez(escolha)
```

Guardar só o botão pode trocar a ação quando o contexto muda. A wiki de *Smash* descreve
um jab guardado que vira ataque aéreo porque o personagem deixou o chão. Uma análise da
demo de *Lies of P* mostra uma esquiva que saiu em outra direção.

## Escolhas do buffer

1. **Relógio:** com escala, sem escala ou real? Defina se ele para em hit stop, cutscene,
   menu e câmera lenta. Pausar a janela no hit stop mantém a chance de agir; deixá-la
   correr encurta essa chance.
2. **Início:** quando o botão é apertado, quando o jogo recebe o evento ou no tick? Use
   uma fila com horário. Consultar só o estado atual pode perder um toque curto.
3. **Toque, hold ou ambos?** Aceitar o toque perdoa o tempo. Exigir hold até o pouso
   evita um pulo tardio sem querer.
4. **Pedidos iguais:** troque pelo mais novo se for uma nova tentativa. Guarde vários só
   se o combo precisar e com limite. Filas longas executam intenções antigas.
5. **Pedidos diferentes:** primeiro, último, prioridade ou intenção mais específica. Use
   uma regra fixa para o mesmo tick, sem depender da ordem dos callbacks. Em *Brawl*, o
   primeiro costuma vencer. *Smash 4* usa prioridades. Para combate, Eric Williams
   recomenda poder trocar a ação guardada. São objetivos diferentes.
6. **Direção:** guarde no toque ou leia na execução. Na esquiva, o toque costuma
   representar melhor a intenção. Em ataques mirados, pode ser a mira atual.
7. **Limpeza:** morte, teleporte, menu, troca de personagem ou controle e perda de foco
   removem o que for inseguro. Ao voltar, um botão já pressionado **não** é um novo
   toque.

**Segurar não é o mesmo que buffer.** *Limbo*, por exemplo, repete o pulo cerca de
0,05 s após cada pouso se o botão continuar pressionado. *Super Meat Boy* exige soltar e
apertar de novo.

**Pode prejudicar:** combates com compromisso ou leitura, jogos de ritmo, ações
diferentes no mesmo botão, hitstun longo e latência variável.

## Pulo curto guardado

Se o botão foi solto antes do pouso, escolha:

| Regra | Efeito |
|---|---|
| **Pulo mínimo** | Respeita o toque; bom para precisão |
| **Pulo completo** | Perdoa mais, mas pode contrariar o toque |
| **Guardar a duração do hold** | É mais fiel e mais complexo; o arco ainda começa no pouso |

Se o botão continua pressionado, conte o hold **desde a decolagem**, e não desde o
toque, salvo decisão contrária. Senão, parte da altura se perde antes do pulo.

## Outras ajudas

- **Converter a ação:** em *Celeste*, se o jogador faz um climb jump e aperta para longe
  da parede em até 0,2 s, o jogo devolve a stamina e aplica a velocidade horizontal do
  wall jump. Devolva custo, converta e encerre a janela **em uma só transação**.
- **Guardar velocidade:** em *Celeste*, depois de bater na parede, a velocidade
  horizontal pode voltar se o caminho for liberado em 0,06 s e o sentido não mudar.
- **Repetir o estado anterior:** útil ao sair de trilhos, postes, plataformas e paredes.

## Prioridade

Exemplo, não ordem universal:

```text
morte ou bloqueio → ação explícita do contexto → pulo do chão
→ coyote → wall jump → pulo no ar
```

Se a parede está visível e o input aponta para fora dela, o wall jump pode vir antes do
coyote. Escolha pela intenção e documente a ordem.

## Interações

| Combinação | Falha comum | Regra e teste |
|---|---|---|
| Buffer + coyote | Pula no pouso e de novo com o coyote antigo | Um ID gera um pulo. Remova o coyote no pulo e na decolagem. Um **toque novo** precisa de outro direito |
| Coyote + pulo duplo | O pulo tardio gasta a carga no ar | Na janela, gaste o direito do chão; depois, o do ar. Confira a carga em cada limite |
| Buffer + pulo duplo | O jogador quer pular ao pousar, mas usa o pulo no ar na hora | **O buffer não prevê o futuro.** Escolha usar na hora, prever um pouso em poucos ticks ou diferenciar toque e hold |
| Buffer + altura variável | Toque vira pulo completo, ou o corte some | Escolha uma regra da seção anterior; solte antes, durante e após o pouso |
| Coyote + parede | Sai o pulo errado | Use contato, direção e tempo; teste a quina em que os dois valem |
| Coyote + plataforma atravessável | Descer vira pulo | A queda voluntária não cria direito |
| Coyote + plataforma móvel | Velocidade antiga, dobrada ou errada | Guarde origem, velocidade, tick e limite; aplique uma vez |
| Buffer + plataforma | Pula ao tocar por um tick | Exija contato válido, não toque lateral ou sobreposição |
| Correção de canto + coyote | A correção cria chão e devolve o coyote | Só crie em uma transição válida, nunca na subida |
| Correção + dash | Distância extra ou dash cancelado | Separe os deslocamentos, limite por ação e use colisão varrida |
| Snap + correção | Os ajustes competem ou se somam | Uma decisão por tick, limite total e novos contatos depois |
| Atração + buffer | A ação guardada muda de alvo | Trave ou revalide o alvo; teste morte, obstáculo e troca |
| Degrau + pulo | O degrau prende, aumenta ou cancela o pulo | Sem degrau na subida, salvo exceção clara |
| Ground snap + pulo ou rampa | O personagem volta ao chão | Desligue até separação, novo contato ou prazo, conforme a física |
| Hit stop + janela | A janela congela ou nunca termina | Defina o relógio, a pausa e o limite de cada uma |
| Direção guardada + cancel | A esquiva vai para o lado errado | Regra por ação; teste stick neutro, trocado e câmera girando |
| Troca de estado + conversão | O custo ou a ação acontece duas vezes | Transação única; recuse a repetição |
| Assistência + rede | Cliente e servidor gastam direitos diferentes | Mesmos ticks, IDs e prioridades; repetir não pode gastar de novo |

Uma combinação pode criar uma técnica. No código publicado de *Celeste*, um pulo com
coyote durante um dash horizontal ativa o super jump. Decida se técnicas assim fazem
parte do **seu** jogo e teste-as; não as trate como obrigatórias.

## Online

- Use o mesmo tick, ID, janela e prioridade no cliente e no servidor. Uma mensagem
  repetida não pode gastar outro direito.
- O servidor decide se o direito era válido, com uma tolerância limitada. Não aceite a
  posição nem a afirmação do cliente de que houve uma ajuda.
- Teste primeiro sem atraso. Depois, adicione latência, jitter e perda, um por vez.

## Testes

Para uma janela que aceita `N` ticks, defina **como conta o primeiro tick**. Depois:

1. Para coyote, teste o input de −1 a N+1 ticks da saída. Para buffer, teste a mesma
   faixa antes da liberação e também depois dela.
2. Repita em várias velocidades, FPS irregular e fases do tick; em rampas, plataformas
   atravessáveis e móveis; após knockback e com pulo duplo.
3. Teste toque, hold e soltura, vários comandos no mesmo tick, ação cancelada, hit stop,
   troca de direção e perda de foco.
4. Registre aceite ou recusa, origem, altura, distância extra, cargas, ID do pedido e
   do direito. **Cada ID pode gerar no máximo uma ação.**
5. Compare toques recuperados com ações que **ninguém quis fazer**. Medir só o sucesso
   favorece janelas longas demais.
6. No playtest, pergunte sobre justiça e controle **antes** de contar que há uma ajuda.

Um timer de 0,1 s a 60 Hz pode aceitar 5 ou 6 updates. O resultado depende de o timer ser
reduzido antes ou depois do teste, do valor exato de `dt` e do arredondamento. Prefira
ticks inteiros com início, fim e ordem definidos.
