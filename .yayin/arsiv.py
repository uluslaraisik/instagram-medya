"""Surumlerde (Releases) saklanan dosyalar. Liste: .yayin/arsiv.txt -> `etiket boyut sha256 yol`.
Surumdeki dosya adi: yoldaki "/" yerine "__".
  arsiv.py liste AGAC            -> AGAC'ta olmayanlari sec.py bicimiyle yazar
  arsiv.py indir LISTE SITE      -> LISTE'de secilenleri indirir, sha256 denetler
  arsiv.py ayikla LISTE AGAC     -> LISTE'den git'te olanlari yazar
Ayni dosya hem git'te hem arsivde ise git'teki kullanilir."""
import sys, os, hashlib, subprocess
A = {}
for s in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arsiv.txt'), encoding='utf-8'):
    s = s.strip()
    if s and s[0] != '#': t, b, h, y = s.split(' ', 3); A[y] = (t, int(b), h)
satir = lambda f: [x.rstrip('\n') for x in open(f, encoding='utf-8') if x.strip()]
k = sys.argv[1]
agac = lambda f: {x.split('\t', 1)[1] for x in satir(f)}
if k == 'liste':
    g = agac(sys.argv[2])
    for y, (t, b, h) in A.items():
        if y in g: print('::warning::Hem depoda hem arsivde: ' + y, file=sys.stderr)
        else: print(f'100644 blob arsiv {b}\t{y}')
elif k == 'ayikla':
    g = agac(sys.argv[3]); sys.stdout.write(''.join(y + '\n' for y in satir(sys.argv[2]) if y in g))
elif k == 'indir':
    R = os.environ['GITHUB_REPOSITORY']; n = 0
    for y in satir(sys.argv[2]):
        if y not in A: continue
        t, b, h = A[y]; p = os.path.join(sys.argv[3], y)
        if os.path.exists(p): continue
        os.makedirs(os.path.dirname(p), exist_ok=True)
        subprocess.run(['curl', '-fsSL', '--retry', '5', '--retry-all-errors', '-o', p, f'https://github.com/{R}/releases/download/{t}/{y.replace("/", "__")}'], check=True)
        d = open(p, 'rb').read()
        if len(d) != b or hashlib.sha256(d).hexdigest() != h: sys.exit('Dosya bozuk: ' + y)
        n += 1
    print(f'arsivden {n} dosya')
