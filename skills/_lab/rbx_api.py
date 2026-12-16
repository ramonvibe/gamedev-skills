"""Consulta o cache do Roblox. Uso: python3 -I rbx_api.py CACHE Classe.Membro [...]  |  CACHE enum:Nome"""
import json, pathlib, re, sys
d = pathlib.Path(sys.argv[1]); j = json.loads((d/'dump.json').read_text())
C = {c['Name']: c for c in j['Classes']}; E = {e['Name']: e for e in j['Enums']}
for q in sys.argv[2:]:
    if q.startswith('enum:'):
        e = E.get(q[5:]); print(q, [i['Name']+'='+str(i['Value']) for i in e['Items']] if e else 'AUSENTE'); continue
    cl, n = re.split(r"[.:]", q, maxsplit=1); m = next((m for m in C.get(cl, {}).get('Members', []) if m['Name'] == n), None)
    dump = (m.get('Default'), m.get('Tags')) if m else 'AUSENTE no dump'
    y = d/'yaml'/f'{cl}.yaml'; doc = '-'
    if y.exists():
        t = y.read_text(encoding='utf-8'); r = re.search(r'^  - name: '+re.escape(q)+r'\s*$.*?(?=^  - name: |\Z)', t, re.M|re.S)
        if r:
            s = re.sub(r'\s+', ' ', r.group(0)); sa = re.search(r'simulationAccess: (\w+)', s)
            dep = re.search(r"deprecation_message: '?([^']*?)'? (?:security|thread|type|code|category|capabilities)", s)
            doc = f"SA={sa.group(1) if sa else 'campo ausente'} | depr={dep.group(1)[:80] if dep else '?'} | {s[len(q)+10:][:int(sys.argv[0] and 420)]}"
        else: doc = 'membro não achado no YAML'
    print(f'\n## {q} | dump={dump}\n   {doc}')
