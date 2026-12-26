#!/usr/bin/env python
"""241 KI23.4: kapu a versszámok beírásához (adattáblát nem ír).

  python naplok/BEOLVASZTAS/thayer/kapu_versszam.py                 # lista-ellenőrzés, beírás másolaton, próbasértések
  python naplok/BEOLVASZTAS/thayer/kapu_versszam.py --alap <commit> # a beírás után: a munkafa táblái a <commit> tábláihoz képest

Szabály: a `thayer_vers_jelentes.tsv`-ben csak az `osz_szamozas_atvaltas.tsv` `irhato` sorai változnak, csak a `karoli_vers`
mezőben, pontosan a listán álló versre (`nincs_link`: üresre); a `thayer_szakaszok.tsv` `szoveg`-e és a `forditasok.tsv`
Thayer-sorainak `forditas_hu`-ja és `forras_hash`-e bájtra azonos; a második futás 0 változás. Fejezetszabály nincs: a lista
soronkénti kulccsal (`strong:sorszam`) dolgozik, és a kulcs mai értékét is megköveteli.

Beírás után (`--alap`) a beíró átkulcsolás két további változását is elfogadja: a proveniencia jelét a listán álló sorokon, és a
`hamis_vers` / `hamis_filemon` soroknál (`adat/thayer_versszam_atvaltas.tsv`) a `konyv`, `fejezet`, `vers`, `karoli_vers` új értékét.
"""
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.abspath(os.path.join(ITT, '..', '..', '..'))
VJ, SZ, FO = 'adat/thayer_vers_jelentes.tsv', 'adat/thayer_szakaszok.tsv', 'adat/forditasok.tsv'
VERS = re.compile(r'^\S+ \d+:\d+$')


def olvas(ut, commit=None):
    if commit:
        b = subprocess.run(['git', '-C', GY, 'show', '%s:%s' % (commit, ut)], capture_output=True, check=True).stdout
    else:
        with open(os.path.join(GY, ut), 'rb') as f:
            b = f.read()
    s = [x.rstrip('\r').split('\t') for x in b.decode('utf-8').split('\n') if x.strip('\r') and not x.startswith('#')]
    return s[0], s[1:]


def lista():
    fej, sorok = olvas(os.path.relpath(os.path.join(ITT, 'osz_szamozas_atvaltas.tsv'), GY))
    return [dict(zip(fej, r + [''] * (len(fej) - len(r)))) for r in sorok]


def cel(r):
    """A sor beírandó értéke; None: a sor nem ír."""
    if not r['allapot'].startswith('irhato') or r['teendo'] not in ('atvaltas', 'nincs_link'):
        return None
    return r['uj']


def lista_hibak(L, karoli):
    h, kulcsok = [], [r['sorkulcs'] for r in L]
    h += ['kettős kulcs: ' + k for k in set(kulcsok) if kulcsok.count(k) > 1]
    for r in L:
        if not re.match(r'^G\d{4}:\d+$', r['sorkulcs']):
            h.append('nem soronkénti kulcs: ' + r['sorkulcs'])
        if r['teendo'] == 'atvaltas' and (not VERS.match(r['uj']) or r['uj'] not in karoli):
            h.append('%s: nem létező Károli-vers: %s' % (r['sorkulcs'], r['uj']))
        if r['teendo'] == 'nyitott' and (r['uj'] or r['allapot'].startswith('irhato')):
            h.append('%s: nyitott sor nem írhat' % r['sorkulcs'])
        if r['alap'].startswith(('konyv_szabaly', 'egyetlen_karoli_jelolt')):
            h.append('%s: könyv- vagy fejezetszabály magában nem alap' % r['sorkulcs'])
    return h


def beir(tabla, L):
    """A lista beírása másolaton: (új tábla, változások száma). Az idempotencia a mai és az új értékből áll; más érték: hiba."""
    fej, sorok = tabla
    kv, st, so = fej.index('karoli_vers'), fej.index('strong'), fej.index('sorszam')
    terv = {r['sorkulcs']: r for r in L if cel(r) is not None}
    ki, n = [], 0
    for s in sorok:
        r = terv.get(s[st] + ':' + s[so])
        if r and s[kv] != cel(r):
            if s[kv] != r['mai']:
                raise ValueError('%s: a mai érték %r, a lista szerint %r' % (r['sorkulcs'], s[kv], r['mai']))
            s = s[:kv] + [cel(r)] + s[kv + 1:]
            n += 1
        ki.append(s)
    return (fej, ki), n


def hamis_sorok():
    """{strong:sorszam: sor-dict} a javított versszámokra (241 KI23.4)."""
    fej, sorok = olvas('adat/thayer_versszam_atvaltas.tsv')
    ki = [dict(zip(fej, r)) for r in sorok]
    return {d['strong'] + ':' + d['sorszam']: d for d in ki if d['fajta'].startswith('hamis_')}


def proveniencia_jo(elott, utan, listan):
    """Változatlan, vagy (listán álló soron) csak az átváltás jele került be; a hamis Filemonnál a `filemon_atkulcs` kikerül."""
    if elott == utan:
        return True
    jel = re.search(r', (atvaltas|nincs_link|hamis_vers_javitva|hamis_filemon_javitva)\) \| ts=', utan)
    return bool(listan and jel) and utan.replace(', ' + jel.group(1) + ')', ')') in (
        elott, elott.replace(', filemon_atkulcs', ''))


def tabla_hibak(elott, utan, L, hamis=()):
    if elott[0] != utan[0] or len(elott[1]) != len(utan[1]):
        return ['a fejléc vagy a sorszám változott']
    fej = elott[0]
    kv, st, so = fej.index('karoli_vers'), fej.index('strong'), fej.index('sorszam')
    terv, h = {r['sorkulcs']: r for r in L}, []
    hamis = dict(hamis)
    ky, pr = fej.index('konyv'), fej.index('proveniencia')
    for a, b in zip(elott[1], utan[1]):
        k = a[st] + ':' + a[so]
        r = terv.get(k)
        c = cel(r) if r else None
        d = hamis.get(k)
        if d:
            konyv, fv = d['thayer_uj'].rsplit(' ', 1)
            a = a[:ky] + [konyv] + fv.split(':') + a[ky + 3:]
            c = d['karoli_vers']
        if not proveniencia_jo(a[pr], b[pr], c is not None):
            h.append('%s: a proveniencia más módon változott' % k)
        if a[:kv] + a[kv + 1:pr] + a[pr + 1:] != b[:kv] + b[kv + 1:pr] + b[pr + 1:]:
            h.append('%s: a karoli_vers-en kívüli mező változott' % k)
        elif b[kv] != (a[kv] if c is None else c):
            h.append('%s: %r -> %r, a lista szerint %r' % (k, a[kv], b[kv], a[kv] if c is None else c))
    return h


def szoveg_hibak(sz_e, sz_u, fo_e, fo_u):
    def kivonat(t, kulcs, mezok, szuro=lambda d: True):
        ki = {}
        for r in t[1]:
            d = dict(zip(t[0], r + [''] * (len(t[0]) - len(r))))
            if szuro(d):
                ki.setdefault(tuple(d[m] for m in kulcs), []).append(tuple(d[m] for m in mezok))
        return ki
    h = []
    if kivonat(sz_e, ('strong', 'sorszam'), ('szoveg',)) != kivonat(sz_u, ('strong', 'sorszam'), ('szoveg',)):
        h.append('a thayer_szakaszok.tsv szoveg mezője változott')
    f = [kivonat(t, ('strong', 'jelentes_szam'), ('forditas_hu', 'forras_hash'), lambda d: d['szotar'] == 'Thayer') for t in (fo_e, fo_u)]
    if f[0] != f[1]:
        h.append('a forditasok.tsv Thayer-sorainak forditas_hu vagy forras_hash mezője változott')
    return h


def probak(vj, sz, fo, L):
    """Próbasértések: mindegyiket el kell kapnia a kapunak. [(név, elkapta)]"""
    jo, _ = beir(vj, L)
    kv = vj[0].index('karoli_vers')

    def ront(kulcs, ertek, tabla=jo, oszlop=kv):
        return tabla[0], [s[:oszlop] + [ertek] + s[oszlop + 1:] if s[0] + ':' + s[1] == kulcs else s for s in tabla[1]]

    def cserelt(t, mezo, szur):
        i, kesz, ki = t[0].index(mezo), False, []
        for s in t[1]:
            if not kesz and szur(dict(zip(t[0], s))):
                s, kesz = s[:i] + [s[i] + ' '] + s[i + 1:], True
            ki.append(s)
        assert kesz
        return t[0], ki

    fejezet = vj[0], [s[:kv] + [re.sub(r'^Jer 26:', 'Jer 46:', s[kv])] + s[kv + 1:] for s in jo[1]]    # fejezetszabály
    ketszer = [dict(r, mai=r['uj'], uj='Jer 46:' + r['uj'].split(':')[1]) if r['sorkulcs'] == 'G5578:13' else r for r in L]
    gyenge = [dict(r, alap='konyv_szabaly(Jer_25-51:lxx)') if r['sorkulcs'] == 'G5578:13' else r for r in L]
    thayer = lambda d: d['szotar'] == 'Thayer' and d['forditas_hu']
    return [
        ('Dán 4:23 -> Dán 4:20 (a mai link jó)', bool(tabla_hibak(vj, ront('G3772:189', 'Dán 4:20'), L))),
        ('„Jer 33:8 (Jer 26:8)”: a második, már Károli-számú tag is átíródik', bool(tabla_hibak(vj, ront('G5578:16', 'Jer 46:8'), L))),
        ('„Jer 33:8 (Jer 26:8)”: az első tag kétszer íródik át', bool(tabla_hibak(vj, ront('G5578:13', 'Jer 46:8'), L))),
        ('„Jer 33:8 (Jer 26:8)”: az első tag kimarad', bool(tabla_hibak(vj, ront('G5578:13', 'Jer 33:8'), L))),
        ('fejezetszabály a már átírt táblán', bool(tabla_hibak(vj, fejezet, L))),
        ('átírt sorra épülő második lista', bool(tabla_hibak(vj, beir(jo, ketszer)[0], L))),
        ('könyvszabály mint egyetlen alap', bool(lista_hibak(gyenge, {r['uj'] for r in L}))),
        ('a Thayer saját száma (vers mező) íródik át', bool(tabla_hibak(vj, ront('G5578:13', '9', oszlop=vj[0].index('vers')), L))),
        ('szoveg változik', bool(szoveg_hibak(sz, cserelt(sz, 'szoveg', lambda d: d['szoveg']), fo, fo))),
        ('forditas_hu változik', bool(szoveg_hibak(sz, sz, fo, cserelt(fo, 'forditas_hu', thayer)))),
        ('forras_hash változik', bool(szoveg_hibak(sz, sz, fo, cserelt(fo, 'forras_hash', thayer)))),
    ]


def main():
    L = lista()
    karoli = {r[0] for r in olvas('konkordancia/Karoli_1908.tsv')[1]}
    hibak = lista_hibak(L, karoli)
    commit = sys.argv[sys.argv.index('--alap') + 1] if '--alap' in sys.argv else None
    vj, sz, fo = olvas(VJ, commit), olvas(SZ, commit), olvas(FO, commit)
    if commit:
        utan = olvas(VJ)
        hibak += tabla_hibak(vj, utan, L, hamis_sorok()) + szoveg_hibak(sz, olvas(SZ), fo, olvas(FO))
        print('változott karoli_vers: %d' % sum(a != b for a, b in zip(vj[1], utan[1])))
    else:
        assert vj[0][:2] == ['strong', 'sorszam']
        uj, n = beir(vj, L)
        _, n2 = beir(uj, L)
        hibak += tabla_hibak(vj, uj, L)
        hibak += ['a második futás %d sort változtatna' % n2] if n2 else []
        kell = sum(cel(r) is not None and cel(r) != r['mai'] for r in L)
        hibak += ['a listán %d változás, a beírás %d' % (kell, n)] if kell != n else []
        print('másolaton: %d karoli_vers változik, a második futás: %d' % (n, n2))
        for nev, elkapta in probak(vj, sz, fo, L):
            print('próbasértés %s: %s' % ('elkapva' if elkapta else 'ÁTMENT', nev))
            hibak += [] if elkapta else ['átment próbasértés: ' + nev]
    for h in hibak[:40]:
        print('HIBA', h)
    print('kapu_versszam: %s' % ('%d hiba' % len(hibak) if hibak else 'rendben'))
    return int(bool(hibak))


if __name__ == '__main__':
    sys.exit(main())
