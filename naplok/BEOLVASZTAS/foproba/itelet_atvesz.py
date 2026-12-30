#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""itelet_atvesz.py — vakon megítélt minta ítéleteinek átvétele az éles menet kitöltetlen mintájába (F241).

    python naplok/BEOLVASZTAS/foproba/itelet_atvesz.py [--gyoker GY] --vak MAPPA [--proba] LANC...

Éles minta: GY/naplok/MINOSEG_meres/vak_<LANC>.tsv; vak minta és ítélet: MAPPA/minta_<LANC>.tsv, MAPPA/itelet_<LANC>.tsv.
Csak bájtra azonos (1–4., 8., 9. mező) mintára ír; bármely lánc bármely hibájánál egyetlen fájl sem íródik.
Ha az átvett sorban döntés- vagy N-tétel-helyőrző áll (a törölt javítósor régi szövege hordozhatja), a `megjegyzes`
megkapja a számkiosztás kihagyó jelét, hogy az E26 és a számkiosztás a sort békén hagyja.
Kilépési kód: 0 = minden sor `jo`; 3 = átvéve (próbában: átvehető), de van `hiba` vagy nem dönthető sor; 1 = eltérés, nem írt; 2 = hívási hiba."""
import argparse
import os
import shutil
import sys
import tempfile

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ITT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ITT, '..', '..', '..', 'eszkozok'))
import szamkiosztas  # noqa: E402

ITELO = 'fuggetlen-ellenor (vak ítélő; claude-opus-5-6)'
FEJ = ['fajl', 'kulcs', 'regi', 'uj', 'itelet', 'itelo', 'megjegyzes', 'lenyomat', 'iro']
IFEJ = ['lenyomat', 'itelet', 'megjegyzes']
ROGZITETT = (0, 1, 2, 3, 7, 8)


def olvas(ut, fej, hibak):
    """A fájl sorai mezőlistaként, fejléccel; hibánál None, és a hiba a `hibak` listába kerül."""
    try:
        with open(ut, 'rb') as f:
            nyers = f.read()
        szoveg = nyers.decode('utf-8')
    except (OSError, UnicodeDecodeError) as e:
        hibak.append('%s: nem olvasható: %s' % (ut, e))
        return None
    if '\r' in szoveg:
        hibak.append('%s: „\\r” van a fájlban' % ut)
        return None
    if not szoveg:
        hibak.append('%s: üres fájl' % ut)
        return None
    if not szoveg.endswith('\n'):
        hibak.append('%s: hiányzik a záró újsor' % ut)
        return None
    sorok = [s.split('\t') for s in szoveg[:-1].split('\n')]
    n = len(hibak)
    if sorok[0] != fej:
        hibak.append('%s: a fejléc nem a várt (%s)' % (ut, ', '.join(fej)))
    hibak += ['%s: %d. sor: %d mező a várt %d helyett' % (ut, i, len(s), len(fej)) for i, s in enumerate(sorok[1:], 2) if len(s) != len(fej)]
    return sorok if len(hibak) == n else None


def duplak(lenyomatok):
    latott, dupla = set(), {}
    for x in lenyomatok:
        if x in latott:
            dupla[x] = None
        latott.add(x)
    return list(dupla)


def kihagy_jel(sor):
    """A sor, helyőrző esetén a `megjegyzes` mezőben a számkiosztás kihagyó jelével (egyszer)."""
    jel = szamkiosztas.KIHAGY_JELOLES
    if jel in sor[6] or not any(szamkiosztas._HELYORZO_BARMELY.search(x) for x in sor):
        return sor
    return sor[:6] + ['%s; %s' % (sor[6], jel) if sor[6] else jel] + sor[7:]


def azonossag(eles, vak):
    """Az első eltérés a rögzített mezőkben, vagy None."""
    for i, (a, b) in enumerate(zip(eles, vak), 1):
        for k in ROGZITETT:
            if a[k] != b[k]:
                return '%d. sor, `%s` mező' % (i, FEJ[k])
    if len(eles) != len(vak):
        return '%d. sor, sorszám (éles: %d sor, vak: %d sor, fejléccel)' % (min(len(eles), len(vak)) + 1, len(eles), len(vak))
    return None


def ellenoriz(lanc, gyoker, vakmappa, hibak):
    """Egy lánc minden ellenőrzése; visszaad: (éles út, eredeti sorok, új sorok), hibánál None."""
    ut = os.path.join(gyoker, 'naplok', 'MINOSEG_meres', 'vak_%s.tsv' % lanc)
    n = len(hibak)
    eles = olvas(ut, FEJ, hibak)
    vak = olvas(os.path.join(vakmappa, 'minta_%s.tsv' % lanc), FEJ, hibak)
    itelet = olvas(os.path.join(vakmappa, 'itelet_%s.tsv' % lanc), IFEJ, hibak)

    def hiba(uzenet):
        hibak.append('%s: %s' % (lanc, uzenet))

    if eles and vak:
        elteres = azonossag(eles, vak)
        if elteres:
            hiba('az éles és a vak minta eltér: ' + elteres)
    if eles:
        if len(eles) == 1:
            hiba('üres az éles minta')
        for i, s in enumerate(eles[1:], 2):
            tele = [FEJ[k] for k in (4, 5, 6) if s[k]]
            if tele:
                hiba('az éles minta %d. sora már ki van töltve (%s), lenyomat %s' % (i, ', '.join(tele), s[7]))
            if not s[8].strip():
                hiba('%d. sor: üres az `iro`' % i)
            elif s[8].strip().casefold() == ITELO.strip().casefold():
                hiba('%d. sor: az `iro` azonos az ítélővel' % i)
        for x in duplak(s[7] for s in eles[1:]):
            hiba('dupla lenyomat a mintában: %s' % x)
    if vak and len(vak) == 1:
        hiba('üres a vak minta')
    if itelet:
        for x in duplak(s[0] for s in itelet[1:]):
            hiba('dupla lenyomat az ítéletfájlban: %s' % x)
        for i, (lenyomat, ertek, megj) in enumerate(itelet[1:], 2):
            if ertek not in ('jo', 'hiba', ''):
                hiba('ítéletfájl %d. sor (%s): ismeretlen ítélet: „%s”' % (i, lenyomat, ertek))
            elif ertek != 'jo' and not megj.strip():
                hiba('ítéletfájl %d. sor (%s): `%s` ítéletnél a megjegyzés kötelező' % (i, lenyomat, ertek or 'üres'))
    if eles and itelet:
        minta = dict.fromkeys(s[7] for s in eles[1:])
        kapott = dict.fromkeys(s[0] for s in itelet[1:])
        for x in minta:
            if x not in kapott:
                hiba('hiányzó ítélet, lenyomat %s' % x)
        for x in kapott:
            if x not in minta:
                hiba('fölös ítélet (a mintában nincs), lenyomat %s' % x)
    if len(hibak) > n:
        return None
    szerint = {s[0]: s for s in itelet[1:]}
    uj = [eles[0]]
    for s in eles[1:]:
        _, ertek, megj = szerint[s[7]]
        uj.append(kihagy_jel(s[:4] + [ertek, ITELO if ertek else '', megj] + s[7:]))
    if azonossag(eles, uj):
        hiba('a kimenet rögzített mezője eltérne az eredetitől')
        return None
    return ut, eles, uj


def ir(tervek):
    """Előbb minden lánc ideiglenes fájlja, utána a cserék; hibánál az ideiglenes fájlok törlődnek."""
    ideig = []
    try:
        for ut, _, uj in tervek:
            fd, tmp = tempfile.mkstemp(prefix='.itelet_', suffix='.tmp', dir=os.path.dirname(ut))
            ideig.append((tmp, ut))
            with os.fdopen(fd, 'wb') as f:
                f.write(''.join('\t'.join(s) + '\n' for s in uj).encode('utf-8'))
            shutil.copymode(ut, tmp)
        for tmp, ut in ideig:
            os.replace(tmp, ut)
    finally:
        for tmp, _ in ideig:
            if os.path.exists(tmp):
                os.remove(tmp)


def main(argv=None):
    p = argparse.ArgumentParser(description='Vakon megítélt minta ítéleteinek átvétele az éles mintába.')
    p.add_argument('--gyoker', default=os.path.abspath(os.path.join(ITT, '..', '..', '..')), help='a repó gyökere')
    p.add_argument('--vak', required=True, help='a vak minták és ítéletek mappája')
    p.add_argument('--proba', action='store_true', help='minden ellenőrzés, írás nélkül')
    p.add_argument('lanc', nargs='+', help='láncnevek')
    a = p.parse_args(argv)
    hibak = ['%s: a lánc többször van megadva' % x for x in duplak(a.lanc)]
    tervek = []
    for lanc in dict.fromkeys(a.lanc):
        terv = ellenoriz(lanc, a.gyoker, a.vak, hibak)
        if terv:
            tervek.append((lanc,) + terv)
    if hibak:
        print('\n'.join('HIBA: ' + x for x in hibak))
        print('%d hiba; egyetlen fájl sem íródott.' % len(hibak))
        return 1
    if not a.proba:
        try:
            ir([t[1:] for t in tervek])
        except OSError as e:
            print('HIBA: az írás nem sikerült: %s' % e)
            return 1
    kod = 0
    for lanc, _, _, uj in tervek:
        sorok = uj[1:]
        hiba = [s for s in sorok if s[4] == 'hiba']
        nem = [s for s in sorok if not s[4]]
        print('%s: %d sor, %d jo, %d hiba, %d nem dönthető' % (lanc, len(sorok), len(sorok) - len(hiba) - len(nem), len(hiba), len(nem)))
        for cimke, lista in (('hiba', hiba), ('nem dönthető', nem)):
            for s in lista:
                print('  %s: %s | %s | %s | %s' % (cimke, s[0], s[1], s[7], s[6]))
        if hiba or nem:
            kod = 3
    print('PRÓBA: nem íródott fájl.' if a.proba else 'Átvéve: %d fájl.' % len(tervek))
    return kod


if __name__ == '__main__':
    sys.exit(main())
