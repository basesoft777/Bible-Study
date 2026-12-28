"""lapgen.dontetlen — a teljesség-mérés döntés nélkül maradt versei (F241-KI23.26, 8. folt).

Közös szabály a lapgennek és a `lexikon_general.py`-nak: a mérés verseiből levonva a döntéssel bíró versek
(előfordulás és jelöltsor, tartománynál minden verse; a mérés blokklistájának csoporttagja). Mérés híján üres.
"""


def dontes_nelkul(meres_versek, dontott_helyek, csoport_tagok, kibont):
    """A döntés nélküli versek rendezve. `meres_versek`: a mérés versei (None: nincs mérés); `dontott_helyek`: az
    előfordulás-sorok és a jelöltsorok igehelyei, `kibont` bontja versekre; `csoport_tagok`: a blokklista versei."""
    if meres_versek is None:
        return ()
    dontott = set(csoport_tagok)
    for hely in dontott_helyek:
        dontott.update(kibont(hely))
    return tuple(sorted(set(meres_versek) - dontott))
