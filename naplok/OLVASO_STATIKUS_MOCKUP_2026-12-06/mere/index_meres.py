"""Teljes szoveges keresesi index es parhuzamos retegek merese (csak olvasas)."""
import sys, sqlite3, json, gzip, re, unicodedata
from collections import defaultdict
sys.stdout.reconfigure(encoding='utf-8')
db = sqlite3.connect('file:C:/Users/bases/Desktop/Bible-Study/pardes.db?mode=ro', uri=True)
gz = lambda b: len(gzip.compress(b, 6))
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
sorr = {ih: so for ih, so in db.execute("select igehely,sorrend from vers")}

def index(szovegek, normal):
    idx = defaultdict(set)
    for ih, t in szovegek:
        so = sorr.get(ih)
        if so is None or not t:
            continue
        for w in set(normal(t)):
            idx[w].add(so)
    post = {}
    szam = 0
    for w, s in idx.items():
        l = sorted(s); szam += len(l)
        post[w] = [l[0]] + [b - a for a, b in zip(l, l[1:])]
    b = J(post)
    return len(post), szam, len(b), gz(b)

def hu_norm(t):
    return [w for w in re.findall(r"[^\W\d_]+", t.lower())]
print('Karoli szoalak-index (kulonbozo szo, posting, nyers, gzip):', index(db.execute("select igehely,karoli_szoveg from vers"), hu_norm))

# heber: magánhangzó- és hangsúlyjelek nélküli alak
def heb_clean(s):
    return ''.join(c for c in s if not ('\u0591' <= c <= '\u05C7') ).replace('\u05BE', ' ')
heb = defaultdict(list)
for ih, so, szo in db.execute("select igehely,sorszam,szo from token_macula order by igehely,sorszam"):
    heb[ih].append(szo or '')
hs = [(ih, ' '.join(l)) for ih, l in heb.items()]
print('heber szovegek (vers):', len(hs), 'nyers', len(J(dict(hs))), 'gzip', gz(J(dict(hs))))
print('Heber mássalhangzós-alak index:', index(((ih, heb_clean(t)) for ih, t in hs), lambda t: [w for w in re.split(r'\s+', t) if w]))

# retegek: egesz-Biblia vers-szoveg csomagok
kjv = {ih: t for ih, t in db.execute("select igehely,szoveg from szoveg_kjv")}
print('KJV (szoveg_kjv) vers:', len(kjv), 'nyers', len(J(kjv)), 'gzip', gz(J(kjv)))
lx = defaultdict(list)
for ih, so, szo in db.execute("select karoli_igehely,pozicio,szoalak from lxx_token order by karoli_igehely,pozicio"):
    lx[ih].append(szo or '')
lxs = {ih: ' '.join(l) for ih, l in lx.items()}
print('LXX vers:', len(lxs), 'nyers', len(J(lxs)), 'gzip', gz(J(lxs)))
bs = defaultdict(list)
for ih, so, w in db.execute("select igehely,sorszam,angol_szo from bsb order by igehely,sorszam"):
    bs[ih].append(w or '')
bss = {ih: ' '.join(l) for ih, l in bs.items()}
print('BSB (szavankent osszefuzve) vers:', len(bss), 'nyers', len(J(bss)), 'gzip', gz(J(bss)))
kar = {ih: t for ih, t in db.execute("select igehely,karoli_szoveg from vers")}
print('Karoli vers:', len(kar), 'nyers', len(J(kar)), 'gzip', gz(J(kar)))
print('ez37 parhuzamos sor (Karoli+heber+LXX+BSB+KJV) 28 vers nyers:', len(J({ih: [kar.get(ih), dict(hs).get(ih), lxs.get(ih), bss.get(ih), kjv.get(ih)] for ih in kar if ih.startswith('Ez 37:')})))
