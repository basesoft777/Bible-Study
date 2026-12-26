#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KI23.3: a `regi_proba` mező soronkénti, valódi mérése a beadandó LSJ- és LXX-cserékhez.

    python naplok/BEOLVASZTAS/tobbi/regi_proba.py [--ir | --ellenoriz]

A mező alakja (kapitányi döntés, 2026-12-25; a beolvasztó görög sornál csak a `nem_keresheto` részt fogadja el):
  gépi mérés:    hibas::<hely>::nem_keresheto: merve: naplok/BEOLVASZTAS/tobbi/regi_proba_meres.tsv#<sorkulcs>
  kézi ítélet:   nem_eldontheto::<hely>::nem_keresheto: <a mérés>::kezi: <ki> | <dátum> | <miért>
A mérési táblát (`sorkulcs tabla kulcs mezo regi uj mit_mert eredmeny proveniencia`) az `--ir` írja a két beadandó listából,
csak a gépi mérésű sorokkal. A kézi ítéletek: `regi_proba_itelet.tsv`.

LSJ (a régi cellából és az új szövegből számolva; a szülőszócikk-jelzés nem számít):
  (a) az egész cella modul-sablon (`szaraz_proba.sablon`): a sablon neve és a cella eleje;
  (b) a cella egy részében sablon- vagy Strong-mondat áll: az idézett részlet;
  (c) mindig: a fedettség két iránya (m: régi az újban, p: új a régiben; a görög váz és az angol szavak minimuma) és a régi
      cella első görög szava;
  (d) gépi `hibas`: (a), (b), vagy m és p is 0,5 alatt van (más szócikk; a `szaraz_proba.py` előre rögzített 5. szabálya).
      Minden más sorhoz kézi ítélet kell; ha nincs, a futás névvel megáll.
LXX: a token versében az LXX_OS hányszor adja az új és a régi Strongot, és a régi Strong ezen az alakon hányszor áll a
TAGNT-ben. Csak akkor `hibas`, ha a régi 0 és az új legalább 1; különben megáll.

`--ellenoriz`: a tárolt `lsj_csere_irhato.tsv` és `lxx_csere_irhato.tsv` mezőjét és a mérési táblát újraszámolja;
eltérésnél 1-es kód.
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
MERES = 'naplok/BEOLVASZTAS/tobbi/regi_proba_meres.tsv'
ITELET = 'regi_proba_itelet.tsv'
MERES_FEJ = ('sorkulcs', 'tabla', 'kulcs', 'mezo', 'regi', 'uj', 'mit_mert', 'eredmeny', 'proveniencia')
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


def iteletek():
    if 'itelet' not in _CACHE:
        _CACHE['itelet'] = {r['strong']: r for r in tabla(ITELET)}
    return _CACHE['itelet']


def mert_mezo(helyek, sorkulcs):
    return 'hibas::%s::nem_keresheto: merve: %s#%s' % (helyek, MERES, sorkulcs)


def reszlet(regi):
    """A cella egy részében álló sablon- vagy Strong-mondat: (a fajta neve, az idézet), vagy None."""
    for nev, rx in (('nev_helyorzo', P._NEV_RX), ('no_definition', P._NINCS_RX)):
        m = rx.search(regi)
        if m:
            return nev, vag(m.group(0), 80)
    m = re.search(r'\bG\d{1,4}\b', regi)
    if not m:
        return None
    pont = regi.rfind('. ', 0, m.start())
    eleje = max(pont + 2 if pont >= 0 else 0, m.start() - 80)
    vege = regi.find('.', m.end())
    vege = len(regi) if vege < 0 else vege
    return 'strong_mondat', vag(regi[eleje:min(vege, m.end() + 60)], 140)


def lsj_meres(strong, regi, uj):
    """(kategória, a mérés egy mondatban)."""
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
        kat = 'mas_szocikk' if m < 0.5 and p < 0.5 else 'kezi'
        if kat == 'mas_szocikk':
            reszek.append('a két arány 0,5 alatt: a régi cella más szócikk szövege')
    return kat, tiszta('a régi cella és az új Perseus-szócikk összevetése: ' + ', '.join(reszek))


def lsj_mezo(strong, regi, uj):
    """(kategória, a `regi_proba` mező értéke)."""
    kat, mit = lsj_meres(strong, regi, uj)
    hely = 'Strong_padded=' + strong
    if kat != 'kezi':
        return kat, mert_mezo(hely, 'lsj-' + strong)
    k = iteletek().get(strong)
    if k is None:
        raise RegiProbaHiba('%s: a régi cellában gépi hiba nincs, és kézi ítélet sincs' % strong)
    return kat, 'nem_eldontheto::%s::nem_keresheto: görög szócikk, héber szó nem változik; %s::kezi: %s | %s | %s' % (
        hely, mit, k['ki'], k['datum'], tiszta(k['miert']))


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


def lxx_meres(r):
    """(kategória, a mérés egy mondatban, a megnézett helyek) egy `lxx_kiserolap.tsv` sorra."""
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
    return ('lxx_tagnt_regi_van' if t else 'lxx_tagnt_regi_nincs',
            tiszta('az LXX_OS a token versében ezen az alakon (%s) az új %s Strongot %d-szor, a régi %s Strongot %d-szor adja; '
                   'a régi Strong ezen az alakon a TAGNT-ben %d-szor áll'
                   % (r['alak_norm'], r['uj'], uj, r['regi'], regi, t)), '; '.join(helyek))


def lxx_mezo(r):
    """(kategória, a `regi_proba` mező értéke) egy `lxx_kiserolap.tsv` sorra."""
    kat, _mit, helyek = lxx_meres(r)
    return kat, mert_mezo(helyek, 'lxx-' + r['xml_id'])


def meres_szoveg():
    """A mérési tábla teljes szövege a két beadandó listából (a kézi ítéletű sorok nélkül)."""
    ki = []
    for r in tabla('lsj_csere_irhato.tsv'):
        s = r['kulcs'].partition('=')[2]
        kat, mit = lsj_meres(s, r['regi'], r['uj'])
        if kat != 'kezi':
            ki.append(('lsj-' + s, r, mit, 'scope=%s | forras=naplok/BEOLVASZTAS/tobbi/lsj_csere_irhato.tsv (regi, uj) (regi_proba.py) | ts=2026-12-25'
                       % r['kulcs']))
    kis = {r['xml_id']: r for r in tabla('lxx_kiserolap.tsv')}
    for r in tabla('lxx_csere_irhato.tsv'):
        x = r['kulcs'].partition('=')[2]
        ki.append(('lxx-' + x, r, lxx_meres(kis[x])[1], 'scope=%s | forras=konkordancia/LXX_OS/*.tsv × '
                   'konkordancia/TAGNT_kivonat.tsv (regi_proba.py) | ts=2026-12-25' % r['kulcs']))
    sorok = [(k, r['tabla'], r['kulcs'], r['mezo'], r['regi'], r['uj'], mit, 'hibas', prov) for k, r, mit, prov in ki]
    return ('# GENERÁLT: naplok/BEOLVASZTAS/tobbi/regi_proba.py --ir | scope=a beadandó LSJ- és LXX-cserék gépi mérésű sorai | '
            'forras=lsj_csere_irhato.tsv + lxx_csere_irhato.tsv | ts=2026-12-25\n'
            + '\n'.join('\t'.join(x) for x in [MERES_FEJ] + sorok) + '\n')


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
    mod = ap.add_mutually_exclusive_group()
    mod.add_argument('--ellenoriz', action='store_true')
    mod.add_argument('--ir', action='store_true')
    a = ap.parse_args(argv)
    try:
        sorok = tarolt_sorok()
        elter, db = vizsgal(sorok)
        felesleg = sorted(set(iteletek()) - {azon for azon, t, _ in sorok if '::kezi: ' in t})
        meres = meres_szoveg()
    except RegiProbaHiba as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 1
    print('regi_proba: %d sor; kategóriák:' % len(sorok))
    for k, n in sorted(db.items()):
        print('  %4d %s' % (n, k))
    ut = os.path.join(GY, *MERES.split('/'))
    if a.ir:
        with open(ut, 'w', encoding='utf-8', newline='\n') as f:
            f.write(meres)
    if a.ellenoriz:
        with open(ut, encoding='utf-8', newline='') as f:
            mas = f.read() != meres
        print('eltérő mező: %d%s; a mérési tábla %s; fölösleges kézi ítélet: %s' % (
            len(elter), ': ' + ' '.join(elter[:20]) if elter else '', 'ELTÉR' if mas else 'azonos', ' '.join(felesleg) or 'nincs'))
        return 1 if elter or mas or felesleg else 0
    return 0


if __name__ == '__main__':
    sys.exit(main())
