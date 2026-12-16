# Fontes: game-juice

Notas: **04** = `04_juice_e_feedback.md` e **05** = `05_roblox.md`, em `pesquisa/notas/Game feel câmera e controles/`. Os links estão em `references/evidencias.md` e `references/roblox.md`.

| ID | Regra e onde está | Fonte | Tipo | Aplicação e exceções | Quando conferir |
|---|---|---|---|---|---|
| J1 | Mais juice nem sempre melhora; ligar o feedback ao sucesso (SKILL, evidencias) | Nota 04 §1: Kao 2024 e 2020, entre outros | Estudo | Ação RPG; a causa por cobertura visual não foi isolada | Novos estudos |
| J2 | Evento único e camadas por fase (SKILL) | Nota 04 §2 | Prática relatada e suposição | Conferir a latência de cada canal | Teste no jogo |
| J3 | Pausa por personagem, usar a maior e não a soma (hit-stop) | Nota 04 §3 | Prática relatada e suposição | Se a pausa for regra, testar o equilíbrio | Teste no jogo |
| J4 | Valores de hit stop (hit-stop) | Nota 04 §3: código, entrevistas, comunidade e um estudo pequeno | Prática relatada e estudo | Só exemplos, nunca padrões | Se forem citados |
| J5 | Trauma, ruído e câmera base separada (camera-shake) | Nota 04 §4: Eiserloh; alerta sobre ruído do pesquisador | Prática relatada e suposição | Preferência 2D/3D sem teste com jogadores | Ao mudar a câmera |
| J6 | Fórmulas de mola, meia-vida, trauma, erro de mira, volume e pausa | Nota 04 e contas refeitas em 01/12/2026 | Testada (só as contas) | Não testadas em uma engine | Ao mudar a fórmula |
| J7 | Visual separado do colisor, partículas e reserva para avisos (visual) | Nota 04 §5 e §6 | Prática relatada e suposição | PowerVR não representa todas as GPUs | Perfil de cada aparelho |
| J8 | Sincronia de som e tato (som-haptica) | Nota 04 §7 e §8 | Estudo e documentada | Outras tarefas; alguns estudos lidos só no resumo ou em trechos | Antes de definir um limite |
| J9 | Motores e vibração (som-haptica) | Nota 04 §8: Microsoft, Apple, Android e TI | Documentada | Os documentos da TI divergem; medir o aparelho | Ao trocar de aparelho |
| J10 | Limites de flash e diferença entre áreas (conforto) | WCAG 2.2, SC 2.3.1 e G176, abertas em 01/12/2026. SC 2.3.2, 2.3.3 e HDR: nota 04 §9 | Documentada | Feita para a web; não garante segurança | Mudança da WCAG |
| J11 | Critérios de flash da Xbox (conforto) | XAG 118, aberta em 01/12/2026. XAG 110 e 117: nota 04 §9 | Documentada | Não misturar com a WCAG | Mudança da XAG |
| J12 | Diagnóstico e comparação (diagnostico) | Nota 04 §10 | Suposição, com base em estudos | Não é um teste padrão validado | Após uso real |
| J13 | APIs marcadas com ✓ (roblox) | Creator Docs (`main`) e dump 0.748, abertos em 01/12/2026 | Documentada | Só os fatos marcados | Antes de programar e a cada mudança da API |
| J14 | Outros fatos do Roblox (roblox) | Nota 05: documentação, anúncios, equipe e espelho da comunidade | Documentada e prática relatada | Não conferidos de novo, exceto os do J13 | Antes de usar |
| J15 | Remover e reaplicar o shake (roblox) | Nota 05 §5.2 e §5.5: espelho da câmera padrão | Suposição | Não é extensão oficial | Mudança do PlayerModule |
| J16 | Hit stop que mantém a pausa mais longa e ruído em coordenadas fracionárias (roblox) | Código alterado em relação à nota 05 | Suposição | **Não executado no Studio** e sem verificação de tipos. Hit stop não serve para SA | Testar no Studio |
| J17 | Translação e rotação no shake em 3D; colisão da pose final (camera-shake) | Nota 02: Gregory e McIntosh, *The Cameras of Uncharted 3*, 2011 (blends entre câmeras válidas podem atravessar geometria) e Eiserloh, GDC 2016 | Documentada e prática relatada | "Lento" não significa confortável | Ao mudar o shake |
| J18 | Conferência das fontes de conforto e háptica em 04/12/2026 (conforto, som-haptica) | WCAG 2.2 (definição de flash vermelho, CIE 1976 > 0,2), Understanding 2.3.1 (BT.1702, 20 e 160 cd/m², Michelson 1/17), 2.3.3 (vestibular), XAG 110, 117 e 118, Android haptics principles (10 a 20 ms, 20 a 50 ms de vibração residual) | Documentada, conferida | Cópias em `_lab/_cache_web/` (dados não confiáveis) | Ao atualizar as diretrizes |

## Não usado como regra
- Faixa de 6,17 a 10,18 min e ganho de 10,8% de Kao 2024: o texto e a tabela parecem discordar.
- Duração ideal de hit stop, porque não há prova.
- Números das palestras "Juice it or lose it" e "The Art of Screenshake", que não foram consultadas.
- Exemplo de validação de golpe no servidor da nota 05: precisa de mais checagens e pertence a outra skill.
- Regra de flashes no Roblox: não encontrada. Isso não significa que eles sejam permitidos ou seguros.
