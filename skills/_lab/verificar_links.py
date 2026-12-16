"""Confere os caminhos `references/...` e `*.md` citados em uma skill. Uso: python3 -I verificar_links.py PASTA"""
import pathlib, re, sys
root = pathlib.Path(sys.argv[1]); bad = 0
refs = {p.name for p in (root / 'references').glob('*.md')}
cited = set()
for p in sorted(root.rglob('*.md')):
    for m in re.finditer(r'`((?:references/)?[a-z0-9\-]+\.md)`', p.read_text(encoding='utf-8')):
        name = m.group(1).split('/')[-1]
        if p.name == 'SKILL.md': cited.add(name)
        if name not in refs: print('QUEBRADO', p.relative_to(root), m.group(1)); bad += 1
for r in sorted(refs - cited): print('NÃO CITADO no SKILL.md:', r)
print('links quebrados:', bad, '| referências:', len(refs))
