"""lapgen.motivum_id — más motívum azonosítója link nélkül a kész lap látható szövegében (218c, a MOTIVUM_ID tétele).

A motívum-azonosító (betűk, kötőjel, három számjegy) belső kulcs, nem olvasói név: a lapon a másik motívum olvasói neve (B02 `ui_cimke`)
áll, linkkel vagy anélkül. A mérés ugyanaz a minta, amellyel az olvasói kapu (`olvasoi_kapu.MOTIVUM_ID`) és a
visszaesés-kapu mér; a lap saját azonosítója (a Kolofon „Hogyan idézd” sora) nem találat, a HTML-megjegyzés és a
cím sem. A döntés a mód szerint a hívóé (`fo.motivum_id_dontes`, a D43 mintájára: kiadásban BUKÁS, munkában
figyelmeztetés).
"""
import re

import olvasoi_kapu

_MEGJEGYZES_RX = re.compile(r'<!--.*?-->')


def talalatok(sorok, sajat):
    """[(sorszám, azonosító, részlet)] a kész sorok látható szövegében; `sajat`: a lap saját azonosítója. Csak mér:
    a HTML-megjegyzésbe eső találatot a tartománya alapján hagyja ki, a szöveget nem írja át (#859)."""
    ki = []
    for n, sor in enumerate(sorok, start=1):
        szoveg = sor.szoveg
        if szoveg.lstrip().startswith('#'):
            continue
        megjegyzes = [(m.start(), m.end()) for m in _MEGJEGYZES_RX.finditer(szoveg)]
        for m in olvasoi_kapu.MOTIVUM_ID.finditer(szoveg):
            if m.group(1) == sajat or any(a <= m.start() < b for a, b in megjegyzes):
                continue
            ki.append((n, m.group(1), szoveg[max(0, m.start() - 40):m.end() + 20]))
    return ki
