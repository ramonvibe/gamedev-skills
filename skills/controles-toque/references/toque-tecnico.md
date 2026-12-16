# Toque: layout, medidas, posse e gestos

Use ao posicionar controles virtuais, escolher tamanhos, implementar multitouch e
gestos ou testar no aparelho.

**Sumário:** estudos · tipos de stick · câmera por arrasto · medidas físicas · polegares
e safe areas · posse multitouch · gestos · menos controles · conforto · sintomas e testes

## Estudos (compare só dentro da tarefa testada)

| Estudo | Resultado | Por que não generalizar |
|---|---|---|
| Zaman 2010, 12 pessoas | Botões virtuais do iPhone: 150% mais mortes; DS 42% mais rápido | Aparelhos antigos e diferentes |
| Baldauf 2015 | Stick flutuante reduziu olhadas ao telefone; D-pad e joystick favoreceram drift do polegar; tilt não foi preciso | O jogo estava em outra tela |
| Teather 2017, dual-stick | Toque foi melhor; mirar por inclinação atrapalhou a navegação | Um jogo |
| HCII 2022, 12 pessoas | Botões reduziram o desvio da rota em 84-95% contra joysticks virtuais; tilt foi preferido | Tarefa, conforto e preferência divergem |
| Teather e MacKenzie 2014 | Controle por **posição** permitiu chegar ao dobro do nível; por **velocidade**, ~40% mais erros | Jogo tipo Pong; apoia câmera por arrasto só por analogia |

## Tipos de stick

| Tipo | Base | Ajuda | Custo |
|---|---|---|---|
| Fixo | Visível e fixa | Previsível, fácil de explicar | O polegar perde o centro sem tato |
| Flutuante | Nasce onde o dedo toca; fica até soltar | Não exige acertar o centro | Pode nascer perto da borda |
| Que segue | Como flutuante, mas a base segue após um raio | Polegar não sai do alcance; reverter é fácil | Perde memória de distância; seguir cedo parece drift |

- Base que segue: se `d = |p - base| > R`, então `base = p - normalizar(p - base) · R`,
  com `R` em unidades físicas.
- Dead zone interna pelo tremor e pela intenção (não há ruído de potenciômetro).
- Não há comparação direta publicada entre os três tipos.

## Câmera por arrasto

- `Δgraus = Δmm × graus_por_mm`, sem dt. Some todas as amostras do movimento.
- Primeiro contato é origem, **sem salto**. Um slop pequeno separa tap de câmera, mas
  atrasa o início; ao passar dele, ignore o acumulado ou comece suave.
- Aceleração de swipe reduz previsibilidade. Inércia depois de soltar não serve como
  padrão de mira; pode servir num mapa.

## Medidas físicas

- `mm = px / ppi_físico × 25,4`. Nominalmente 48 dp ≈ 7,6 mm, mas o Google associa
  48 dp a ~9 mm e recomenda 7-10 mm: densidade lógica não é física.
- 44 pt ≈ 7,3 mm em tela 3× de 460 ppi; ≈ 8,5 mm em 2× de 264 ppi (cálculos
  hipotéticos).
- Parhi, Karlson e Bederson (20 destros, polegar, aparelho de 3,5"): recomendaram
  **9,2 mm** isolado e **9,6 mm** em série. Erro parou de cair a partir de 9,6 e 7,7
  mm, mas alvos maiores seguiram mais rápidos. Não simula dois polegares em landscape.
- NN/g arredonda para pelo menos 1 × 1 cm. O "fat finger" não explica tudo: postura e
  pessoa explicam boa parte do erro, e mira pelo topo do dedo cria parallax.
- Não use a largura da tela para dimensionar: botões ficam enormes no tablet e
  minúsculos no celular.
- Espaçamento reduz toques vizinhos errados, mas aumenta a distância. Áreas
  sobrepostas precisam de regra (prioridade ou distância ao centro), não da ordem de
  desenho. Ações destrutivas longe das frequentes.

## Polegares e safe areas

- Apple: movimento à esquerda, câmera à direita, maiores áreas possíveis; botões
  frequentes perto dos polegares mas **fora das áreas de movimento e câmera**; menus
  no topo; ações simultâneas em **lados opostos**; brilho de press fora do dedo.
- Alcance, visibilidade e conforto são diferentes: um botão alcançável pode esconder o
  alvo. Afaste mira e informação crítica dos polegares.
- Mapeie mãos grandes e pequenas, canhotos, grips, tamanhos e orientação. Zonas
  "fáceis" são distribuições, não um arco universal.
- Teste notch, indicador de Home, gesto de voltar, rotação, janela e tela dividida.

## Posse multitouch

```text
no down(id, p):
  dono[id] = alvo exclusivo mais específico; se nenhum, zona válida que contém p
  dono[id].iniciar(id, p)
no move(id, p):
  dono[id].atualizar(id, p)          # não procura outro alvo
no up(id, p):
  dono[id].finalizar(id, p); remover dono[id]
no cancel(id ou todos):
  dono[id].cancelar(id); remover dono[id]   # nunca chama finalizar
```

- No Android, o **índice** do dedo pode mudar; o **ID** permanece enquanto ele estiver
  ativo. IDs são reutilizados depois do up. CANCEL encerra o gesto de **todos**.
- Down com ID ainda ativo: cancele o estado antigo antes. Ignore MOVE de ID
  desconhecido.
- Defina quantos dedos cada controle aceita. Um segundo dedo no stick não muda o dono
  em silêncio.
- Toque começou na UI e terminou no jogo: continua da UI. Começou no mundo e terminou
  num botão: não pressiona, salvo slide-to-press intencional. Tap da UI não atravessa
  para o jogo.

## Gestos

| Gesto | Condição | Conflito | Regra possível |
|---|---|---|---|
| Tap | Movimento abaixo do slop | Vira drag ou hold | Confirma no up se for exclusivo |
| Double tap | Dois taps próximos | Single espera | Single imediato e segundo aditivo |
| Hold | Duração mínima, pouco movimento | Espera o limiar | Mostrar progresso; mover cancela |
| Drag | Deslocamento acima do slop | Começa tarde | Dono fixo; sem salto |
| Swipe | Direção e velocidade em unidades físicas | Só se conhece depois de parte do gesto | Hysteresis angular; velocidade em janela de tempo curta |
| Pinch | Dois IDs e mudança de distância | Disputa com pan e dois controles | Área ou modo reservado; ao soltar um dedo, novo pan sem salto |

- **Slop em mm**, validado em aparelhos e pessoas. Os valores do Android (touch slop 8
  dp, long press 400 ms, double tap 300 ms) são para UI, não para jogos.
- Ordem comum: UI modal e sistema → controles com dono → gestos do jogo → fundo. Ao
  escolher um dono, cancele os demais sem efeitos.

## Menos controles

- Faça a linha do tempo da pior luta ou manobra e veja quais dedos estão livres.
- Alternativas: botão que também arrasta a mira, auto-fire com opção manual, autorun,
  andar/correr pela inclinação do stick, menus contextuais, selecionar e depois
  posicionar, tap-to-move, toque direto, pausa tática, fases mais tolerantes. **Adapte
  mecânica, câmera e fases, não só o HUD.**
- Apple (WWDC 2026): agrupar controles, deixar o centro livre, usar áreas de meia tela,
  combinar L1+R1, hold-drag-release para mirar e atirar, remover controles
  indisponíveis.
- Automação muda quem decide: documente gatilho, atraso, exceções e como retomar o
  controle; teste equilíbrio. Não há estudo controlado de auto-fire.

## Conforto

- Em 12 pessoas jogando um jogo de swipe por 30 min, sinais de fadiga muscular no
  polegar apareceram aos 10-20 min e o desconforto aumentou aos 30. Estudo curto, de
  um jogo: não prova lesão nem limite seguro.
- Meça alcance extremo, movimentos por minuto, hold contínuo e mudança de grip.
  Ofereça auto-repeat, hold ou toggle e pausas. Trocar tap por hold longo só troca a
  carga.
- Teste pelo menos a duração normal de sessão; registre desconforto por região; tenha
  critério para parar se houver dor. Não diagnostique lesões.

## Sintomas e testes

| Sintoma | Causa | Teste |
|---|---|---|
| Toque erra botão | Tamanho, oclusão, grip, áreas sobrepostas | Overlay de contatos e áreas em mm; pedir o alvo antes do tap |
| Stick ou toque preso | Índice em vez de ID, dono perdido, CANCEL ignorado | Dois dedos em várias ordens; interromper com ligação e rotação |
| Tap vira drag | Slop em px ou hold concorrente | Tempo e caminho em mm em vários aparelhos |
| Swipe do sistema rouba | Controle na borda | Gestos lentos e rápidos em cada borda |

Regressão: todas as ordens de dois dedos, IDs reutilizados, saída da área, pinch para
pan, CANCEL, segundo plano, rotação e telas de densidades diferentes. Depois do cancel,
nenhuma ação, dono ou estado pressionado pode restar.
