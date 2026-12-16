# Som, sincronia e háptica

**Sumário:** partes do som · variação e tom · vozes, ducking e silêncio · sincronia ·
peso e material · intenção háptica · hardware e plataformas · mistura e padrões ·
gatilhos · latência, uso e alternativas

## Partes do som

- **Transient:** marca o contato. Tire o silêncio do início do arquivo. Veja se a
  compressão ou a falta de vozes esconde o ataque.
- **Body:** mostra massa, material e intensidade. Só aumentar os graves não garante
  peso, porque alto-falantes pequenos podem não tocá-los. Teste harmônicos, duração e
  contraste.
- **Tail:** mostra espaço e consequência. Encurte em ações repetidas, mas não antes
  que um sinal essencial possa ser entendido.

Um audio designer descreve um golpe pesado como *whoosh*, queda breve do som e
impacto. A preparação e o contraste reforçam a força. Só use a queda se ela **não
atrasar a resposta**.

## Variação e tom

Até um som bom cansa depois de horas. Evite repetir a última amostra, mas preserve o
que identifica o evento:

```text
escolher_amostra(tipo):
    candidatas = amostras[tipo]
    se há mais de uma: tirar ultima[tipo]
    escolhida = sortear(candidatas)
    ultima[tipo] = escolhida
```

- Varie mais o body e a textura que o ataque. Um aviso essencial pode precisar de um
  som estável.
- Use material, força e contexto antes de variações aleatórias. Mudanças grandes de
  tom ou volume podem alterar o peso ou a importância percebidos.
- Para subir `n` semitons, use `2^(n/12)`. Um semitom é cerca de 1,05946×. Uma escala
  musical evita notas dissonantes, enquanto semitons seguidos aumentam a tensão.
  Defina um teto, uma volta ou uma troca de timbre. Ao perder a cadeia, zere o tom e
  mostre que ela acabou.
- Se o tom muda pela velocidade, um som mais agudo também fica **mais curto**. Mudar
  o tom sem mudar a duração pode criar ruídos ou atraso.
- A equipe de *Peggle Blast* reutilizou um som com tom crescente para variar sem
  novos arquivos. Todo o áudio precisava caber em 5 MB, e o jogo saiu com 1,3 MB de
  efeitos e 3,5 MB de música. Em terror ou narrativa, um tom crescente pode parecer
  uma recompensa fora de hora.

## Vozes, ducking e silêncio

- Considere perigo, autoria, urgência e se o sinal é essencial. Só depois veja volume
  e distância. **O som mais alto nem sempre é o mais importante.** Segundo uma matéria
  sobre a palestra da equipe, *Overwatch* estima ameaças por distância e por quem
  olha para o jogador ou atira nele. Depois, destaca as maiores e reduz as outras.
- Use limites gerais e por tipo e reserve vozes para avisos. Para liberar espaço,
  prefira cortar *tails* antigas. Cortar o ataque faz parecer que o golpe falhou.
- Ao agrupar sons iguais no mesmo tick, não some tudo no volume máximo. Use um
  conjunto controlado que ainda mostre a quantidade.
- **Ducking** abre espaço, mas não deve pulsar a cada tiro. Agrupe eventos e ajuste
  entrada, redução e retorno. Não abaixe falas ou ameaças para destacar uma moeda.
- **Silêncio** pode criar contraste ou tensão. Se esconder uma ação essencial, mostre
  outro sinal. Em *Limbo*, o foley do menino recebe destaque. Os passos baixam no
  movimento contínuo e voltam quando ele para, com variação total de cerca de 15 dB.

## Sincronia

Meça do contato **na tela** até o som **no fone ou alto-falante**, não até a chamada
da API. TV, Bluetooth, mixer e sistema acrescentam atraso. Meça a média e a variação.

Nos exemplos abaixo, **negativo significa que o som vem antes**. Nenhum número é um
limite para golpes em jogos:

| Fonte | Resultado | Limite |
|---|---|---|
| ITU-R BT.1359-1 (1998), ver TV | Percebido com som 45 ms antes ou 125 ms depois; aceitável até 90 ms antes ou 185 ms depois, em média | A norma usa o **sinal oposto** e não trata de controles |
| Love et al. (2013), 28 pessoas, julgar sincronia | O ponto médio ficou em +20 a +87 ms: +38 com flash e bateria, +70 com movimento de baterista. A janela calculada foi de 128 a 207 ms | O ponto médio **não é atraso ideal** e a janela não é um limite fixo |
| Mesmo estudo, dizer o que veio primeiro | Pontos médios de −43 a −95 ms. Foram excluídos 100% dos dados em flash e bateria e 67,9% no baterista | É outra tarefa, com resultado bem diferente |
| Kaaresoja et al. (2014), botões de celular | A sincronia percebida teve pico em 5 ms no tato, 19 ms no som e 32 ms na imagem após o toque. A qualidade caiu entre 70 e 100 ms no tato e no som, e entre 100 e 150 ms na imagem | Só o resumo foi lido. Vale para botões de toque |
| Kaaresoja (2016), tese | Faixas recomendadas: 5–50 ms no tato, 20–70 ms no som e 30–85 ms na imagem | Só o resumo foi lido. Combinar canais muda os valores |

Em contatos interativos, **não adicione atraso de propósito** por causa desses dados.
Um atraso estável pode incomodar menos que um variável, mas isso não foi confirmado
em jogos. Em jogos de ritmo, use o relógio do áudio e calibre imagem, som e input
separadamente. Mudar só a apresentação não deve alterar o julgamento.

## Peso e material

- Em um resumo de 2018, objetos com som agudo pareceram mais leves que com som grave,
  e o volume não mudou o peso percebido. Uma revisão parece discordar sobre o volume.
  **O conflito não foi resolvido**, e o estudo não foi feito com jogos.
- Com retorno de força, sons mais agudos ou com decay mais curto tenderam a parecer
  mais rígidos. Um dos experimentos teve só 8 pessoas. Em superfícies macias, sons de
  contato de objetos rígidos não mudaram a percepção. Com toque, houve também um
  resultado oposto: superfícies com som de metal modificado pareceram mais macias.
- Use agudo e curto para algo leve ou rígido, e grave e longo para algo grande, apenas
  como **hipóteses para testar**. A imagem, o material e o toque podem inverter a
  impressão.
- Para testar peso ou resposta, troque **só o som**. Pergunte separadamente sobre
  rapidez, força, peso e clareza.

## Intenção háptica

Projete a intenção, não só `motor = 0,7`, e adapte-a a cada aparelho:

| Intenção | Motores rápidos | Dois motores de rumble | Sem háptica |
|---|---|---|---|
| Clique | Pulso curto e nítido | Pulso curto de alta frequência, **se testado**; nada pode ser melhor | Som seco e mudança visual |
| Pancada | Pulso e corpo que diminui | Baixa frequência com um pouco de alta | Pose, som e forma no contato |
| Recuo | Pulso curto e direcional | Pulso curto nos dois motores | Arma e som |
| Textura | Pulsos ou forma de onda | Pulsos espaçados | Som, partículas e animação |
| Aviso | Ritmo próprio e curto | **Ritmo**, não só força | Ícone ou forma e som |
| Tensão | Cresce com pausas e limite | Cresce de forma simples | Pose, som e progresso |

Baixa e alta frequência **não são um equalizador**, e nem todo controle permite
escolher a frequência real. Copiar os mesmos valores não gera a mesma sensação. Se um
pulso for mais curto que a resposta do motor, alongá-lo pode virar zumbido. Teste
overdrive e frenagem, se disponíveis, outro efeito ou nenhum.

## Hardware e plataformas

São contratos e relatos de cada fonte, **não padrões para outros aparelhos**. Confira
a documentação da plataforma do projeto:

- **XInput:** o motor esquerdo tem baixa frequência, e o direito, alta. Cada um recebe
  de 0 a 65.535.
- **Motores:** um texto da TI de 2012 cita 50–100 ms para ERM, 40–60 ms para LRA e
  normalmente menos de 15 ms para piezo. Outro, de 2016, cita 20–50 ms para ERM e
  cerca de 10 ms para LRA, mesmo com overdrive. As condições são diferentes, e o
  texto de 2012 promove piezo. **Meça o aparelho real.**
- **LRA:** pode levar até 300 ms para parar. A frenagem ativa pode reduzir isso para
  cerca de 10 ms. Ele funciona melhor perto da ressonância: um exemplo da TI usa cerca
  de 175 Hz, mas o valor varia.
- **Apple:** o Core Haptics usa pulsos *transient* e *continuous*, com intensidade e
  nitidez. Um evento contínuo vai até 30 s, que é um limite, **não uma recomendação**.
  Confira o suporte e trate paradas e reinícios do motor. A vibração pode afetar
  câmera, giroscópio e microfone. Precisa ser opcional e ter causa clara.
- **Android:** para eventos frequentes, recomenda vibração bem sutil. Separa efeitos
  *clear*, *rich* e *buzzy*. Para retorno ao toque, prefere **nada** a *buzzy*;
  alertas podem ser uma exceção. *Rich* precisa de alternativa. Para um **clique de
  tecla**, sugere 10–20 ms. Depois de um sinal de 20 ms, o motor ainda pode vibrar
  por 20–50 ms.
- ***Returnal* no DualSense:** a equipe tratou a háptica de modo parecido com áudio e
  reservou os efeitos mais fortes para ameaças e armas maiores. O dash vai para um
  lado do controle, e o pouso varia com a força. O aviso do tiro alternativo também
  usa imagem e som. É um relato de desenvolvedores, não documentação técnica. Não foi
  encontrada documentação técnica pública do DualSense.

## Mistura e padrões

```text
renderizar_haptica(dt):
    remover eventos encerrados
    saida = ZERO
    para cada evento, por prioridade:
        intensidade = envelope(evento.ataque, evento.corpo, evento.queda)
        sinal = adaptar_ao_aparelho(evento.intencao, intensidade)
        saida = misturar_com_limite(saida, sinal)
    enviar(saida * ajuste_usuario) se mudou ou se a API pede renovação

ao pausar, perder o foco ou desconectar:
    limpar eventos e enviar zero, se o aparelho ainda existir
```

- Priorize aviso essencial, depois evento do jogador e por fim ambiente. Um pulso
  curto pode abrir espaço em uma textura contínua.
- Use o mesmo evento e início do som, mas crie envelopes separados. O som pode
  continuar depois que a vibração parar. Converter áudio direto em vibração pode levar
  música e fala junto. Filtre e revise.
- Comece com poucos padrões e ensine cada um com imagem e som. Dê **ritmos**
  diferentes, não só forças. Em um estudo de laboratório, nove padrões tiveram cerca
  de 71% de reconhecimento: 93% para ritmo e 80% para aspereza. O total apareceu
  também em outro artigo, mas os valores por fator vêm só de um trecho de busca. **Não
  espere a mesma taxa em combate.** Adicionar a posição reduziu o reconhecimento.
- Teste quais padrões são confundidos, inclusive em movimento e com controles
  diferentes. Não dê vantagem competitiva por uma diferença sutil na vibração.

## Gatilhos adaptativos

Separe **resistência**, **vibração no gatilho** e **vibração no corpo**. Um aparelho
pode ter só uma delas. Em *Returnal*, meio curso foca a mira e o curso completo ativa
o tiro alternativo. Se a resistência separar ações, ofereça outro mapeamento, mostre
a posição e permita calibrar. Evite força constante e tiros repetidos contra
resistência alta. Ao trocar de arma, recarregar, pausar, morrer ou desconectar,
retire a resistência. Teste trocas no meio do curso, porque elas podem disparar sem
querer.

## Latência, uso e alternativas

- Meça do contato ou input até o **movimento físico** com um acelerômetro. Registre
  motor, controle, conexão, modo de energia, firmware e tela. Separe começo, pico e
  parada.
- Para comparar versões, meça o tempo ativo por minuto e a soma de
  `intensidade × tempo`. **Isso não mede energia.** Teste a bateria em aparelhos e
  sessões iguais. Segundo a TI, motores ERM usados com frequência, como em jogos,
  gastam a bateria rápido. Peça feedback depois de uma sessão longa.
- Veja o que o aparelho permite e desça de nível: *rich* → *clear* → rumble ajustado →
  nenhum. **Não use zumbido só para ter vibração.** Mantenha imagem e som e avise na
  UI se o aparelho não tiver suporte.
