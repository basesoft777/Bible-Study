"""F241-KI25.1 — a négy látszó generátorhiba számlálói. Csak olvas; lapot nem generál.

Használat: python naplok/KI25_1/szamlalo.py [--lapok <mappa a *_TUDOMANYOS.md fájlokkal>]
  doi     verzió-DOI a megadott lapokon és az olvasói névtáblában
  n137    csukott „(N hivatkozás)” sor, amelyben N-nél kevesebb hely látszik (a megadott lapokon)
  n149    a 4.K3 kulcsszava szótári alakonként (a mai szabály) és szócsaládonként, minden bekapcsolt motívumon
  h7451   a kiírt címszó mellett másik szó rövid jelentése (a motívum saját szavai és a versek többi héber szava)
"""
import argparse
import glob
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))

from lapgen import bemenet, konfig  # noqa: E402
from lapgen.bemenet import karoli_szo as karoli_be  # noqa: E402
from lapgen.szamitas import szocikkek as sz  # noqa: E402
from lapgen.szamitas import szotari_karoli as SK  # noqa: E402
from lapgen.szoveg import MotivumId, Strong  # noqa: E402

VERZIO_DOI = ('24141612', '24141884', '24141950')
FUTAM = re.compile(r'<summary>([^\n]*?) \((\d+) hivatkozás\)</summary>\n\n(.*?)</details>', re.S)


def lapok(mappa):
    for ut in sorted(glob.glob(os.path.join(mappa, '*_TUDOMANYOS.md'))):
        with open(ut, encoding='utf-8') as f:
            yield os.path.basename(ut).split('_')[0], f.read()


def motivumok():
    with open(os.path.join(GYOKER, 'adat', 'motivumok.tsv'), encoding='utf-8') as f:
        return [s.split('\t')[0] for s in f if re.match(r'[A-Z]+-\d', s)]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--lapok', default=os.path.join(GYOKER, 'lexikon'))
    a = ap.parse_args()
    print('== doi (lapok: %s)' % a.lapok)
    for nev, t in lapok(a.lapok):
        n = sum(t.count(d) for d in VERZIO_DOI)
        if n:
            print('%s: %d verzió-DOI' % (nev, n))
    with open(os.path.join(GYOKER, 'adat', 'olvasoi_nevtabla.tsv'), encoding='utf-8') as f:
        print('névtábla:', [s.split('\t')[1] for s in f if s.startswith('kiadasi_adat') and any(d in s for d in VERZIO_DOI)])
    print('== n137')
    for nev, t in lapok(a.lapok):
        sorok = [(m.group(1), int(m.group(2)), len(re.findall(r'\d+:\d+', m.group(3)))) for m in FUTAM.finditer(t)]
        hiba = [s for s in sorok if s[2] < s[1]]
        if sorok:
            print('%s: %d csukott sorból %d-ben látszik kevesebb: %s' % (
                nev, len(sorok), len(hiba), '; '.join('%s: %d helyett %d' % s for s in hiba)))
    b = bemenet.Bemenet(GYOKER)
    print('== n149')
    for nev in motivumok():
        if not karoli_be.b53_karoli_pontok(b, MotivumId(nev)):
            continue
        f = sz._Forrasok(b, MotivumId(nev))
        szamolo = SK._Szamolo(f)
        mai = szamolo.kulcsszavak(f.sorok)
        for k in mai:
            csoport = [s for s in f.sorok if SK._komb(s) == k and szamolo.szavak(s)]
            alak = [(l, len(h)) for l, _a, h in szamolo.megfelelok(csoport)]
            kuszob = konfig.KAROLI_KULCS_ARANY * len(csoport)
            # új kulcsszó: a család eléri a felét, de a szótári alakja egyedül nem
            uj = [(l, len(h)) for l, _a, h in szamolo.szocsalad(szamolo.megfelelok(csoport))
                  if len(h) >= kuszob and dict(alak)[l] < kuszob]
            print('%s %s: %d hely; mai kulcsszó: %s; leggyakoribb alakok: %s; csak szócsaládonként kulcsszó: %s' % (
                nev, '+'.join(sorted(k)), len(csoport), mai[k], alak[:3], uj))
    print('== h7451')
    for nev in motivumok():
        f = sz._Forrasok(b, MotivumId(nev))
        sajat = {s.kod for x in f.sorok for s in x.strongok if s.heber}
        allo = {s[0] for kod in {v.kod for v in f.versek} for s in f.kiejtes._tahot.sorok(kod)}
        ki = []
        for kod in sorted(allo & set(f.rovid._alsorok())):
            regi, uj = f.rovid.magyar(Strong(kod)), f.rovid.magyar(Strong(kod), f.versek)
            if regi is not None and uj is not None and regi.ertek != uj.ertek:
                ki.append('%s%s „%s” → „%s”' % (kod, ' (saját szó)' if kod in sajat else '', regi.ertek, uj.ertek))
        print('%s: %d %s' % (nev, len(ki), '; '.join(ki)))


if __name__ == '__main__':
    main()
