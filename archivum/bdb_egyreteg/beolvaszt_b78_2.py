#!/usr/bin/env python
"""ARCHÍV, egyszeri migráció (F241-BDB1, 2026-12-22): a B78 (`adat/szotar_hu_javitas.tsv`) minden BDB-sora a magyar BDB-szövegben.

Az illesztés a lapgen valódi útja: a javítósor kulcsa a `hu_illeszt.general()` szakasza (Strong + sorszám), a hibás alak abban pontosan
egyszer áll, a cserék a tábla rendjében. A csere a szakasz helyén (`hu_kezdet`, ill. az `sz<n>` sor) íródik a `forditasok.tsv`-be.
Ellenőrzés: az újraillesztés minden szakasza = a várt szöveg; eltérő Strong visszaáll, és a sorai a táblában maradnak (nyitott maradék).
Nyitva marad az a sor is, amely egy egész szakaszt ürítene ki (a következő szócikk átcsúszott utalója: H8415/10–11, H6340/7): üres
szakasszal az 1:1 illesztés elvész. E sorokat az első B78-lépés törölte; itt visszaállnak.

  python archivum/bdb_egyreteg/beolvaszt_b78_2.py --regi-hu <forditasok.tsv a beolvasztás előtt> --regi-b78 <…> --regi-ok <javitosor_ok.tsv> [--ir]
"""
import collections
import os
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
ITT = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [ITT]
import bdb_rovidites as R  # noqa: E402
import beolvaszt_2 as B2  # noqa: E402
sys.path.insert(0, os.path.join(B2.GYOKER, 'eszkozok', 'bdb_jelolt'))
import hu_illeszt  # noqa: E402

B78 = os.path.join(B2.GYOKER, 'adat', 'szotar_hu_javitas.tsv')
OK_UT = os.path.join(B2.GYOKER, 'adat', 'javitosor_ok.tsv')
VISSZA = {('H8415', '10'), ('H6340', '7')}
ELVET = {('H7223', '4', 'Préd 17:10'): 'a hely az igazolt Préd 7:10 (a „[BDB: Préd 17:10]” toldalékra illeszkedett)'}
# az angol szakasz még a hibás verset hordozza, és az illesztő horgonya ez a vers: a magyar javítása a szakaszhatárt eltolná
HATAR = {('H8085', '27')}
MEGJ = 'B78 beolvasztva, F241-BDB1'


def szakaszok(ut, csak=None):
    # az első 12 mező elég: (Strong, sorszám) -> (horgony, hu_kezdet, szöveg)
    return {(m[0], m[1]): (m[8], m[9], m[11]) for m in hu_illeszt.general('2026-12-22', csak=csak, ford_ut=ut)[0]}


def main():
    arg = dict(zip(sys.argv[1:], sys.argv[2:]))
    R.JAVITAS_UT = os.path.join(ITT, 'bdb_forras_javitas.tsv')
    mq = B2.Maqqef()

    def atvisz(t, st):
        k = R._strong_kulcs(st)
        t = R.zarojel_javit(R.betu_javit(R._sorrend_csere(R.atiras_javit(t, k, magyar=True), k), k), k)
        return R.betu_javit(mq.javit(t), k)
    hu = B2.olvas(B2.HU_UT)
    f = {c: i for i, c in enumerate(hu[1].split('\t'))}
    hely = {}
    for n, s in enumerate(hu[2:], 2):
        m = s.split('\t')
        if s and m[f['szotar']] == 'BDB' and m[f['mezo']] == 'forditas_hu' and m[f['allapot']] != 'elavult':
            hely[(m[f['strong']], m[f['jelentes_szam']])] = n
    stat = collections.Counter()
    b, ok = B2.olvas(B78), B2.olvas(OK_UT)
    # a kiürített szakaszok vissza
    regi = {}
    for s in B2.olvas(arg['--regi-hu'])[2:]:
        m = s.split('\t')
        if s and (m[f['strong']], m[f['jelentes_szam']][2:]) in VISSZA and m[f['szotar']] == 'BDB' and m[f['allapot']] != 'elavult':
            regi[(m[f['strong']], m[f['jelentes_szam']])] = atvisz(m[f['forditas_hu']], m[f['strong']])
    vissza_sorok = []
    for s in B2.olvas(arg['--regi-b78']):
        m = s.split('\t')
        if m[0] == 'BDB' and (m[1], m[2]) in VISSZA and m[4] == '':
            t = regi[(m[1], 'sz' + m[2])]
            uj = atvisz(m[3], m[1])
            assert t.count(uj) == 1, (m[1], m[2], uj, t)
            q = hu[hely[(m[1], 'sz' + m[2])]].split('\t')
            q[f['forditas_hu']] = t
            hu[hely[(m[1], 'sz' + m[2])]] = '\t'.join(q)
            for o in B2.olvas(arg['--regi-ok']):
                if o.split('\t')[1:2] == ['BDB|%s|%s|%s' % (m[1], m[2], m[3])]:
                    ok.insert(len(ok) - 1 if ok[-1] == '' else len(ok), o.replace(m[3], uj))
            m[3] = uj
            vissza_sorok.append('\t'.join(m))
            stat['kiürítő sor visszaállítva'] += 1
    i = max(n for n, s in enumerate(b) if s.startswith('BDB\t')) + 1
    b[i:i] = vissza_sorok
    ideig = os.path.join(os.environ.get('TEMP', '.'), 'bdb_egyreteg_forditasok.tsv')

    def ir(ut, t):
        with open(ut, 'w', encoding='utf-8', newline='\n') as g:
            g.write('\n'.join(t))
    ir(ideig, hu)
    csak = {s.split('\t')[1] for s in b if s.startswith('BDB\t')}
    sz0 = szakaszok(ideig, csak)
    # a várt szakaszszöveg és a beírás
    csoport = collections.OrderedDict()
    for n, s in enumerate(b):
        m = s.split('\t')
        if m[0] == 'BDB':
            csoport.setdefault((m[1], m[2]), []).append((n, m))
    vart = {k: v[2] for k, v in sz0.items()}
    torol, nyitott = set(), []
    for k, l in csoport.items():
        t = vart.get(k, '')
        for n, m in l:
            if (m[1], m[2], m[3]) in ELVET:
                torol.add(n)
                stat['elvetett sor'] += 1
                continue
            if k in HATAR:
                nyitott.append((k, m[3], 'a szakaszhatár elcsúszna'))
                continue
            db = t.count(m[3])
            if db != 1 or not t.replace(m[3], m[4]).strip():
                nyitott.append((k, m[3], 'nem illeszkedik (%d)' % db if db != 1 else 'a szakaszt kiürítené'))
                continue
            t = t.replace(m[3], m[4])
            torol.add(n)
            stat['illeszkedik'] += 1
        vart[k] = t
    uj = list(hu)
    for st in csak:
        kulcsok = sorted((k for k in csoport if k[0] == st and vart[k] != sz0[k][2]), key=lambda k: -int(sz0[k][1] or 0))
        for k in kulcsok:
            regi_t, uj_t = sz0[k][2], vart[k]
            n = hely.get((st, 'sz' + k[1]))
            if n is not None and hu[n].split('\t')[f['forditas_hu']].strip() == regi_t.strip():
                q = uj[n].split('\t')
                q[f['forditas_hu']] = uj_t
            else:
                n = hely[(st, 'teljes')]
                q = uj[n].split('\t')
                p, t = int(sz0[k][1]), q[f['forditas_hu']]
                assert t[p:p + len(regi_t)] == regi_t, (k, t[p:p + 40], regi_t[:40])
                q[f['forditas_hu']] = t[:p] + uj_t + t[p + len(regi_t):]
            if MEGJ not in q[f['megjegyzes']]:
                q[f['megjegyzes']] += ('; ' if q[f['megjegyzes']] else '') + MEGJ
            uj[n] = '\t'.join(q)
    ir(ideig, uj)
    sz1 = szakaszok(ideig, csak)
    norm = lambda t: ' '.join(t.split())
    rossz = sorted({k[0] for k in vart if norm(sz1.get(k, ('', '', ''))[2]) != norm(vart[k])})
    for st in rossz:
        print('SZAKASZHATÁR ELTÉR:', st, [(k[1], sz1[k][2][:50], vart[k][:50]) for k in vart if k[0] == st and norm(sz1[k][2]) != norm(vart[k])][:3])
        for (a, _js), n in hely.items():
            if a == st:
                uj[n] = hu[n]
        vissza = {n for k, l in csoport.items() if k[0] == st for n, _m in l}
        nyitott += [((m[1], m[2]), m[3], 'a szakaszhatár elcsúszna') for k, l in csoport.items() if k[0] == st for n, m in l if n in torol]
        torol -= vissza
    print(dict(stat), 'beolvasztva és törölve:', len(torol), 'nyitott:', len(nyitott))
    for x in nyitott:
        print('NYITOTT', x)
    kulcs = {'|'.join(b[n].split('\t')[:4]) for n in torol}
    ok2 = [s for s in ok if not (s.startswith('adat/szotar_hu_javitas.tsv\t') and s.split('\t')[1] in kulcs)]
    print('ok-kötés:', len(ok), '->', len(ok2))
    if '--ir' in sys.argv:
        ir(B78, [s for n, s in enumerate(b) if n not in torol])
        ir(OK_UT, ok2)
        ir(B2.HU_UT, uj)
        print('írva')
    os.remove(ideig)


if __name__ == '__main__':
    main()
