#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
db_friss_or.py -- gépi kapu (F241): a közös olvasó-adatbázis (PARDES_DB) sémája egyezik-e a fa tárolt sémájával.

Mért kár (2026-12-14): a VPS közös adatbázisa (`/home/biblialex/pardes/pardes.db`) 2026-12-03-i volt, a `vers_szabaly_pont` tábla és az
`ix_vers_szabaly_pont_0/1` index 2026-12-12-én került a DB-építőbe (`sqlite_epit.py`), ezért minden gazda teljes kapuja a lapgen-tesztsor
(kb. 35 perc) UTÁN, a `teszt_tervor.py` `test_sema_egyezik_az_adatbazissal` tesztjén bukott. Ez a kapu a `push_elott.py` indulásakor,
másodpercek alatt, ugyanazzal a bukás-szabállyal (N246: az olvasó tábláin hiány / eltérés / többlet-index = bukás; a többi csak
tájékoztató) mond ítéletet. Az összevetés egy hely: `olvaso_szerver/teszt_tervor.py` (`sema_adatbazis`, `sema_objektumok`, `olvaso_tablak`,
`sema_osszevet`); itt nincs másolat.

Használat:  python eszkozok/db_friss_or.py [--db <út>]     (alap: a PARDES_DB környezeti változó)
Kilépés: 0 = egyezik, vagy nincs mérhető DB (nincs PARDES_DB / nincs ilyen fájl: nem bukás); 1 = a DB elavult; 2 = a DB vagy a tárolt séma nem olvasható.
"""
import argparse
import datetime
import os
import sqlite3
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

MAPPA = os.path.dirname(os.path.abspath(__file__))
OLVASO = os.path.join(MAPPA, 'olvaso_szerver')
if OLVASO not in sys.path:
    sys.path.insert(0, OLVASO)

PARANCS_MINTA = ('gepsor.py futtat -- ~/Bible-Study/.venv/bin/python eszkozok/sqlite_epit.py --mod teljes --gyoker <main-fa> '
                 '--kimenet /home/biblialex/pardes/pardes.db   (CSAPDAK.md „Két gép”, „A VPS futtatókörnyezete”)')


def ellenoriz(db_ut):
    """(kilépési kód, kimeneti sorok). A `db_ut` None vagy nem létező fájl: 0 és „nem mérhető”."""
    if not db_ut or not os.path.isfile(db_ut):
        return 0, ['nincs PARDES_DB, a DB-frissesség nem mérhető%s' % (' (nincs ilyen fájl: %s)' % db_ut if db_ut else '')]
    try:
        import teszt_tervor as T
        c = sqlite3.connect('file:%s?mode=ro' % db_ut.replace('\\', '/'), uri=True)
        try:
            valodi = T.sema_objektumok(c)
        finally:
            c.close()
        tc = T.sema_adatbazis()
        try:
            tarolt = T.sema_objektumok(tc)
        finally:
            tc.close()
        olvaso = T.olvaso_tablak({x[0] for x in list(valodi.values()) + list(tarolt.values())})
        bukas, tajek = T.sema_osszevet(valodi, tarolt, olvaso)
    except Exception as ex:   # sérült / zárolt DB, import- vagy sémafájl-hiba: nem „elavult”, hanem nem mérhető
        return 2, ['HIBA: a DB-frissesség nem mérhető: %s: %s (%s)' % (type(ex).__name__, ex, db_ut)]
    if not bukas:
        sorok = ['RENDBEN: a DB sémája egyezik (%s)' % db_ut]
        if tajek:
            sorok.append('+ %d többlet/eltérés az olvasón kívüli táblákon (N246: nem bukás)' % len(tajek))
        return 0, sorok
    datum = datetime.datetime.fromtimestamp(os.path.getmtime(db_ut)).strftime('%Y-%m-%d %H:%M')
    sorok = ['BUKÁS: a DB elavult a sémához képest: építsd újra (sqlite_epit.py --mod teljes), a gépsoron át',
             'DB: %s (fájldátum: %s)' % (db_ut, datum),
             'Eltérések az olvasó tábláin (%d):' % len(bukas)]
    sorok += ['  %s: %s %s' % e for e in bukas]
    sorok.append('Az eltérés oka háromféle lehet: (1) a DB régebbi a main sémájánál: építsd újra (alább); (2) az ág saját sémaváltozása: '
                 '`teszt_tervor.py --sema-ment` kell (PARDES_DB=<a friss DB>), és a két generált fájlt commitold; (3) az ág le van maradva a main '
                 'mögött: fésüld be a main-t (rebase), mert a DB a main újabb sémájával épült.')
    sorok.append('Újraépítés: ' + PARANCS_MINTA)
    return 1, sorok


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[1])
    ap.add_argument('--db', default=None, help='a DB útja (alap: PARDES_DB)')
    args = ap.parse_args(argv)
    rc, sorok = ellenoriz(args.db or os.environ.get('PARDES_DB'))
    print('\n'.join(sorok))
    return rc


if __name__ == '__main__':
    sys.exit(main())
