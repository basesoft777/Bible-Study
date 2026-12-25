#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: a `regi_proba` mező soronkénti, valódi mérése a beadandó LSJ- és LXX-cserékhez.

    python naplok/BEOLVASZTAS/tobbi/regi_proba.py [--ellenoriz]

A mező alakját a beolvasztó köti (`beolvaszt.proba_bont`): görög sornál a harmadik rész `nem_keresheto: <miért>`, a mérés
a `<miért>` szövegében és a helyek mezőben áll.

LSJ (a régi cellából és az új szövegből számolva; a szülőszócikk-jelzés nem számít):
  (a) az egész cella modul-sablon (`szaraz_proba.sablon`): a sablon neve és a cella eleje;
  (b) a cella egy részében sablon- vagy Strong-mondat áll: az idézett részlet;
  (c) mindig: a fedettség két iránya (m: régi az újban, p: új a régiben; a görög váz és az angol szavak minimuma) és a régi
      cella első görög szava;
  (d) ha a gép sem (a), sem (b) hibát nem mutat: a vak ítélő jele (`lsj_vak_itelet.tsv`, `lsj_regi_alak.tsv`), kimondva,
      hogy nem gépi. Ha ez sincs, a futás névvel megáll.
LXX: a token versében az LXX_OS hányszor adja az új és a régi Strongot, és a régi Strong ezen az alakon hányszor áll a
TAGNT-ben. Csak akkor `hibas`, ha a régi 0 és az új legalább 1; különben megáll.

`--ellenoriz`: a tárolt `lsj_csere_irhato.tsv` és `lxx_csere_irhato.tsv` mezőjét újraszámolja; eltérésnél 1-es kód.
Beírt fán a régi cella a lista `regi` mezőjéből jön. Csak olvas. TSV-olvasás split('\t').
"""
import argparse
import collections
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.dont_write_bytecode = True

ITT = os.path.dirname(os.path.abspath(__file__))
GY = os.path.dirname(os.path.dirname(os.path.dirname(ITT)))
sys.path[:0] = [ITT, os.path.join(GY, 'eszkozok')]
import szaraz_proba as P  # noqa: E402
import lxx_strong_javitas as L  # noqa: E402
from lsj_vak_minta import tabla, J  # noqa: E402

SABLONNEV = {'nev_helyorzo': 'a modul név-helyőrzője', 'no_definition': 'a modul „no Definition found” sablonja',
             'strong_mondat': 'Strong-mondat'}
VAK = {'mas': 'más szó szócikke', 'vegyes': 'idegen szöveggel kevert'}
_JELZES = re.compile(r'^Az LSJ-ben önálló szócikke nincs; .*?tárgyalja\. ')
_GOROG = re.compile('[\u0370-\u03ff\u1f00-\u1fff]')
_CACHE = {}


class RegiProbaHiba(Exception):
    pass


def tiszta(s):
    """Az idézet a mező elválasztói (`::`, `;;`, tabulátor) nélkül."""
    s = ' '.join(s.split())
    while '::' in s:
        s = s.replace('::', ':')
    while ';;' in s:
        s = s.replace(';;', ';')
    return s


def vag(s, n):
    s = ' '.join(s.split())
    if len(s) > n:
        s = s[:n].rsplit(' ', 1)[0] + ' …'
    return s


def vak_adat():
    if 'vak' not in _CACHE:
        _CACHE['vak'] = ({r['strong']: r for r in tabla('lsj_vak_itelet.tsv') if r['masik_fajta'] == 'modul'},
                         {r['strong']: r for r in tabla('lsj_regi_alak.tsv')})
    return _CACHE['vak']


def reszlet(regi):
    """A cella egy részében álló sablon- vagy Strong-mondat: (a fajta neve, az idézet), vagy None."""
    for nev, rx in (('nev_helyorzo', P._NEV_RX), ('no_definition', P._NINCS_RX)):
        m = rx.search(regi)
        if m:
            return nev, vag(m.group(0), 80)
    m = re.search(r'\bG\d{1,4}\b', regi)
    if not m:
        return None
    eleje = max(regi.rfind('. ', 0, m.start()) + 2, m.start() - 80, 0)
    vege = regi.find('.', m.end())
    vege = len(regi) if vege < 0 else vege
    return 'strong_mondat', vag(regi[eleje:min(vege, m.end() + 60)], 140)


def lsj_mezo(strong, regi, uj):
    """(kategória, a `regi_proba` mező értéke)."""
    a, b = P.Elemzett(regi), P.Elemzett(_JELZES.sub('', uj))
    m = min(P.gorog_fed(a, b), P.angol_fed(a, b))
    p = min(P.gorog_fed(b, a), P.angol_fed(b, a))
    reszek = []
    sab = P.sablon(regi)
    res = None if sab else reszlet(regi)
    if sab:
        kat = 'egesz_sablon_' + sab
        reszek.append('a cella egésze %s („%s”)' % (SABLONNEV[sab], vag(regi, 80)))
    elif res:
        kat = 'reszleges_' + res[0]
        reszek.append('a cella egy részében %s áll („%s”)' % (SABLONNEV[res[0]], res[1]))
    reszek.append('m=%s, p=%s (régi az újban, új a régiben)' % (('%.2f' % m).replace('.', ','), ('%.2f' % p).replace('.', ',')))
    elso = next((w for w in regi.split() if _GOROG.search(w)), '').strip(',.;:()[]')
    reszek.append('a régi cella első görög szava: %s' % (elso or 'nincs'))
    if not sab and not res:
        vak, ra = vak_adat()
        v, r = vak.get(strong), ra.get(strong)
        if v and v['masik_itelet'] in VAK:
            kat = 'vak_' + v['masik_itelet']
            reszek.append('nem gépi: a vak ítélő szerint a régi szöveg %s (claude-opus-5-6, 2026-12-23; lsj_vak_itelet.tsv)'
                          % VAK[v['masik_itelet']])
        elif r and r['eredmeny'] == 'regi_vegyes_gepi':
            kat = 'vak_regi_vegyes_gepi'
            reszek.append('a vak ítélő a régi elejét jónak látta, de az új teljes szövege benne van a régiben, és a régiben '
                          'más is áll (lsj_regi_alak.tsv: regi_vegyes_gepi)')
        else:
            raise RegiProbaHiba('%s: a régi cellában sem gépi, sem vak ítélet szerinti hiba nincs' % strong)
    return kat, 'hibas::Strong_padded=%s::nem_keresheto: %s' % (
        strong, tiszta('görög szócikk, héber szó nem változik; mérés: ' + ', '.join(reszek)))


def lxx_indexek():
    if 'lxx' not in _CACHE:
        konk = os.path.join(GY, 'konkordancia')
        ix = L.lxx_os_index(konk)[0]
        tagnt = collections.Counter()
        for r in L.tsv(os.path.join(konk, 'TAGNT_kivonat.tsv'))[1]:
            for s in r['Strong-szám'].split('+'):
                if s.strip():
                    tagnt[(L.alak_norm(r['Ragozott alak']), L.strong_g(s))] += 1
        _CACHE['lxx'] = (ix, tagnt)
    return _CACHE['lxx']


def lxx_mezo(r):
    """(kategória, a `regi_proba` mező értéke) egy `lxx_kiserolap.tsv` sorra."""
    ix, tagnt = lxx_indexek()
    helyek = [v for v in r['karoli'].split(';') if v]
    db = collections.Counter()
    for v in helyek:
        for (s, _l), n in ix.get(v, {}).get(r['alak_norm'], {}).items():
            db[s] += n
    uj, regi = db[r['uj']], db[r['regi']]
    if not helyek or regi or not uj:
        raise RegiProbaHiba('%s: az LXX_OS a versben a régi %s Strongot %d-szor, az új %s Strongot %d-szor adja'
                            % (r['xml_id'], r['regi'], regi, r['uj'], uj))
    t = tagnt[(r['alak_norm'], r['regi'])]
    return ('lxx_tagnt_regi_van' if t else 'lxx_tagnt_regi_nincs'), \
        'hibas::%s::nem_keresheto: %s' % (
            '; '.join(helyek), tiszta('görög Strong-szám cseréje, héber szó nem változik; mérés: az LXX_OS a token versében '
                                      'ezen az alakon (%s) az új %s Strongot %d-szor, a régi %s Strongot %d-szor adja; a régi '
                                      'Strong ezen az alakon a TAGNT-ben %d-szor áll'
                                      % (r['alak_norm'], r['uj'], uj, r['regi'], regi, t)))


def tarolt_sorok():
    """[(azonosító, a tárolt mező, újraszámoló)] a két beadandó listából."""
    nyers = J.nyers_tabla(os.path.join(GY, J.NYERS))
    ki = []
    for r in tabla('lsj_csere_irhato.tsv'):
        s = r['kulcs'].partition('=')[2]
        if nyers[s] not in (r['regi'], r['uj']):
            raise RegiProbaHiba('%s: a lista `regi` mezője nem a mai cella, és a cella nem is a beírt szöveg' % s)
        ki.append((s, r['regi_proba'], lambda s=s, r=r: lsj_mezo(s, r['regi'], r['uj'])))
    kis = {r['xml_id']: r for r in tabla('lxx_kiserolap.tsv')}
    for r in tabla('lxx_csere_irhato.tsv'):
        x = r['kulcs'].partition('=')[2]
        ki.append((x, r['regi_proba'], lambda x=x: lxx_mezo(kis[x])))
    return ki


def vizsgal(sorok):
    """(eltérő azonosítók, {kategória: darab})."""
    elter, db = [], collections.Counter()
    for azon, tarolt, szamol in sorok:
        kat, ertek = szamol()
        db[kat] += 1
        if ertek != tarolt:
            elter.append(azon)
    return elter, db


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--ellenoriz', action='store_true')
    a = ap.parse_args(argv)
    try:
        sorok = tarolt_sorok()
        elter, db = vizsgal(sorok)
    except RegiProbaHiba as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 1
    print('regi_proba: %d sor; kategóriák:' % len(sorok))
    for k, n in sorted(db.items()):
        print('  %4d %s' % (n, k))
    if a.ellenoriz:
        print('eltérő mező: %d%s' % (len(elter), ': ' + ' '.join(elter[:20]) if elter else ''))
        return 1 if elter else 0
    return 0


if __name__ == '__main__':
    sys.exit(main())
