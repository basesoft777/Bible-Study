"""lapgen.bemenet.hibaok — a hibaok-tábla (B83): a generált és adathibák okai (SEMA 2.88).

A lapra nem hat: a regressziós mérce (`regresszio.py`) új sémájú engedélyeinek `ok_id` idegen kulcsa ellen szolgál.
A tábla gazdája az E49 (`eszkozok/folt_kapu.py`); a lapgen a jegyzék B83 során át olvassa.
"""


def b83_hibaok_azonositok(b):
    """B83 — a hibaok-tábla `ok_id`-jainak halmaza (SEMA 2.88)."""
    return b.egyszer('B83', lambda: frozenset(sor['ok_id'] for sor in b._tabla('B83', oszlopok=('ok_id',)).szotarak()))
