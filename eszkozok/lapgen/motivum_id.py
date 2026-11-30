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
    """[(sorszám, azonosító, részlet)] a kész sorok látható szövegében; `sajat`: a lap saját azonosítója."""
    ki = []
    for n, sor in enumerate(sorok, start=1):
        szoveg = _MEGJEGYZES_RX.sub('', sor.szoveg)
        if szoveg.lstrip().startswith('#'):
            continue
        for m in olvasoi_kapu.MOTIVUM_ID.finditer(szoveg):
            if m.group(1) != sajat:
                ki.append((n, m.group(1), szoveg[max(0, m.start() - 40):m.end() + 20]))
    return ki
