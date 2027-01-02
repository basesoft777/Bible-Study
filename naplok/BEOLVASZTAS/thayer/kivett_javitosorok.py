#!/usr/bin/env python
"""F241-KI23.4: a foltok által kivett javítósorok hatása megvan-e a beírt táblákban.

  python naplok/BEOLVASZTAS/thayer/kivett_javitosorok.py --alap <a beírás előtti commit> [--lista UT]

Kivett javítósor: az `adat/szotar_hu_javitas.tsv` olyan Thayer-sora, amely az alapban áll, ma nem; és az
`adat/thayer_forras_javitas.tsv` olyan sora, amely az alapban `javitva`, ma nem. Ítélet soronként:
  megvan    a mai lapon álló alak (javítósorok, majd a normalizáló cseréi) a javítás helyén a beírt cellában is áll;
  atirva    a javítás helyén a lista mást ír, és az a javítósor saját `b78:<n>` cseréje (rögzített döntés);
  hianyzik  a javítás nincs a beírt cellában, és a listában sincs róla csere (visszaesés);
  dontes    a javítás nincs a beírt cellában, mert a `NEVEZETT` hely név szerinti döntése a régi alakot tartja.
A `NEVEZETT` helyek sorai név szerint is kiíródnak.
Kilépési kód: 0, ha nincs hiányzó; 1, ha van; 2, ha nincs kivett sor. Ellenpélda: teszt_kivett_javitosorok.py.
"""
import argparse
import collections
import difflib
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')
GY = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
CSERE = 'naplok/BEOLVASZTAS/thayer/irhato_csereterv.tsv'
B78_REF = '4f6b7d45d'          # a `b78:<n>` sorszám a javítótábla sora ebben a commitban (naplok/THAYER_DONTESEK/keszit.py)
# név szerint követett helyek (kapitányi döntés, 2026-12-25); ahol az érték nem üres, a régi alak marad, ez az indoka
NEVEZETT = {('G1105', 'sz2'): 'vak ítélet: a mai táblaszöveg marad (a régit tartotta jobbnak)',
            ('G1188', 'sz2'): '', ('G4750', 'sz3'): ''}


def sorok(szoveg):
    s = [x.rstrip('\r') for x in szoveg.split('\n')]
    s = [x.split('\t') for x in s if x and not x.startswith('#')]
    return [dict(zip(s[0], x)) for x in s[1:]] if s else []


def mai(ut):
    with open(os.path.join(GY, *ut.split('/')), encoding='utf-8', newline='') as f:
        return sorok(f.read())


def regi(ref, ut):
    r = subprocess.run(['git', '-C', GY, 'show', '%s:%s' % (ref, ut)], capture_output=True, check=True)
    return sorok(r.stdout.decode('utf-8'))


def elhelyez(s, spanek, p, regi_h, uj_t):
    """`s`-ben a p helyen álló `regi_h` hosszú szakasz cseréje `uj_t`-re; a korábbi spanek követik."""
    d = len(uj_t) - regi_h
    for x in spanek:
        a, e = x
        if e <= p:
            continue
        if a >= p + regi_h:
            x[0], x[1] = a + d, e + d
        else:
            x[0], x[1] = min(a, p), max(e, p + regi_h) + d
    return s[:p] + uj_t + s[p + regi_h:]


def mai_megjelenes(nyers, javitosorok, alaki):
    """(a mai lapon álló szöveg, a javítósorok helye benne): a nyers cella a javítósorokkal (táblasorrendben), utána a lánc
    szabályból (nem javítósorból) származó cseréivel, ahogy a lapgen eddig megjelenítette."""
    s, spanek = nyers, []
    for h, u in javitosorok:
        p = s.find(h)
        if p < 0:
            spanek.append(None)
            continue
        s = elhelyez(s, [x for x in spanek if x], p, len(h), u)
        spanek.append([p, p + len(u)])
    for regi_t, uj_t in alaki:
        p = s.find(regi_t)
        if p >= 0:
            s = elhelyez(s, [x for x in spanek if x], p, len(regi_t), uj_t)
    return s, spanek


def vizsgal(nyers, javitosorok, alaki, irt):
    """Javítósoronként True, ha a mai lapon álló alak (a javítás a két szomszéd karakterével) a beírt cellában is áll:
    a mai megjelenés és a beírt cella igazításában a javítás helye változatlan."""
    ma, spanek = mai_megjelenes(nyers, javitosorok, alaki)
    hova = [None] * len(ma)             # a mai megjelenés karaktere a beírt cella melyik helyére kerül
    for b in difflib.SequenceMatcher(None, ma, irt, autojunk=False).get_matching_blocks():
        hova[b.a:b.a + b.size] = range(b.b, b.b + b.size)

    def all_(sp):
        a, e = max(sp[0] - 1, 0), min(sp[1] + 1, len(ma))
        x = hova[a:e]
        # összefüggő: a beírt cellában se esett ki, se ékelődött be karakter
        return all(v is not None for v in x) and all(q == p + 1 for p, q in zip(x, x[1:]))
    return [sp is not None and all_(sp) for sp in spanek]


def merj(alap):
    jav0, jav1 = regi(alap, 'adat/szotar_hu_javitas.tsv'), mai('adat/szotar_hu_javitas.tsv')
    kulcs = lambda r: (r['strong'], r['kulcs'], r['hibas_alak'], r['javitott_alak'])
    maradt = {kulcs(r) for r in jav1 if r['szotar'] == 'Thayer'}
    osszes = [r for r in jav0 if r['szotar'] == 'Thayer']
    nyers = {(r['strong'], r['jelentes_szam']): r['forditas_hu'] for r in regi(alap, 'adat/forditasok.tsv')
             if r['szotar'] == 'Thayer'}
    cellak = {(r['strong'], r['jelentes_szam']): r['forditas_hu'] for r in mai('adat/forditasok.tsv')
              if r['szotar'] == 'Thayer'}
    s0 = subprocess.run(['git', '-C', GY, 'show', B78_REF + ':adat/szotar_hu_javitas.tsv'], capture_output=True,
                        check=True).stdout.decode('utf-8').split('\n')
    b78 = {}
    for i, x in enumerate(s0):
        c = x.rstrip('\r').split('\t')
        if c[0] == 'Thayer':
            b78[c[1], c[2], c[3], c[4]] = i + 1
    alaki, szamos = collections.defaultdict(list), collections.defaultdict(list)
    for r in mai(CSERE):
        if r['tabla'] != 'adat/forditasok.tsv':
            continue
        k = dict(x.split('=', 1) for x in r['kulcs'].split('|'))
        ck = (k['strong'], k['jelentes_szam'])
        nk = re.findall(r'b78:(\d+)', r['indok'])
        if not nk:
            alaki[ck].append((r['regi'], r['uj']))
        for n in nk:
            szamos[int(n)].append((ck, r['uj']))
    cella_sorai = collections.defaultdict(list)
    for r in osszes:
        cella_sorai[r['strong'], r['kulcs']].append(r)
    ki = []
    for ck, sorai in cella_sorai.items():
        jo = vizsgal(nyers.get(ck, ''), [(r['hibas_alak'], r['javitott_alak']) for r in sorai], alaki[ck],
                     cellak.get(ck, ''))
        for r, rendben in zip(sorai, jo):
            if kulcs(r) in maradt:
                continue
            irt = cellak.get(ck, '')
            listas = [u for c, u in szamos.get(b78.get(kulcs(r)), []) if c == ck]
            if rendben:
                it = ('megvan', '')
            elif listas and all(u in irt for u in listas):
                it = ('atirva', 'a lista a javítósor helyére maga ír: ' + ' | '.join(u for u in listas if u)[:120])
            elif NEVEZETT.get(ck) and not listas and r['hibas_alak'] in irt:
                it = ('dontes', NEVEZETT[ck])
            else:
                it = ('hianyzik', 'a javított alak nem áll a beírt cellában, a listában nincs róla csere')
            ki.append(('szotar_hu_javitas', r['strong'], r['kulcs'], r['tetel'], r['hibas_alak'], r['javitott_alak']) + it)
    forr1 = {(r['strong'], r['sorszam'], r['sor_poz']): r['allapot'] for r in mai('adat/thayer_forras_javitas.tsv')}
    szak = {(r['strong'], r['sorszam']): r['szoveg'] for r in mai('adat/thayer_szakaszok.tsv')}
    for r in regi(alap, 'adat/thayer_forras_javitas.tsv'):
        k = (r['strong'], r['sorszam'], r['sor_poz'])
        if r['allapot'] != 'javitva' or forr1.get(k) == 'javitva':
            continue
        cella = szak.get((r['strong'], r['sorszam']), '')
        jo = ''.join(r['javitott_alak'].split()) in ''.join(cella.split()) and r['javitott_alak'].strip()
        ki.append(('thayer_forras_javitas', r['strong'], 'sz' + r['sorszam'], r['hiba'], r['elotte'], r['javitott_alak'],
                   'megvan' if jo else 'hianyzik', '' if jo else 'a beszúrt szöveg nincs a szakaszban'))
    return ki


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--alap', required=True)
    ap.add_argument('--lista')
    a = ap.parse_args(argv)
    ki = merj(a.alap)
    hiany = [x for x in ki if x[6] == 'hianyzik']
    for t in ('szotar_hu_javitas', 'thayer_forras_javitas'):
        s = [x for x in ki if x[0] == t]
        c = collections.Counter(x[6] for x in s)
        print('%s: kivett %d / megvan %d / átírva %d / döntés %d / hiányzik %d'
              % (t, len(s), c['megvan'], c['atirva'], c['dontes'], c['hianyzik']))
    c = collections.Counter(x[6] for x in ki)
    print('összesen: kivett %d / megvan %d / átírva %d / döntés %d / hiányzik %d'
          % (len(ki), c['megvan'], c['atirva'], c['dontes'], c['hianyzik']))
    for x in ki:
        if x[0] == 'szotar_hu_javitas' and (x[1], x[2]) in NEVEZETT:
            print('NEVEZETT\t' + '\t'.join(x[1:3] + x[4:]))
    for x in hiany:
        print('HIÁNYZIK\t' + '\t'.join(x[:6] + x[7:]))
    bent = [r for r in mai('adat/szotar_hu_javitas.tsv') if r['szotar'] == 'Thayer']
    print('bent maradt Thayer-javítósor (a lapgen nem alkalmazza): %d' % len(bent))
    for r in bent:
        print('BENT\t' + '\t'.join((r['strong'], r['kulcs'], r['tetel'], r['hibas_alak'], r['javitott_alak'])))
    if a.lista:
        with open(a.lista, 'w', encoding='utf-8', newline='\n') as f:
            f.write('tabla\tstrong\tkulcs\ttetel\thibas\tjavitott\titelet\tindok\n')
            f.write(''.join('\t'.join(x) + '\n' for x in ki))
    return 2 if not ki else 1 if hiany else 0


if __name__ == '__main__':
    sys.exit(main())
