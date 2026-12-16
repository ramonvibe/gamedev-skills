---
name: camera-fixa-trilho
description: >-
  Projeta câmeras fixas, de zona e em trilho para terror, puzzles, aventuras e
  setpieces. Cobre escolher ângulos como planos com função, cortes, regra dos 30°,
  histerese entre zonas, manter a direção do input depois do corte, trilhos por curva,
  mira sem controle da vista e quando trocar a câmera fixa por uma câmera no ombro. Use
  quando o personagem inverte a direção depois de um corte, a câmera alterna na
  fronteira, a sala esconde a saída ou o susto não funciona. Use junto com
  camera-base. Serve para Roblox e outras engines. Não use para cutscenes, câmera livre
  em terceira pessoa ou 2D lateral.
---

# Câmera fixa e em trilho

A câmera fixa troca **controle e informação** por **composição e autoria**: cada ângulo
é um plano com função, como revelar, esconder, orientar ou assustar. Edite a sequência
como montagem, não posicione câmeras só para cobrir a sala. Para suavização, conforto e
diagnóstico, use `camera-base`.

## Limites e caminho rápido

- **O input precisa sobreviver ao corte.** Mantenha a direção anterior enquanto o jogador
  segura o stick.
- **Trocar a câmera fixa por outra não é trocar só o rig.** Revise inimigos, recursos,
  arte dos espaços antes invisíveis e onde os sustos acontecem. Informe isso.

## Sensação → técnicas

| Sensação | Técnica | O que quebra | Como testar |
|---|---|---|---|
| **Pavor:** antecipação | Ângulo que esconde o fim do corredor; som antes da imagem | Input que inverte no corte; frustração de navegação | Tempo para atravessar e mortes logo após cortes |
| **Susto** | Câmera parada para o evento entrar no quadro | Repetir o mesmo truque em toda sala | Reações gravadas e "eu já esperava" |
| **Descoberta** | Revelação curta, guiada por gatilho | Revelar tudo em cutscene | Pedir expectativas antes da revelação |
| **Leitura em puzzles** | Plano que compõe pistas visíveis | Item-chave atrás de primeiro plano | Tempo para achar o item |
| **Velocidade em trilho** | Correr **em direção** à câmera, como fases de *Crash Bandicoot* | Obstáculos sem tempo de leitura | Mortes por "não vi" |

**Evidência de desenvolvedores:**
- Shinji Mikami associa a câmera fixa do primeiro *Resident Evil* aos fundos
  pré-renderizados: em parte, foi uma restrição técnica.
- Masashi Tsuboyama, de *Silent Hill 2*, escreveu em 2024 que a câmera "não foi um
  compromisso" e permitia o ângulo certo a cada momento sem interromper o jogador. Outras
  matérias dizem que ele não gostava dos ângulos impostos pelo PS2. **As fontes
  discordam.**
- No remake de *Resident Evil 2*, a Capcom testou primeira pessoa e câmera fixa e
  preferiu a terceira pessoa; câmeras fixas eram "mais afastadas e menos intensas". A
  câmera nova obrigou a refazer inimigos. No remake de *Silent Hill 2*, a câmera livre
  deixou o combate fácil demais.
- Tim Schafer usou cortes ao andar em *Grim Fandango* e depois concluiu: "não use tank
  controls". A composição foi feita para 4:3.
- **Estudo:** uma tese de 2021 com 80 pessoas comparou três níveis de agência num jogo de
  horror e não achou diferença em medo. Mais ou menos controle não tem efeito provado.

## Fluxo

1. **Liste os planos:** a função de cada câmera e o que ela revela ou esconde.
2. **Aplique a checklist de corte**, uma recomendação de design:
   1. Depois do corte, o jogador vê para onde vai em pelo menos metade do quadro.
   2. Ameaças não entram no quadro já ao alcance, sem aviso sonoro.
   3. As zonas têm **histerese**: entrada diferente da saída.
   4. A direção do input é mantida até o jogador soltar o stick.
   5. Câmeras vizinhas mudam mais de 30° ou se movem de forma contínua.
   6. Se o jogador não controla a vista, a mira trava ou ajuda na ameaça mais próxima.
3. **Implemente zonas, trilhos e a direção mantida** com `references/tecnicas.md`.
4. **Teste** entradas por todos os lados, várias zonas seguidas, mortes e cargas dentro de
   zonas.

## Plataforma

Em **Roblox**, leia `references/roblox.md` antes de escrever código: o movimento padrão
segue a câmera atual e inverte no corte. Em outra engine, confira onde o input vira
direção de mundo.

## Armadilhas

- **O personagem volta pelo corredor depois do corte.** A direção usa a câmera nova. Use
  a direção mantida.
- **A câmera alterna na fronteira.** Zonas sem histerese.
- **A direção se perde ao cruzar várias zonas.** A referência mudou no meio. Guarde a
  referência até o stick voltar ao neutro.
- **O jogador só vê a parede atrás de si.** O plano não mostra a saída.

## Conclusão

- [ ] Cada câmera tem função escrita.
- [ ] A checklist de corte passou em todas as zonas.
- [ ] Nenhum corte inverte o movimento.
- [ ] Mira e ameaças funcionam sem o jogador controlar a vista.
- [ ] A sensação foi testada com pessoas, ou o teste ficou pendente.

**Lacunas:** não há relatos primários do processo de escolha de cortes nos anos 1990.
