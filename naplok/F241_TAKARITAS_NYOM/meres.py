"""Az írásjel-takarítás törlései a teljes szótári anyagon (a javítótábla után), cellánként és okonként.

    python naplok/F241_TAKARITAS_NYOM/meres.py [--ir]      # a repó gyökeréből; --ir: takaritas_meres.tsv

Csak azok a cellák, amelyekben írásjel törlődik (a csak szóközt vagy kódjelet érintő törlés kimarad). A cella oka a legsúlyosabb
törlésé: kieses > eldontetlen > irasirany. Összeveti a törlésekből felépített szöveget a takarítottal (hiánytalanság).

A generátor az okot az írásjelek alakjából adja. A „, )” alak héber szósor után kétértelmű: vagy szó esett ki, vagy a vessző
csúszott a sor végére. Ezt itt a Sefaria BDB-szövege dönti el (repón kívül, `PARDES_TANU_BDB`): ha ott ugyanaz a szósor fordított
rendben, közvetlenül a zárójel előtt áll, semmi nem esett ki, a törlés `irasirany`, és a `tanu` oszlop a tanúhely lenyomata.
Archívum nélkül a mérés megáll.
"""
import collections
import dataclasses
import hashlib
import html
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.dirname(os.path.dirname(ITT))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok', 'tanu'))
import tanu  # noqa: E402
from lapgen.bemenet import kartya as K  # noqa: E402
from lapgen.bemenet.jelolt import Jelolt  # noqa: E402

RANG = (K.TAKARITAS_KIESES, K.TAKARITAS_ELDONTETLEN, K.TAKARITAS_IRASIRANY)


HEBER_SZO = '[\u05d0-\u05ea]+'
SZOSOR_RX = re.compile('(?:%s[ ,]+)+%s$' % (HEBER_SZO, HEBER_SZO))


def massalhangzok(szoveg):
    """A szöveg pontozás, irányjel és HTML-jelölés nélkül."""
    szoveg = unicodedata.normalize('NFD', html.unescape(re.sub(r'<[^>]+>', '', szoveg)))
    return re.sub(r'\s+', ' ', re.sub('[\u0591-\u05c7\u200e\u200f]', '', szoveg))


def iranytanu(sefaria, strong, elotte, torolt):
    """A tanúhely lenyomata, ha a „, )” előtti héber szósor a Sefariában fordítva, hiány nélkül áll; különben ''."""
    sor = SZOSOR_RX.search(massalhangzok(elotte))
    if not sor or not re.match(r',\s+\)', torolt):
        return ''
    rx = re.compile('[ ,]+'.join(reversed(re.findall(HEBER_SZO, sor[0]))) + r'\)')
    for nev, darabok in sefaria.get(strong[1:].lstrip('0'), ()):
        m = rx.search(massalhangzok(' '.join(darabok)))
        if m:
            return 'SEFARIA_BDB::%s::sha256:%s' % (nev, hashlib.sha256(m[0].encode('utf-8')).hexdigest()[:16])
    return ''


def tabla(ut):
    with open(os.path.join(GYOKER, *ut.split('/')), encoding='utf-8') as f:
        sorok = [s.rstrip('\r\n').split('\t') for s in f if s.strip() and not s.startswith('#')]
    return [dict(zip(sorok[0], s)) for s in sorok[1:]]


def cellak():
    csere = collections.defaultdict(list)
    for r in tabla('adat/szotar_hu_javitas.tsv'):
        csere[r['szotar'], r['strong'], r['kulcs']].append((r['hibas_alak'], r['javitott_alak']))
    nyers = [('BDB', r['strong'], r['sorszam'], r['szoveg_hu']) for r in tabla('adat/bdb_szakasz_hu.tsv')]
    nyers += [('Thayer', r['strong'], r['jelentes_szam'], r['forditas_hu']) for r in tabla('adat/forditasok.tsv')
              if r['szotar'] == 'Thayer' and r['allapot'] != 'elavult' and re.fullmatch(r'sz\d+', r['jelentes_szam'])]
    for szotar, strong, kulcs, szoveg in nyers:
        for hibas, jo in csere[szotar, strong, kulcs]:
            szoveg = szoveg.replace(hibas, jo)
        if szoveg:
            yield szotar, strong, kulcs, szoveg


def main():
    if not os.path.isdir(tanu.CACHE):
        print('HIBA: a Sefaria BDB-archívuma nem érhető el (%s): a mérés nem fut' % tanu.CACHE, file=sys.stderr)
        return 2
    sefaria = tanu.sefaria_betolt(tanu.CACHE)
    ki, hely, cella, szavak, hianyos = [], collections.Counter(), collections.Counter(), set(), 0
    for szotar, strong, kulcs, szoveg in cellak():
        bek = K.Bekezdes([Jelolt(szoveg, 'B18', 'szoveg_hu', strong)])
        torlesek = K.takaritas(bek)
        epitett = szoveg
        for t in reversed(torlesek):
            epitett = epitett[:t.kezd] + t.maradt + epitett[t.kezd + len(t.torolt):]
        hianyos += epitett != bek.szoveg()
        okok, tanuk = [], []
        for t in torlesek:
            if t.ok not in RANG:
                continue
            tanuhely = (iranytanu(sefaria, strong, szoveg[:t.kezd], t.torolt)
                        if szotar == 'BDB' and t.ok == K.TAKARITAS_KIESES else '')
            if tanuhely:
                t = dataclasses.replace(t, ok=K.TAKARITAS_IRASIRANY)
                tanuk.append(tanuhely)
                print('tanú szerint írásirány: %s/%s' % (strong, kulcs))
            okok.append(t)
        if not okok:
            continue
        ok = min((t.ok for t in okok), key=RANG.index)
        hely.update((szotar, t.ok) for t in okok)
        cella[szotar, ok] += 1
        szavak.add(strong)
        ki.append((szotar, strong, kulcs, ok, str(len(okok)), ' | '.join(t.torolt.strip() for t in okok),
                   ' | '.join(tanuk) or '-'))
    print('cella %d, szó %d, hiányos nyom %d' % (len(ki), len(szavak), hianyos))
    for nev, db in (('törlés', hely), ('cella', cella)):
        for (szotar, ok), n in sorted(db.items()):
            print('%s\t%s\t%s\t%d' % (nev, szotar, ok, n))
    if '--ir' in sys.argv:
        with open(os.path.join(ITT, 'takaritas_meres.tsv'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('# GENERÁLT: naplok/F241_TAKARITAS_NYOM/meres.py — kézzel nem szerkesztendő\n')
            f.write('# scope=minden magyar BDB- és Thayer-szakasz a javítótábla után | forras=adat/bdb_szakasz_hu.tsv, adat/forditasok.tsv, '
                    'adat/szotar_hu_javitas.tsv, SEFARIA_BDB (repón kívül) | ts=2026-12-25\n')
            for sor in [('szotar', 'strong', 'szakasz', 'ok', 'torlesek', 'torolt_jelek', 'tanu')] + ki:
                f.write('\t'.join(re.sub(r'\s', ' ', c) for c in sor) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
