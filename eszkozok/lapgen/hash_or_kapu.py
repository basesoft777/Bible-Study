"""lapgen.hash_or_kapu — a regressziós mérce hash-őre a push előtti kapuban és a CI-ben (F218a, 6. ellenőrzés E1).

    python eszkozok/lapgen/hash_or_kapu.py --valtozott-lista <fájl>

A `<fájl>` a változott fájlok listája, soronként egy útvonal (a CI `valtozott_fajlok.txt`-je, illetve a
`push_elott.py` saját listája). Ha a lista az új lapgenerátort vagy a mércéjét érinti (`ERINTO_ELOTAGOK`,
`ERINTO_FAJLOK`), vagy a `naplok/F218_referencia.tsv` bármely útvonalát (a mérce bármely bemenetét: BDB-adat,
licenc, referencialap, …; a #878, #904 szabályhiánya, DT944), a `naplok/F218_referencia.tsv` minden sorának hash-e összevetődik a fájl mai tartalmával
(`regresszio.hash_or`); eltérésnél kiadási módban HIBA (kilépési kód 1), munka módban FIGYELMEZTETÉS (0), a megváltozott bemenetek
listájával; a mód egy kapcsolója a `adat/kapu_modok.tsv` `hash_or` sora (218c: figyelmeztet a lezárásig), a kiadás `--mod kiadas`. A kiadás jelei: az `adat/kiadasok.tsv` változása (új kiadás) feltétlenül kiadási mód;
az `adat/lap_javitasok.tsv` változása az őrt futtatja, de a kapcsoló módját követi (a 218c alatt figyelmeztet; a
kapcsoló `bukik`-re váltása után kiadási mód, HIBA; F241-K14 (2), az integrátor, 2026-12-07). Így a mérce bemenetének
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
# a kiadás jele: ha a diff az adat/kiadasok.tsv-t írja (új kiadás), a hash-őr feltétlenül kiadási módban fut (a kifejezett
# --mod munka sem puhítja). A lapjavítás (adat/lap_javitasok.tsv) NEM feltétlen kiadási jel: a mérce referenciáját a
# 218c végén egyszer frissítjük, addig a lapjavítás is a kapcsoló módját követi (figyelmeztet → munka mód; bukik →
# kiadási mód); F241-K14 (2), az integrátor, 2026-12-07.
KIADAS_JELEK = ('adat/kiadasok.tsv',)
LAPJAVITAS_JEL = 'adat/lap_javitasok.tsv'
ERINTO_FAJLOK = (regresszio.REFERENCIA_TSV, regresszio.ENGEDELY_TSV, regresszio.KAPU_MODOK_TSV)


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
    p.add_argument('--valtozott-lista', help='a változott fájlok listája, soronként egy útvonal (kiadási módban elhagyható: '
                                             'az őr akkor mindig fut)')
    p.add_argument('--mod', choices=(regresszio.MOD_MUNKA, regresszio.MOD_KIADAS), default=None,
                   help='alap: a kapcsolótábla hash_or sora; munka módban az eltérés FIGYELMEZTETÉS (0), '
                        'kiadási módban BUKÁS (a /kiadas és a lapkiadás útja)')
    args = p.parse_args(argv)
    gyoker = gyoker or regresszio.GYOKER
    try:
        mod = args.mod or regresszio.kapu_mod(regresszio.HASH_OR_KAPCSOLO, gyoker)
    except regresszio.MerceHiba as exc:
        print('HIBA     F218 mérce hash-őr: %s' % exc)
        return 1
    if args.valtozott_lista:
        with open(args.valtozott_lista, encoding='utf-8') as f:
            utvonalak = [s.strip() for s in f if s.strip()]
        normalt = [u.replace('\\', '/') for u in utvonalak]
        # a lapkiadás (adat/kiadasok.tsv változik) gépileg kiadási mód: a kapcsoló nem puhíthatja (F0.76)
        if any(u in KIADAS_JELEK for u in normalt):
            mod = regresszio.MOD_KIADAS
            utvonalak = utvonalak + [regresszio.REFERENCIA_TSV]
        # a lapjavítás az őrt futtatja, de a módot a kapcsoló adja (a `mod` fent a kapcsolóból / --mod-ból jön;
        # F241-K14 (2), az integrátor, 2026-12-07): a 218c alatt figyelmeztet, a `bukik`-re váltás után kiadási mód
        elif LAPJAVITAS_JEL in normalt:
            utvonalak = utvonalak + [regresszio.REFERENCIA_TSV]
    elif mod == regresszio.MOD_KIADAS:
        utvonalak = None
    else:
        p.error('--valtozott-lista kötelező (csak kiadási módban hagyható el)')
    if utvonalak is None:
        talalat = ['(kiadási mód: mindig fut)']
    else:
        talalat = erintett(utvonalak, referencia_utvonalak(gyoker))
    if not talalat:
        print('RENDBEN  F218 mérce hash-őr: a változás nem érinti sem a lapgenerátort, sem a mérce bemenetét, nem fut')
        return 0
    if not os.path.isfile(os.path.join(gyoker, *regresszio.REFERENCIA_TSV.split('/'))):
        print('HIBA     F218 mérce hash-őr: a változás a lapgenerátort vagy a mérce bemenetét érinti (%s), de a %s hiányzik'
              % (talalat[0], regresszio.REFERENCIA_TSV))
        return 1
    try:
        db, megvaltozott = regresszio.hash_or_reszletes(gyoker, mod)
    except regresszio.MerceHiba as exc:
        print('HIBA     F218 mérce hash-őr (%s mód): %s' % (mod, exc))
        print('         Javítás: a regresszió futtatása, majd bájtra egyező lapnál a hash-sorok frissítése külön '
              'commitban (a brief 8.1 pontja).')
        return 1
    for b_id, utvonal, ok in megvaltozott:
        print('FIGYELMEZTETÉS  F218 mérce hash-őr (munka mód, 218c): %s %s eltér (%s); kiadási módban BUKÁS'
              % (b_id, utvonal, ok))
    print('RENDBEN  F218 mérce hash-őr (%s mód): %d sor egyezik, %d eltér (figyelmeztetés) (érintett: %d változott fájl)'
          % (mod, db, len(megvaltozott), len(talalat)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
