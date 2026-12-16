#!/usr/bin/env bash
# Copia as skills de jogos de ~/skills e a pesquisa delas para este repositório.
# Uso: ./sincronizar.sh   (depois: git add -A && git commit && git push)
set -euo pipefail
cd "$(dirname "$0")"
SRC="$HOME/skills"
PESQUISAS=(
  "Game feel câmera e controles"
  "Fundamentos e psicologia do jogador"
  "Game design protótipo e escopo"
  "Mecânicas sistemas e balanceamento"
)

mkdir -p skills/_lab pesquisa/notas
# Toda pasta de ~/skills, menos a skill-maker (repo próprio) e o laboratório.
for d in "$SRC"/*/; do
  nome=$(basename "$d")
  [[ $nome == skill-maker || $nome == _* ]] && continue
  rsync -a --delete "$d" "skills/$nome/"
  [[ -d $SRC/_lab/$nome ]] && rsync -a --delete --exclude versoes/ --exclude __pycache__/ "$SRC/_lab/$nome/" "skills/_lab/$nome/"
done
# Mapas da coleção e ferramentas. Ficam de fora: caches baixados, notas internas de sessão e a skill-maker.
cp "$SRC/_lab/cobertura.md" "$SRC/_lab/plano-colecao.md" "$SRC/_lab/rbx_api.py" "$SRC/_lab/verificar_links.py" skills/_lab/
cp "$HOME/research_notes/Escopo das skills de jogos para Roblox.md" "$HOME/research_notes/Lista original de 41 áreas.md" pesquisa/
for t in "${PESQUISAS[@]}"; do
  [[ -d $HOME/research_notes/$t ]] && rsync -a --delete "$HOME/research_notes/$t/" "pesquisa/notas/$t/"
  [[ -f $HOME/reports/$t.md ]] && cp "$HOME/reports/$t.md" pesquisa/
done

find skills pesquisa -type f \( -name '*.md' -o -name '*.py' -o -name '*.json' \) -print0 |
  xargs -0 sed -i -E \
    -e "s#$HOME/research_notes/#pesquisa/notas/#g" \
    -e "s#$HOME/reports/#pesquisa/#g" \
    -e "s#$HOME/skills/#skills/#g" \
    -e "s#$HOME/#~/#g"
echo "Sincronizado."
