#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tudastar_jelzes.py -- a helyi tudástár jelzése minden beszélgetés elején (SessionStart-hook).

A gép saját mappája (`~/Bible-Study-tudastar`, a repón kívül) `KEZDD_ITT.md` nyitólapjának `## Témák` táblájából a
`Téma` fejlécű oszlopot veszi, és 2 sort ír ki: a nyitólap helyét a témákkal, és hogy mikor kell megnyitni. A
SessionStart-hook kimenete a modell kontextusába kerül, így a tudástárat nem kell emlékezetből tudni; új téma a táblába
írva magától megjelenik. A szerkesztő jóváhagyása (2027-01-02): „Igen, így”; előtte: „de tematizált lesz”.

A gyökér a `TUDASTAR_GYOKER` környezeti változóval felülírható (teszthez). Ha a nyitólap nincs meg (más gép, VPS, CI),
a szkript néma. Ha megvan, de a témák nem olvashatók ki, ezt kiírja. Mindig 0-val lép ki, indulást nem akaszthat meg;
fájlt nem ír, hálózatot nem használ.
"""

import os
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

NYITOLAP = 'KEZDD_ITT.md'
SZAKASZ = '## Témák'
OSZLOP = 'Téma'
LISTA_KORLAT = 600
ELVALASZTO = ' · '
MASODIK_SOR = ('Ha a feladatod valamelyik témához tartozik, előbb nyisd meg a nyitólapot, és olvasd el a téma '
               'kijelölt iratát; új felmérés előtt ott is keress.')


def nyitolap_utja():
    gyoker = os.environ.get('TUDASTAR_GYOKER')
    return (Path(gyoker) if gyoker else Path.home() / 'Bible-Study-tudastar') / NYITOLAP


def cellak(sor):
    """Egy `|`-lel kezdődő táblasor cellái, félkövér jel nélkül; a `\\|` nem választ el."""
    return [c.replace('**', '').strip() for c in re.split(r'(?<!\\)\|', sor[1:])]


def elvalaszto_sor(sor):
    return sor.startswith('|') and '-' in sor and not sor.strip('|-: \t')


def temak(szoveg):
    """A `## Témák` szakasz táblájának `Téma` fejlécű oszlopa.

    Az üres vagy hibás sor nem zárja le a táblát; a szakasz vége vagy egy új tábla fejléce igen.
    """
    sorok = []
    szakaszban = False
    for sor in szoveg.splitlines():
        sor = sor.strip()
        if sor.startswith('## '):
            if szakaszban:
                break
            szakaszban = sor == SZAKASZ
        elif szakaszban:
            sorok.append(sor)
    oszlop = None
    eredmeny = []
    for i, sor in enumerate(sorok):
        fejlec = sor.startswith('|') and i + 1 < len(sorok) and elvalaszto_sor(sorok[i + 1])
        if fejlec:
            if oszlop is not None:
                break
            nevek = cellak(sor)
            if OSZLOP in nevek:
                oszlop = nevek.index(OSZLOP)
        elif oszlop is not None and sor.startswith('|') and not elvalaszto_sor(sor):
            ertekek = cellak(sor)
            if oszlop < len(ertekek) and ertekek[oszlop]:
                eredmeny.append(ertekek[oszlop])
    return eredmeny


def temalista(nevek):
    """A témák egy sorban; `LISTA_KORLAT` karakter fölött vágva, „és még N téma” zárással."""
    teljes = ELVALASZTO.join(nevek)
    if len(teljes) <= LISTA_KORLAT:
        return teljes
    for db in range(len(nevek) - 1, 0, -1):
        rovid = '%s%sés még %d téma' % (ELVALASZTO.join(nevek[:db]), ELVALASZTO, len(nevek) - db)
        if len(rovid) <= LISTA_KORLAT:
            return rovid
    # már az első téma sem fér el: magát a nevet vágjuk
    zaras = '…' if len(nevek) == 1 else '…%sés még %d téma' % (ELVALASZTO, len(nevek) - 1)
    return nevek[0][:LISTA_KORLAT - len(zaras)] + zaras


def jelzes(nyitolap):
    """A kiírandó sorok; üres lista, ha a nyitólap nincs meg."""
    if not nyitolap.is_file():
        return []
    try:
        nevek = temak(nyitolap.read_text(encoding='utf-8-sig'))
    except (OSError, UnicodeError):
        nevek = []
    if nevek:
        lista = temalista(nevek)
        elso = 'Van helyi tudástár (%s). Témái: %s%s' % (nyitolap, lista, '' if lista.endswith(('.', '…')) else '.')
    else:
        elso = 'Van helyi tudástár (%s), de a témalista nem olvasható.' % nyitolap
    return [elso, MASODIK_SOR]


def main():
    try:
        for sor in jelzes(nyitolap_utja().absolute()):
            print(sor)
    except Exception:
        # hook: semmilyen hiba nem akaszthatja meg az indulást
        pass
    return 0


if __name__ == '__main__':
    sys.exit(main())
