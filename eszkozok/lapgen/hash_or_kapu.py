"""lapgen.hash_or_kapu — a regressziós mérce hash-őre a push előtti kapuban és a CI-ben (F218a, 6. ellenőrzés E1).

    python eszkozok/lapgen/hash_or_kapu.py --valtozott-lista <fájl>

A `<fájl>` a változott fájlok listája, soronként egy útvonal (a CI `valtozott_fajlok.txt`-je, illetve a
`push_elott.py` saját listája). Ha a lista az új lapgenerátort vagy a mércéjét érinti (`ERINTO_ELOTAGOK`,
`ERINTO_FAJLOK`), vagy a `naplok/F218_referencia.tsv` bármely útvonalát (a mérce bármely bemenetét: BDB-adat,
licenc, referencialap, …; a #878, #904 szabályhiánya, DT944), a `naplok/F218_referencia.tsv` minden sorának hash-e összevetődik a fájl mai tartalmával
(`regresszio.hash_or`); eltérésnél HIBA (kilépési kód 1), a megváltozott bemenetek listájával. Így a mérce bemenetének
változása nem maradhat rejtve addig, amíg valaki a regressziót le nem futtatja. Ha a lista nem érinti a generátort,
a kapu nem fut (0).

A javítás: a regresszió futtatása (`eszkozok/lapgen/regresszio.py`), és ha a lap bájtra egyezik, a hash-sorok
frissítése külön commitban, okkal (a brief 8.1 pontja).
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lapgen import regresszio  # noqa: E402

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

# a generátor kódja, a saját táblái (a jegyzék és a sablontábla előtagja) és a mérce három naplófájlja
ERINTO_ELOTAGOK = ('eszkozok/lapgen/', 'adat/lapgen_')
ERINTO_FAJLOK = (regresszio.REFERENCIA_TSV, regresszio.ENGEDELY_TSV, regresszio.SZUNET_TSV)


def referencia_utvonalak(gyoker=None):
    """A referencia-tábla minden útvonala (a mérce bemenetei és referencialapjai). Hiányzó vagy olvashatatlan tábla:
    üres halmaz (a hiányt a `main` jelzi, ha a lista a generátort érinti)."""
    gyoker = gyoker or regresszio.GYOKER
    ut = os.path.join(gyoker, *regresszio.REFERENCIA_TSV.split('/'))
    if not os.path.isfile(ut):
        return frozenset()
    try:
        sorok = regresszio.tsv_sorok(ut, regresszio.REFERENCIA_OSZLOPOK)
    except regresszio.MerceHiba:
        return frozenset()
    return frozenset(s['utvonal'] for s in sorok)


def erintett(utvonalak, referencia=None):
    """A lista azon útvonalai, amelyek az új lapgenerátort, a mércéjét vagy a mérce bármely hash-elt bemenetét
    (a referencia-tábla útvonalait) érintik."""
    if referencia is None:
        referencia = referencia_utvonalak()
    normalt = (u.strip().replace('\\', '/') for u in utvonalak)
    return [u for u in normalt if u.startswith(ERINTO_ELOTAGOK) or u in ERINTO_FAJLOK or u in referencia]


def main(argv=None, gyoker=None):
    p = argparse.ArgumentParser(description='A regressziós mérce hash-őre (csak ha a változás a lapgenerátort vagy a mérce bemenetét érinti)')
    p.add_argument('--valtozott-lista', required=True, help='a változott fájlok listája, soronként egy útvonal')
    args = p.parse_args(argv)
    with open(args.valtozott_lista, encoding='utf-8') as f:
        utvonalak = [s.strip() for s in f if s.strip()]
    gyoker = gyoker or regresszio.GYOKER
    talalat = erintett(utvonalak, referencia_utvonalak(gyoker))
    if not talalat:
        print('RENDBEN  F218 mérce hash-őr: a változás nem érinti sem a lapgenerátort, sem a mérce bemenetét, nem fut')
        return 0
    if not os.path.isfile(os.path.join(gyoker, *regresszio.REFERENCIA_TSV.split('/'))):
        print('HIBA     F218 mérce hash-őr: a változás a lapgenerátort vagy a mérce bemenetét érinti (%s), de a %s hiányzik'
              % (talalat[0], regresszio.REFERENCIA_TSV))
        return 1
    try:
        db, szunetelo = regresszio.hash_or_reszletes(gyoker)
    except regresszio.MerceHiba as exc:
        print('HIBA     F218 mérce hash-őr: %s' % exc)
        print('         Javítás: a regresszió futtatása, majd bájtra egyező lapnál a hash-sorok frissítése külön '
              'commitban (a brief 8.1 pontja).')
        return 1
    for b_id, utvonal, ok in szunetelo:
        print('SZÜNET   F218 mérce hash-őr: %s %s eltér, nem mérve (%s; %s)'
              % (b_id, utvonal, ok, regresszio.SZUNET_TSV))
    print('RENDBEN  F218 mérce hash-őr: %d sor egyezik, %d szünetel (érintett: %d változott fájl)'
          % (db, len(szunetelo), len(talalat)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
