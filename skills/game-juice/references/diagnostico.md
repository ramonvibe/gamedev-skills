# Diagnóstico, medição e comparação

**Sumário:** ordem · sintomas e testes · registro de eventos · medição física · o que
precisa de jogadores · comparação de versões · testes rápidos

## Ordem

Corrija nesta ordem: **evento → latência → pose e hitbox → sinal essencial → reação e
som → câmera e vibração → depois → intensidade**. Aumentar a intensidade cedo pode
esconder a causa. Mude uma coisa por vez e use a mesma cena.

## Sintomas e testes

| Sintoma | Causas possíveis | Teste que separa as causas | Meça |
|---|---|---|---|
| **Golpe fraco** | Pose ou reação ruim, som sem ataque, evento errado, intensidade já no máximo | Só pose; + reação; + som; + pausa. Compare sozinho e em combate | Confirmação, duração, deslocamento e pico do som |
| **Resposta lenta ou "mole"** | Input ou imagem atrasados, antecipação, fila de animação, easing ou pausa longa | Sem decoração, grave do botão à primeira mudança. Depois, tire antecipação e easing separadamente | Média, mediana, p95, p99 e variação |
| **Poluição visual** | Pouco contraste, efeitos cobrindo a ação ou com a mesma força | Veja só o sinal essencial, troque o fundo e desligue uma camada por vez | Área coberta, overdraw, tempo visível e erros |
| **Cansaço** | Repetição, pouca variação, volume, brilho ou vibração longa | Compare 1 minuto e uma sessão longa. Teste força e frequência separadas | Eventos por minuto e tempo ativo |
| **Náusea ou tontura** | Shake, rotação, FOV, bob, câmera automática ou frames irregulares | **Pare se houver sintoma.** Compare opções conservadoras, sem tentar causar mal-estar | Amplitude, velocidade e aceleração angular, FPS e ritmo dos frames |
| **Fora de sincronia** | Evento errado, silêncio no áudio, fila, motor lento, Bluetooth, TV ou relógio parado | Faça um contato simples com imagem, clique e pulso. Troque uma saída por vez | Atraso e variação de cada saída desde `t0` |
| **Efeito ausente ou repetido** | Filtro, colisão perdida, falta de vagas, morte ou confirmação online | Siga o ID: criado → confirmado → pedido → iniciado. Force muitos contatos e uma morte no mesmo tick | Perdas, motivos, repetições e atraso |
| **Pico no tempo de frame** | Criação, shader novo, overdraw, física, áudio ou memória | No mesmo replay: sem efeitos, só partículas, sem overdraw, com pool e após preparação | p50, p95, p99, pico, CPU, GPU e memória |
| **Mira errada** | Retícula e tiro separados, recoil real, FOV ou câmera atrasada | Com e sem shake, depois sem recoil, em vários FOVs | Erro em pixels e graus e taxa de acerto |
| **Hit stop parece travamento** | Pausa global, queda de FPS, áudio parado ou pausa longa | Compare pausa global e por personagem. Junte o gráfico de frames ao tempo da pausa | Ticks parados, frames e relógios |
| **Câmera não volta** | Shake salvo na base, kick preso ou troca de câmera | Com o alvo parado, some efeitos, zere tudo e compare as poses | Diferença final até a base |
| **Vibração presa** | Falta enviar zero, evento sem fim, pausa ou desconexão | Pause, morra, troque e desconecte em cada fase | Saída depois de cada evento |

Peso, clareza, resposta percebida, cansaço e conforto precisam de jogadores. Perdas,
duplicações, tempos, diferença da câmera e picos podem ser encontrados sem opinião.
Para saber se uma falha foi percebida, pergunte a quem jogou.

## Registro de eventos

```text
evento_id, seed, t_input, tick_contato, t_contato,
estado: previsto | confirmado | rejeitado,
t_pedido[canal], t_iniciado[canal], motivo_descarte[canal],
pausa_autor, pausa_alvo, frame_ms_cpu, frame_ms_gpu
```

Registre se cada canal foi pedido, iniciado, agrupado ou descartado. **O retorno da
função de som não prova que o áudio saiu.** Logs também não medem tela, fone ou motor.
Use IDs sem dados pessoais e guarde só o necessário. Compare o tempo de frame com o
registro ligado e desligado.

## Medição física

- Grave o botão ou um LED ligado ao input, a imagem, o som e, se houver vibração, um
  acelerômetro. Faça vários contatos.
- Use um sinal comum para alinhar os aparelhos. Gravações separadas não começam
  sincronizadas, e o celular pode ter atraso entre câmera e microfone.
- A 240 FPS, há um quadro a cada **4,17 ms** aproximadamente. Uma tela de 60 Hz
  atualiza a cada **16,7 ms** e pode mudar em partes. **Nenhum dos dois é a margem de
  erro total.**
- Informe mediana, p95 e variação, não só o melhor resultado. Inclua aparelho, tela,
  modo, taxa, conexão, áudio, controle e versão.

## O que precisa de jogadores

| Medição técnica | Desempenho da pessoa | Experiência relatada |
|---|---|---|
| Latência e variação | Tempo de reação | Peso e satisfação |
| Eventos perdidos ou repetidos | Acertos e reconhecimento | Clareza percebida |
| Duração e intervalos | Tempo para ver uma ameaça | Justiça, controle e competência |
| FPS, frames, CPU, GPU e memória | Erros e escolhas seguintes | Preferência e cansaço |
| Movimento e retorno da câmera | Desempenho com vários alvos | Conforto, dor e náusea |
| Área do flash, luminância e cobertura | Opções usadas, no contexto | Combinação com o estilo |

As duas primeiras colunas não provam que o jogo ficou melhor. As pessoas podem
preferir uma versão que piora o desempenho ou o conforto. Tempo de jogo também não
prova diversão.

## Comparação de versões

1. Faça **uma pergunta**, como "as pessoas distinguem acerto e bloqueio mais rápido
   sem piorar a mira?". Antes do teste, escolha a medida, a menor diferença útil e os
   critérios de exclusão.
2. Congele mapa, seed, armas, dificuldade, posição, FPS e hardware. Um replay serve
   para imagem, som e tempo, mas **não mede a resposta do controle**.
3. Teste a apresentação separada das regras. Com hit stop, knockback, recoil real ou
   cancels, compare também DPS, vantagem, input e tempo.
4. Comece com uma base simples em que o evento ainda seja entendido. Retirar toda
   confirmação cria uma comparação injusta.
5. **Adicione uma camada por vez** à base: pose, som, partículas, câmera, vibração e
   pausa. Isso mostra cada uma sozinha.
6. **Tire uma por vez** da versão completa. Isso mostra o que ela faz no conjunto. O
   resultado pode ser diferente.
7. Se duas camadas podem se afetar, use um teste 2×2, como shake baixo ou alto e
   partículas baixas ou altas. Com `k` camadas, há `2^k` combinações. Teste só as
   plausíveis.
8. Iguale volume e brilho, a menos que sejam a pergunta. A versão mais alta ou clara
   pode ganhar só por isso.
9. Se cada pessoa testar várias versões, mude a ordem e faça pausas. Se uma versão
   afetar a seguinte, use grupos diferentes.
10. Esconda nomes como "nova" e "premium". Se as pessoas ainda notarem a diferença,
    como em pausas e vibração, registre isso.
11. Teste contato isolado, sequência, grupo, aviso, mira e sessão longa. Inclua
    novatos, experientes, pessoas que usam opções de acessibilidade e aparelhos reais.
12. Pergunte **o que aconteceu antes de mostrar a resposta**. Depois, faça perguntas
    separadas: quem causou, foi imediato, pareceu pesado, atrapalhou, cansou e qual a
    pessoa prefere?
13. Mostre amostra, resultado, variação, intervalo e falhas. Poucas pessoas podem
    achar um problema grave, mas não provam uma preferência geral. **Sem diferença
    significativa não quer dizer igual.**
14. Repita em outra cena antes de generalizar e teste o pior caso na versão final.

Não existe um tamanho de amostra para todos os testes. Ele depende da variação, do
tipo de teste e da menor diferença útil. Este protocolo e a tabela de sintomas reúnem
boas práticas e inferências, **não um teste padrão validado**.

## Testes rápidos

- **Mudo, sem vibração e sem cor:** ainda dá para distinguir os eventos?
- **Um frame:** o contato está claro?
- **Câmera lenta e 30 FPS:** algo muda de ordem, dura mais ou some?
- **Vinte alvos:** o mais importante continua visível?
- **Dez minutos:** algum canal virou ruído?
- **Tudo em 0%:** ainda dá para entender e jogar?
- **Pausa, troca de cena e desconexão:** tudo volta ao normal?
