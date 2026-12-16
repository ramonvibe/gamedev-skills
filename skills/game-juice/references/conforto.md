# Conforto: flashes, movimento e vibração

Use ao criar ou mudar flashes, movimento de tela ou vibração. Isto cobre **o efeito**,
não a acessibilidade do jogo inteiro.

**Sumário:** opções mínimas · flashes: WCAG · área do flash · Xbox · como avaliar ·
movimento e vibração

## Opções mínimas

- **Shake:** 0 a 100%.
- **Flashes:** reduza intensidade, área e frequência. **O padrão também precisa ser
  seguro**; não deixe a proteção escondida em uma opção.
- **Movimento reduzido:** desligue shake, bob, sway, mudanças de FOV, zoom e
  animações grandes de UI. Mantenha a informação e o tempo de resposta.
- **Vibração:** desligar e ajustar a força. Separe vibração e resistência dos
  gatilhos, se houver suporte.
- **Efeitos de tela, motion blur e números de dano:** controles separados.
- **Áudio:** volumes separados e uma alternativa visual para avisos essenciais.

Regras:

1. Mostre as opções **antes** da primeira cena intensa. Aplique na hora e salve.
   Respeite o ajuste do sistema quando houver, mas também permita escolher no jogo.
2. **0% é zero** também em cutscenes, armas, veículos e kicks direcionais.
3. Reduzir um efeito não pode remover o único aviso de perigo. **Não troque movimento
   por mais flash ou vibração.** Use forma, som ou uma mudança parada.
4. Todo evento essencial precisa de **dois canais independentes e disponíveis no
   aparelho**. Cor e brilho são ambos visuais. Um controle sem vibração não oferece
   esse canal. Se a pessoa desligar um canal, respeite e use outro.
5. Uma opção de conforto não deve mudar hit stop, recoil real, hitbox ou dificuldade
   sem avisar. Se mudar, explique e teste o equilíbrio.

## Flashes: WCAG 2.2

A WCAG foi feita para a **web**. Em jogos, use-a como referência verificável junto com
as regras da plataforma. Os textos foram conferidos no W3C em 01/12/2026.

**SC 2.3.1 (nível A)** passa se **qualquer uma** destas condições for verdadeira:

1. há no máximo **3 flashes gerais e/ou 3 flashes vermelhos** em **qualquer** período
   de 1 segundo; **ou**
2. a área somada dos flashes simultâneos ocupa no máximo **0,006 esterradiano** em
   **qualquer** campo visual de 10° na tela, a uma distância comum. Isso é **25%**
   desse campo.

- **Flash geral:** duas mudanças opostas de luminância relativa. Cada uma muda pelo
  menos **10% do máximo (1,0)**, e a imagem mais escura fica **abaixo de 0,80**.
- **Flash vermelho:** duas mudanças opostas que envolvem vermelho saturado. A
  definição de trabalho mais recente, em uma nota da WCAG, exige:
  - um dos estados com `R / (R + G + B) >= 0,8`;
  - diferença **maior que 0,2** entre os estados no diagrama CIE 1976 UCS:
    `sqrt((u1 - u2)^2 + (v1 - v2)^2)`, usando as coordenadas **u′ e v′**. Converta as
    cores como descrito no texto *Understanding* da SC 2.3.1.
- **Exceção:** padrões finos e equilibrados, como ruído branco ou xadrez com
  quadrados menores que **0,1°** de cada lado, na distância comum.

**SC 2.3.2 (nível AAA):** no máximo 3 flashes em qualquer segundo, **sem exceção por
tamanho ou brilho**. É um alvo mais simples e rigoroso. Mesmo assim, não garante
segurança para todos.

Para SDR e HDR, o texto explicativo cita a ITU-R BT.1702: há flash geral com mudança
de **20 cd/m² ou mais** e estado escuro **abaixo de 160 cd/m²**. No HDR, com estado
escuro de **160 cd/m² ou mais**, há flash com contraste de Michelson **≥ 1/17**.
Teste a versão com o maior alcance dinâmico.

## Área do flash: as páginas discordam

- A definição usa um retângulo de **341×256 px**, com conteúdo visto em
  **1024×768**, como estimativa do campo **inteiro** de 10°. O limite é 25% dele.
- A técnica **G176** usa essa parte: **21.824 px²** contínuos, para um único flash, sem
  outros na tela.
- O texto *Understanding* da SC 2.3.1 cita **87.296 px CSS**, que é o retângulo
  **inteiro**.

Nessas condições de 1024×768, use **21.824 px² como referência cautelosa**. Não
aumente esse número com a resolução da TV. Para outra tela, calcule o ângulo visual
com tamanho e distância reais. Ampliar a imagem ou ficar perto também aumenta o flash.
**Não use a regra da área para justificar flashes rápidos em tela cheia.**

## Xbox Accessibility Guideline 118

Conferida em 01/12/2026. **Ela usa critérios diferentes. Não misture as duas
fórmulas:**

- cerca de mais de **3 flashes por segundo** e cerca de **20% ou mais da tela**;
- vermelho: um extremo com `R / (R + G + B) >= 0,8` e mudança de
  `(R - G - B) × 320` **maior que 20**;
- flashes mais fracos, por muito tempo, também podem falhar. A diretriz ainda cobre
  **padrões espaciais**, como listras fortes.

A Xbox prefere **remover o risco** a só mostrar um aviso, porque algumas pessoas não
sabem que têm epilepsia fotossensível. Flashes repetidos também podem afetar pessoas
com enxaqueca, autistas e pessoas com transtorno de processamento sensorial.

## Como avaliar

1. Analise a **imagem final gravada**, não a lista de efeitos. Tiro, dano, raio, bloom
   e UI podem se somar. Muitos inimigos pequenos piscando também criam uma área grande.
2. Um flash tem **duas** mudanças opostas. Um brilho branco que sobe e desce costuma
   contar como um, mas flash, fundo e bloom podem criar outros.
3. Teste sequências reais, explosões, chefes, menus, loops, vídeos, HDR, baixa
   qualidade e ações de vários jogadores.
4. Use uma ferramenta especializada. Se houver risco, procure uma análise
   profissional. **Nunca teste o limite com pessoas sensíveis.**
5. Se houver dúvida, reduza frequência, contraste e área. Evite **vermelho saturado
   piscando**.

**Passar nesses critérios não garante segurança para todos.** Eles não controlam a
distância real, o flicker da tela ou todos os padrões. Não chame o jogo de "seguro
para epilepsia".

## Movimento e vibração

- A **WCAG 2.3.3 (AAA)** pede uma forma de desligar animações de movimento causadas
  por interação, exceto as essenciais. Elas podem causar náusea, tontura e dor de
  cabeça em pessoas com distúrbios vestibulares. É uma regra para a web.
- A **XAG 117** pede evitar ou permitir desligar shake, bob e motion blur. Ela também
  orienta sobre movimentos repetidos, FOV e câmera.
- A **XAG 110** pede opções para desligar e ajustar a vibração, sem usá-la como único
  sinal. Ela pode causar desconforto ou dor. Alguns aparelhos e próteses também podem
  impedir que a pessoa a perceba.
- **Não há grau, pixel, frequência, duração de hit stop ou força de vibração seguros
  para todos.** Ofereça opções separadas e não confunda menos erro na mira com mais
  conforto.
- Em testes com risco de mal-estar, explique o risco, peça consentimento, permita
  parar a qualquer momento e interrompa ao primeiro sintoma.
