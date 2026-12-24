"""Yayinlanacak dosyalari secer: gecmis 7 gun + onumuzdeki haftalar. stdin: `git ls-tree -r -l HEAD`."""
import sys, json, re, datetime as D
J = json.load(open('.yayin/tarihler.json')); HEDEF = 900e6; EN_AZ, EN_COK = 4, 6
bugun = D.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else D.date.today()
gun = D.date.fromisoformat; F = []
for s in sys.stdin:
    m = re.match(r'\d+ blob \w+\s+(\d+)\t(.+)$', s.rstrip('\n'))
    if not m or m[2].startswith('.') or m[2] == 'README.md': continue
    f = m[2]
    if any(f.startswith(g) for g in J['gizli']): continue
    k = re.match(r'(\d{4}-\d\d-\d\d)/', f)
    if k: a = gun(k[1]); b = a + D.timedelta(6)
    elif J['tarih'].get(f): a = b = gun(J['tarih'][f])
    else: a = b = None
    F.append((f, int(m[1]), a, b))
def sec(h): return [(f, z) for f, z, a, b in F if a is None or (b >= bugun - D.timedelta(7) and a <= bugun + D.timedelta(7*h))]
h = next((h for h in range(EN_COK, EN_AZ, -1) if sum(z for _, z in sec(h)) <= HEDEF), EN_AZ)
S = sec(h); t = sum(z for _, z in S)
print(f'{bugun}: {h} hafta, {len(S)} dosya, {t/1e6:.0f} MB', file=sys.stderr)
if t > 990e6: print('::warning::Yayin 1 GB sinirina cok yakin', file=sys.stderr)
if not S: sys.exit('Hic dosya secilmedi, yayin iptal')
print('\n'.join(f for f, _ in S))
