#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
visszaeses_kapu.py -- „ne legyen visszaesés a régi laphoz képest” (DT952, 0. kapu): egy lap új kiadása előtt az új
és a régi (a main-en kiadott) lapot ugyanazokkal az olvasói kapukkal méri, és BUKÁS-t ad, ha az új lapon bármely
kategóriában több a találat, mint a régin.

A szerkesztő célja (2026-11-08): „fontos hogy most már visszaesés ne legyen innen”. A korábbi helyettesítő mérce (a
bájtra azonos kimenet) a régi lap hibáit is megőrizte; ez a kapu a célt méri közvetlenül: a régi lap hibáit nem kell
lemásolni, az egyezés nem cél, csak egyik olvasói hibafajtából sem lehet több.

Kategóriák (mindkét lapon ugyanazzal a szabállyal):
- az olvasói kapu (`olvasoi_kapu.lap_meres`) minden ellenőrzése azonosító és súlyosság szerint (BUKÁS és FIGYELMEZTETÉS
  külön kategória), benne a MINTA, a kerek próza (PROZA_1A, átvett), a lábjegyzet és a VISSZHANG; a darabszám a
  csoportosított találatok `db` összege;
- FORDITASRA_VAR: a „fordításra vár” előfordulása a látható szövegben (a HTML-megjegyzésen kívül).
Mindkét lap az új szerkezet szigorú szabályával mérődik (kivétel nélkül, F178.4): a régi szerkezetű lap kivett szakaszai
(Tartalomjegyzék, Jelmagyarázat, Kolofon) itt nem mentesülnek, mert az olvasó mindkét lapon mindent lát.

Használat:
    python eszkozok/visszaeses_kapu.py ID --uj UJ_LAP [--regi REGI_LAP | --regi-ref REF] [--json FAJL] [--elfogadas TSV]
A régi lap alapból a `REF:lexikon/<ID>_TUDOMANYOS.md` (REF: `origin/main`, ha nincs, `main`).
Névelő-térkép (DT-F241dmy 3.): a LISTA_NEVELO kategóriában a térképpel nem mentesített elem számít. Ha az új lap
térképe a laphoz tartozik, a régi lap térkép nélküli névelői (közöttük idézetből jövők) nem adnak keretet az új lap
nem mentesített elemeinek: a régi darabszám csak a régi lap saját térképével (`<ID>_nevelo.tsv` a lapfájl mellett,
ill. ugyanabban a git-refben) mért érték, anélkül 0. Ha az új lap térképe hiányzik vagy nem a laphoz tartozik, a
kapu mindkét lapot térkép nélkül, szigorúan méri, és ezt kiírja (`TÉRKÉP` sor).
Elfogadás: az `adat/visszaeses_elfogadas.tsv` (SEMA 2.76) pontosan egyező sora (lap, kategória, régi → új) a növekedést
átengedi; a kimenet `ELFOGADVA` sora a nézési csomagba kerül. Az elavult sort (a mérés már nem ez) `ELAVULT ELFOGADÁS` jelzi.
Kilépési kód: 0 = egyik kategóriában sem több (az elfogadottakon túl); 1 = BUKÁS (a kategóriák listájával); 2 = hívási hiba.
"""

import argparse
import json
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

GYOKER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(GYOKER, 'eszkozok'))

import olvasoi_kapu as OK  # noqa: E402
from lapgen import konfig as LK  # noqa: E402
from lapgen import nevelo  # noqa: E402

FORDITASRA_VAR = 'FORDITASRA_VAR'
LISTA_NEVELO = 'LISTA_NEVELO '   # a kategória-kulcs eleje (azonosító és súlyosság)
# Az elfogadási tábla (SEMA 2.76; az integrátor döntése, 2026-11-24): egy növekedés csak lapra és kategóriára szóló,
# indokolt, döntéshez kötött sorral engedhető át, a pontos régi → új darabszámmal (a D19 okonkénti engedélyének mintája).
# Téves szabálytalálatnál nem elfogadás jár, hanem a szabály javítása.
ELFOGADAS_TSV = 'adat/visszaeses_elfogadas.tsv'
ELFOGADAS_OSZLOPOK = ('id', 'kategoria', 'regi', 'uj', 'ok', 'dontes_ref', 'proveniencia')
_MINDIG = re.compile('')     # az új szerkezet jele helyett: minden lap a szigorú szabállyal mérődik


def kategoriak(szoveg, mentes=None):
    """{kategória: darab} egy lapszövegen (`mentes`: a lap névelő-térképe, `olvasoi_kapu.lap_nevelo_mentes`). A kategória `<azonosító> <súlyosság>` vagy FORDITASRA_VAR."""
    eredeti = OK.UJ_SZERKEZET_RX
    OK.UJ_SZERKEZET_RX = _MINDIG
    try:
        talalatok, _megj = OK.lap_meres(szoveg, mentes=mentes)
    finally:
        OK.UJ_SZERKEZET_RX = eredeti
    ki = {}
    for t in talalatok:
        k = '%s %s' % (t['azonosito'], t['sulyossag'])
        ki[k] = ki.get(k, 0) + t.get('db', 1)
    lathato = re.sub(r'<!--.*?-->', '', szoveg, flags=re.S)
    n = lathato.count('fordításra vár')
    if n:
        ki[FORDITASRA_VAR] = n
    return ki


def terkep_a_laphoz(terkep, lap):
    """(mentes, ok): a lap névelő-térképéből a mérő hívható alakja; ha a térkép hiányzik vagy nem a laphoz tartozik,
    (None, az ok szövege), és a mérés szigorú."""
    if terkep is None:
        return None, 'nincs névelő-térkép'
    try:
        idegen = nevelo.terkep_idegen(terkep, lap)
        if idegen:
            return None, 'a névelő-térkép nem a laphoz tartozik (%d sora nincs a lapon)' % idegen
        return nevelo.terkep_mentes(terkep, lap), ''
    except ValueError as e:
        return None, 'a névelő-térkép hibás: %s' % e


def osszevet(regi_szoveg, uj_szoveg, uj_mentes=None, regi_mentes=None):
    """[(kategória, régi, új)] minden kategóriára (rendezve); a visszaesés az, ahol új > régi. Névelő-térképpel mért új
    lapnál (`uj_mentes`) a LISTA_NEVELO régi értéke csak a régi lap saját térképével mérve számít, anélkül 0."""
    regi, uj = kategoriak(regi_szoveg, regi_mentes), kategoriak(uj_szoveg, uj_mentes)
    if uj_mentes is not None and regi_mentes is None:
        regi = {k: (0 if k.startswith(LISTA_NEVELO) else v) for k, v in regi.items()}
    return [(k, regi.get(k, 0), uj.get(k, 0)) for k in sorted(set(regi) | set(uj))]


def visszaesesek(sorok):
    return [s for s in sorok if s[2] > s[1]]


def elfogadasok(ut):
    """Az elfogadási tábla sorai ({oszlop: érték}); hiányzó fájl: üres. Hibás sornál ValueError (SEMA 2.76)."""
    if not os.path.isfile(ut):
        return []
    with open(ut, encoding='utf-8') as f:
        sorok = [s.rstrip('\r\n') for s in f if s.strip()]
    if not sorok or tuple(sorok[0].split('\t')) != ELFOGADAS_OSZLOPOK:
        raise ValueError('%s: a fejléc %s kell' % (ut, '\t'.join(ELFOGADAS_OSZLOPOK)))
    ki, kulcsok = [], set()
    for n, sor in enumerate(sorok[1:], 2):
        mezok = sor.split('\t')
        if len(mezok) != len(ELFOGADAS_OSZLOPOK):
            raise ValueError('%s:%d: %d mező kell' % (ut, n, len(ELFOGADAS_OSZLOPOK)))
        s = dict(zip(ELFOGADAS_OSZLOPOK, mezok))
        try:
            s['regi'], s['uj'] = int(s['regi']), int(s['uj'])
        except ValueError:
            raise ValueError('%s:%d: a regi és az uj egész szám' % (ut, n)) from None
        if s['uj'] <= s['regi']:
            raise ValueError('%s:%d: csak növekedés fogadható el (uj > regi)' % (ut, n))
        for m in ('id', 'kategoria', 'ok', 'dontes_ref', 'proveniencia'):
            if not s[m].strip():
                raise ValueError('%s:%d: üres mező: %s' % (ut, n, m))
        if not s['proveniencia'].startswith(('scope=', 'manual')):
            raise ValueError('%s:%d: a proveniencia `scope=… | forras=… | ts=…` vagy `manual`' % (ut, n))
        kulcs = (s['id'], s['kategoria'])
        if kulcs in kulcsok:
            raise ValueError('%s:%d: kétszer szereplő lap és kategória: %s %s' % ((ut, n) + kulcs))
        kulcsok.add(kulcs)
        ki.append(s)
    return ki


def szetvalaszt(azonosito, rossz, tabla):
    """(elfogadott, maradék): az elfogadott az a növekedés, amelyhez a táblában pontosan egyező sor áll (lap, kategória,
    régi és új darabszám); minden más növekedés megmarad, és BUKÁS-t ad. Elfogadott: [((kat, régi, új), sor)]."""
    by = {(s['id'], s['kategoria']): s for s in tabla}
    elfogadott, maradek = [], []
    for k, r, u in rossz:
        s = by.get((azonosito, k))
        if s is not None and (s['regi'], s['uj']) == (r, u):
            elfogadott.append(((k, r, u), s))
        else:
            maradek.append((k, r, u))
    return elfogadott, maradek


def elavult_elfogadasok(azonosito, sorok, tabla):
    """A lap azon elfogadási sorai, amelyek a mai mérésre már nem illenek (a növekedés megszűnt vagy más lett)."""
    mert = {k: (r, u) for k, r, u in sorok}
    return [s for s in tabla if s['id'] == azonosito and mert.get(s['kategoria']) != (s['regi'], s['uj'])]


def _ref_fajl(ref, utvonal):
    p = subprocess.run(['git', 'show', '%s:%s' % (ref, utvonal)], cwd=GYOKER, capture_output=True)
    return p.stdout.decode('utf-8') if p.returncode == 0 else None


def regi_lap(azonosito, ref=None):
    """(szöveg, térkép) a régi (kiadott) laphoz a git-refből; (None, None), ha nincs lap (új lap: nincs mihez mérni).
    A térkép ugyanabból a refből jön; None, ha ott nincs."""
    for r in ([ref] if ref else ['origin/main', 'main']):
        szoveg = _ref_fajl(r, 'lexikon/%s_TUDOMANYOS.md' % azonosito)
        if szoveg is not None:
            return szoveg, _ref_fajl(r, 'lexikon/' + LK.NEVELO_FAJLNEV % azonosito)
    return None, None


def fajl_terkep(ut):
    """A lapfájl melletti névelő-térkép szövege; None, ha a név nem lapnév, vagy nincs térkép."""
    konyvtar, nev = os.path.split(ut)
    if not nev.endswith(OK.LAP_VEG):
        return None
    terkep = os.path.join(konyvtar, LK.NEVELO_FAJLNEV % nev[:-len(OK.LAP_VEG)])
    if not os.path.isfile(terkep):
        return None
    with open(terkep, encoding='utf-8') as f:
        return f.read()


def main(argv=None):
    ap = argparse.ArgumentParser(description='Az új lap visszaesése a régihez képest, az olvasói kapuk kategóriái szerint')
    ap.add_argument('id')
    ap.add_argument('--uj', required=True, help='az új lap (pl. a kiadás módban generált lexikon/<ID>_TUDOMANYOS.md)')
    ap.add_argument('--regi', help='a régi lap fájlja (alapból a --regi-ref lexikon/<ID>_TUDOMANYOS.md-je)')
    ap.add_argument('--regi-ref', help='a régi lap git-refje (alapból origin/main, ha nincs: main)')
    ap.add_argument('--json', help='a kategóriánkénti összevetés JSON-fájlba')
    ap.add_argument('--elfogadas', default=os.path.join(GYOKER, *ELFOGADAS_TSV.split('/')),
                    help='az elfogadási tábla (alapból %s)' % ELFOGADAS_TSV)
    a = ap.parse_args(argv)
    try:
        with open(a.uj, encoding='utf-8') as f:
            uj = f.read()
        if a.regi:
            with open(a.regi, encoding='utf-8') as f:
                regi = f.read()
            regi_terkep = fajl_terkep(a.regi)
        else:
            regi, regi_terkep = regi_lap(a.id, a.regi_ref)
        uj_terkep = fajl_terkep(a.uj)
    except OSError as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 2
    if regi is None:
        print('NINCS RÉGI LAP\t%s\tnincs kiadott lap, nincs mihez mérni (új lap)' % a.id)
        return 0
    try:
        tabla = elfogadasok(a.elfogadas)
    except (OSError, ValueError) as e:
        print('HIBA: %s' % e, file=sys.stderr)
        return 2
    uj_mentes, uj_ok = terkep_a_laphoz(uj_terkep, uj)
    regi_mentes = None
    if uj_mentes is None:
        print('TÉRKÉP\t%s\taz új lap: %s; a mérés szigorú (térkép nélkül, mindkét lapon)' % (a.id, uj_ok))
    else:
        regi_mentes, regi_ok = terkep_a_laphoz(regi_terkep, regi)
        if regi_mentes is None:
            print('TÉRKÉP\t%s\ta régi lap: %s; a LISTA_NEVELO régi értéke 0' % (a.id, regi_ok))
    sorok = osszevet(regi, uj, uj_mentes, regi_mentes)
    rossz = visszaesesek(sorok)
    elfogadott, maradek = szetvalaszt(a.id, rossz, tabla)
    if a.json:
        with open(a.json, 'w', encoding='utf-8', newline='\n') as f:
            json.dump({'id': a.id, 'kategoriak': [{'kategoria': k, 'regi': r, 'uj': u} for k, r, u in sorok],
                       'visszaeses': [k for k, _r, _u in maradek],
                       'elfogadva': [dict(s) for _x, s in elfogadott]},
                      f, ensure_ascii=False, indent=1)
    for k, r, u in sorok:
        jel = 'TÖBB' if u > r else ('kevesebb' if u < r else '')
        print('%-28s régi %4d · új %4d  %s' % (k, r, u, jel))
    # az elfogadott növekedés a nézési csomagba kerül: mindig kiíródik, a döntés hivatkozásával
    for (k, r, u), s in elfogadott:
        print('ELFOGADVA\t%s\t%s (%d → %d)\t%s\t%s' % (a.id, k, r, u, s['ok'], s['dontes_ref']))
    for s in elavult_elfogadasok(a.id, sorok, tabla):
        print('ELAVULT ELFOGADÁS\t%s\t%s (%d → %d)\ta mért növekedés már nem ez: a sor törlendő vagy újra eldöntendő'
              % (a.id, s['kategoria'], s['regi'], s['uj']))
    if maradek:
        print('BUKÁS\t%s\tvisszaesés a régi laphoz képest %d kategóriában: %s'
              % (a.id, len(maradek), ', '.join('%s (%d → %d)' % s for s in maradek)))
        return 1
    print('RENDBEN\t%s\tegyik kategóriában sincs több találat, mint a régi lapon%s'
          % (a.id, ' (az elfogadott növekedésen túl: %d)' % len(elfogadott) if elfogadott else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
