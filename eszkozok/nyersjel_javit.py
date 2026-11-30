"""nyersjel_javit.py — a szótári magyar szöveg nyers jeleinek gépi javítása a B78 javítótáblán át (F0.70).

Szabályok (0 USD, determinisztikus):
  1. „[ET]” — a forrás belső jele (a D41 O65 sorainak mintájára): a jel és az előtte álló szóköz törlődik.
  2. „,;” (a vessző és a pontosvessző között elveszett elem) — a vessző törlődik, a pontosvessző marad
     („Rec., ; ; 1Kor” → „Rec.; 1Kor”); a lánc egyetlen pontosvesszővé fogy.
A forrásszöveg (`bdb_szakaszok.tsv`, `Thayer_teljes.tsv`, `forditasok.tsv`, `bdb_szakasz_hu.tsv`) nem íródik át (DT28,
a `forras_hash`); a javítás a `adat/szotar_hu_javitas.tsv` (SEMA 2.77) pontos egyezésű cseréi: soronként egy-egy hely,
annyi környezettel, hogy a hibás alak a sor szövegében pontosan egyszer álljon, és a javított alak maga ne hordozzon
nyers jelet (a betöltő kapui). A sorok a tábla végére kerülnek, a meglévő sorok után, a sorok sorrendjében.

Használat:
    python eszkozok/nyersjel_javit.py            száraz futás: hány sor jönne, minta
    python eszkozok/nyersjel_javit.py --ir       a sorok hozzáírása az adat/szotar_hu_javitas.tsv-hez
"""
import argparse
import datetime
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(ESZKOZOK)
sys.path.insert(0, ESZKOZOK)

TABLA = os.path.join(GYOKER, 'adat', 'szotar_hu_javitas.tsv')
TETEL = 'F0.70'
DONTES_REF = ('F0.70 DT-F0n (a szerkesztő kérése és kerete, 2026-11-30; az „[ET]” a D41 O65 mintája; a szabály '
              'gépi, 0 USD)')
RX = re.compile(r'\s?\[ET\]|\s*(?:,\s*)+;(?:\s*;)*')
_NYERS_RX = re.compile(r'\[ET\]|,\s*;')
INDOK = {
    'ET': 'az „[ET]” a forrás belső jele (az angol Thayer-szövegben is ott áll; a D41 O65 sorainak mintája): törölve',
    'VP': 'a „,;” a forrás írásjel-maradéka (a vessző és a pontosvessző között elveszett elem; az angol forrásban is '
          'ott áll): a vessző törölve, a pontosvessző marad',
}


def _csere(m):
    return ';' if ',' in m.group(0) else ''


def _faj(m):
    return 'ET' if '[ET]' in m.group(0) else 'VP'


def sor_javitasok(szoveg):
    """[(hibás alak, javított alak, fajta)] — a szöveg minden szabály szerinti helyére egy sor, a sorrendben
    egymás után alkalmazva egyértelmű (a hibás alak az alkalmazás pillanatában pontosan egyszer áll)."""
    ki, mun, poz = [], szoveg, 0
    while True:
        m = RX.search(mun, poz)
        if not m:
            return ki, mun
        fajta = _faj(m)
        eredmeny = None
        for bal in (0, 6, 12, 20, 30, 45, 60, 90):
            for jobb in (0, 6, 12, 20, 30):
                a, b = max(0, m.start() - bal), min(len(mun), m.end() + jobb)
                valtozott = True
                while valtozott:                       # a szélen átlógó találatot egészben vesszük
                    valtozott = False
                    for x in RX.finditer(mun):
                        if x.start() < a < x.end():
                            a, valtozott = x.start(), True
                        if x.start() < b < x.end():
                            b, valtozott = x.end(), True
                hibas = mun[a:b]
                javitott = RX.sub(_csere, hibas)
                if (hibas == hibas.strip() and javitott == javitott.strip() and javitott
                        and mun.count(hibas) == 1 and not _NYERS_RX.search(javitott) and javitott != hibas
                        and '\t' not in hibas and '\t' not in javitott):
                    eredmeny = (a, b, hibas, javitott)
                    break
            if eredmeny:
                break
        if not eredmeny:
            return ki, mun + ''       # a maradék: nincs egyértelmű sor (jelentés)
        a, b, hibas, javitott = eredmeny
        ki.append((hibas, javitott, fajta))
        mun = mun[:a] + javitott + mun[b:]
        poz = a + len(javitott)


def forras_sorok():
    """(szótár, Strong, kulcs, a B78 meglévő soraival javított magyar szöveg) minden szótári sorra."""
    from lapgen import bemenet
    from lapgen.bemenet import gerinc as gerinc_be
    from lapgen.bemenet.szotar_javitas import b78_szotar_hu_javitas
    from lapgen.szamitas import szocikkek as SZ
    from lapgen.szoveg import MotivumId
    b = bemenet.Bemenet(GYOKER)
    g = gerinc_be.gerinc(b)
    forditasok = SZ._Forrasok(b, MotivumId('ISTENTISZT-001')).forditasok
    jav = b78_szotar_hu_javitas(b)
    for s in sorted(g._bdb_sz):
        for k, r in sorted(g._bdb_hu_javitott(s).items(), key=lambda x: int(x[0])):
            yield 'BDB', s, k, r.get('szoveg_hu') or ''
    for s, szak in sorted(g._thayer_szakaszok().items()):
        for r in sorted(szak, key=lambda x: int(x['sorszam'])):
            if r['utvonal'] == gerinc_be._UT_CIM:
                continue
            kulcs = 'sz%s' % r['sorszam']
            f = (forditasok.nyers('Thayer', s, s, kulcs, 'forditas_hu')
                 or forditasok.nyers('Thayer', s, s[0] + str(int(s[1:])), kulcs, 'forditas_hu'))
            if f and f[0]:
                yield 'Thayer', s, kulcs, jav.javit('Thayer', s, kulcs, f[0])


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ir', action='store_true', help='a sorok hozzáírása a javítótáblához')
    a = ap.parse_args()
    uj, maradek, db = [], [], {}
    ts = datetime.date.today().isoformat()
    for szotar, strong, kulcs, szoveg in forras_sorok():
        if not _NYERS_RX.search(szoveg):
            continue
        sorok, vegso = sor_javitasok(szoveg)
        for hibas, javitott, fajta in sorok:
            uj.append((szotar, strong, kulcs, hibas, javitott, fajta))
            db[(szotar, fajta)] = db.get((szotar, fajta), 0) + 1
        if _NYERS_RX.search(vegso):
            maradek.append((szotar, strong, kulcs))
    for k in sorted(db):
        print('%s %s: %d sor' % (k[0], k[1], db[k]))
    print('összesen %d új sor; kezeletlen maradék sor: %d %s' % (len(uj), len(maradek), maradek[:5]))
    if not a.ir:
        for x in uj[:4]:
            print('  minta:', x)
        return
    with open(TABLA, encoding='utf-8', newline='') as f:
        eredeti = f.read()
    sorok_regi = eredeti.split('\n')
    with open(TABLA, encoding='utf-8', newline='') as f:
        masodik = f.read()
    if masodik != eredeti or '\r' in eredeti:
        sys.exit('MEGÁLLÁS: a tábla olvasása nem egyezik / CRLF')
    prov = 'manual | scope=F0.70 nyers jelek (szabály) | forras=eszkozok/nyersjel_javit.py | ts=%s' % ts
    uj_sorok = ['\t'.join((sz, st, ku, h, j, TETEL, INDOK[fa], DONTES_REF, prov)) for sz, st, ku, h, j, fa in uj]
    if not eredeti.endswith('\n'):
        sys.exit('MEGÁLLÁS: a tábla nem újsorral végződik')
    with open(TABLA, 'w', encoding='utf-8', newline='') as f:
        f.write(eredeti + '\n'.join(uj_sorok) + '\n')
    with open(TABLA, encoding='utf-8', newline='') as f:
        utana = f.read()
    if not utana.startswith(eredeti) or utana.split('\n')[:len(sorok_regi) - 1] != sorok_regi[:-1]:
        sys.exit('MEGÁLLÁS: a meglévő sorok megváltoztak')
    print('hozzáírva: %d sor a %s fájlhoz' % (len(uj_sorok), os.path.relpath(TABLA, GYOKER)))


if __name__ == '__main__':
    main()
