"""Kereszthivatkozas-elonezet adatanak merese fejezetenkent (kh + tsk celversek szovege), csak olvasas."""
import sys, sqlite3, json, gzip, statistics
from collections import defaultdict
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
db = sqlite3.connect('file:C:/Users/bases/Desktop/Bible-Study/pardes.db?mode=ro', uri=True)
vers = {}
sorr = {}
sorrend_ih = {}
for ih, k, f, v, so, t in db.execute("select igehely,konyv,fejezet,vers,sorrend,karoli_szoveg from vers"):
    vers[ih] = t or ''
    sorr[ih] = so
    sorrend_ih[so] = ih
fej = {}
for ih, k, f, v in db.execute("select igehely,konyv,fejezet,vers from vers"):
    fej[ih] = (k, f)

def forrasfejezet(ih):
    return fej.get(ih)

kh_cel = defaultdict(set)
for ih, tol, ig, van in db.execute("select igehely,cel_tol,cel_ig,van_vers from kh"):
    fk = forrasfejezet(ih)
    if not fk or tol not in sorr or ig not in sorr:
        continue
    for so in range(sorr[tol], min(sorr[ig], sorr[tol] + 30) + 1):
        if so in sorrend_ih:
            kh_cel[fk].add(sorrend_ih[so])
tsk_cel = defaultdict(set)
for ih, cel, votes in db.execute("select igehely,cel_igehely,votes from tsk"):
    fk = forrasfejezet(ih)
    if fk and cel in vers:
        tsk_cel[fk].add(cel)

def meret(halmaz):
    d = {r: vers[r] for r in halmaz if r in vers}
    b = json.dumps(d, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    return len(d), len(b), len(gzip.compress(b, 6))

for nev, forras in (('kh', kh_cel), ('kh+tsk', {k: kh_cel.get(k, set()) | tsk_cel.get(k, set()) for k in set(kh_cel) | set(tsk_cel)})):
    m = [(k, ) + meret(h) for k, h in forras.items()]
    gz = [x[3] for x in m]
    print(nev, 'fejezetek:', len(m), 'celversek osszesen (fejezetenkent duplazva):', sum(x[1] for x in m),
          '| nyers osszes:', sum(x[2] for x in m), '| gzip osszes:', sum(gz),
          '| gzip median/p90/max:', int(statistics.median(gz)), sorted(gz)[int(len(gz) * .9)], max(gz),
          '| legnagyobb:', max(m, key=lambda x: x[3]))
allv = json.dumps(vers, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
print('az egesz Karoli (31158 vers): nyers', len(allv), 'gzip', len(gzip.compress(allv, 6)))
ez = ('Ez', 37)
print('Ez 37 kh:', meret(kh_cel.get(ez, set())), 'kh+tsk:', meret(kh_cel.get(ez, set()) | tsk_cel.get(ez, set())))
