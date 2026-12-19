#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
bemenet_teljesseg.py — a bemenet-teljesség kapu (D35 „Hiányzó kapuk (1)”: bemenet-teljesség).

A szabály: minden küszöbös motívumra (adat/lap_kuszob.tsv, elerte_kuszobot = igen) minden
kötelező (kotelezo = igen) és aktív (allapot = aktiv) bemenetre, amely motívumonkénti (a tábla
fejlécében motívumazonosító-oszlop van — „motivum”, „id”, „id_a”, „id_b” —, és az értéke a
motívumazonosító), meg kell lennie legalább 1 sornak az adott motívumhoz. Hiánya HIBA, hacsak
nincs jóváhagyott kivétel (adat/bemenet_teljesseg_kivetelek.tsv).

A motívumonkéntiség felismerése a bemeneti fájl fejlécéből történik, nem találgatás: az oszlop
neve motívumoszlop, és az értéke motívumazonosító alakú (pl. ANTROP-001) vagy „*” (minden
motívum). A nem motívumonkénti és a nem eldönthető táblák külön listára kerülnek; a döntés az
orkesztrátoré.

Használat:
    python eszkozok/bemenet_teljesseg.py            # jelentés (kilépési kód 0)
    python eszkozok/bemenet_teljesseg.py --kapu     # kapu: kilépési kód 1, ha HIBA van
    python eszkozok/bemenet_teljesseg.py --root <repó-gyökér>
Kilépési kód: 0 rendben, 1 HIBA (--kapu módban), 2 használati hiba.
"""
import argparse
import glob
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LAP_KUSZOB = 'adat/lap_kuszob.tsv'
BEMENETEK = 'adat/lapgen_bemenetek.tsv'
MOTIVUMOK = 'adat/motivumok.tsv'
KIVETELEK = 'adat/bemenet_teljesseg_kivetelek.tsv'

# A motívumazonosító alakja: nagybetűs előtag + kötőjel + három számjegy (pl. ANTROP-001).
MOTIVUM_ID_RX = re.compile(r'^[A-Z]{2,}-[0-9]{3}$')
# Oszlopnevek, amelyek motívumazonosító-oszlopok lehetnek.
MOTIVUM_OSZLOP_NEV = ('motivum', 'id', 'id_a', 'id_b')
# A „*” érték (pl. a funkcio_kapcsolok.tsv-ben): minden motívumra érvényes.
MINDEN_MOTIVUM = '*'
# A kivételsor döntéshivatkozása: végleges (DT<n>) vagy ágon álló helyőrző (DT-F<n><betűk>).
# A sor `allapot` mezőjének azon értékei, amelyekkel a sor nem számít (a felfüggesztett kapcsoló nem bemenet).
NEM_ELO_ALLAPOT = ('felfuggesztve', 'inaktiv', 'kivezetve', 'torolve')
DONTES_REF_RX = re.compile(r'\bDT(?:\d+|-F\d+[a-z]*)\b')


# ----------------------------------------------------------------------------- TSV (split, nem csv)
def tsv_pars(szoveg):
    """(fejléc, sorok) a TSV szövegből; a #-sorok és az üres sorok nélkül."""
    fej, sorok = None, []
    for sor in (szoveg or '').split('\n'):
        sor = sor.rstrip('\r')
        if not sor.strip() or sor.startswith('#'):
            continue
        if fej is None:
            fej = sor.split('\t')
            continue
        sorok.append(sor.split('\t'))
    return fej or [], sorok


def fajl_szoveg(root, ut):
    """A fájl szövege (repó-relatív útvonal), vagy None, ha nincs."""
    p = os.path.join(root, *ut.split('/'))
    if not os.path.isfile(p):
        return None
    with open(p, encoding='utf-8') as f:
        return f.read()


def fejlec_index(fej, nev):
    return fej.index(nev) if nev in fej else -1


# ----------------------------------------------------------------------------- a bemeneti adatok
def kuszobos_motivumok(root):
    """A küszöbös motívumazonosítók listája (a lap_kuszob.tsv elerte_kuszobot=igen soraiból)."""
    fej, sorok = tsv_pars(fajl_szoveg(root, LAP_KUSZOB))
    i_id = fejlec_index(fej, 'id')
    i_k = fejlec_index(fej, 'elerte_kuszobot')
    if i_id < 0 or i_k < 0:
        return []
    return [r[i_id].strip() for r in sorok
            if i_id < len(r) and i_k < len(r) and r[i_id].strip() and r[i_k].strip() == 'igen']


def kanonikus_motivum_idk(root):
    """A motívumazonosítók halmaza a motívumtörzstáblából (motivumok.tsv)."""
    fej, sorok = tsv_pars(fajl_szoveg(root, MOTIVUMOK))
    i_id = fejlec_index(fej, 'id')
    if i_id < 0:
        return set()
    return {r[i_id].strip() for r in sorok if i_id < len(r) and r[i_id].strip()}


KIVETEL_FEJ = ['motivum', 'bemenet', 'indok', 'dontes_ref', 'proveniencia']


def kivetelek(root):
    """({(motivum, bemenet)}, [hibaüzenet]) a jóváhagyott kivételekből (a fájl hiánya = nincs kivétel).

    Érvényes az a sor, amelynek mind az öt mezője kitöltött, és a `dontes_ref` döntésre mutat
    (DT<n> vagy DT-F<n><betűk>); az érvénytelen sor nem takar el hiányt, és maga is HIBA.
    """
    sz = fajl_szoveg(root, KIVETELEK)
    if sz is None:
        return set(), []
    fej, sorok = tsv_pars(sz)
    fej = [f.strip() for f in fej]
    if fej != KIVETEL_FEJ:
        return set(), ['%s: a fejléc nem `%s`' % (KIVETELEK, ' '.join(KIVETEL_FEJ))]
    latott, ketszer, hibak = set(), set(), []
    for n, r in enumerate(sorok, 1):
        m = [x.strip() for x in r]
        if len(m) != len(KIVETEL_FEJ) or not all(m):
            hibak.append('%s %d. adatsor: %d mező, vagy üres mező (5 kitöltött kell)' % (KIVETELEK, n, len(m)))
            continue
        if not DONTES_REF_RX.search(m[3]):
            hibak.append('%s %d. adatsor (%s %s): a dontes_ref nem döntésre mutat (DT<n> / DT-F<n>)'
                         % (KIVETELEK, n, m[0], m[1]))
            continue
        if (m[0], m[1]) in latott:
            hibak.append('%s %d. adatsor: kétszer álló kulcs (%s %s); a kulcs egyik sora sem takar' % (KIVETELEK, n, m[0], m[1]))
            ketszer.add((m[0], m[1]))
            continue
        latott.add((m[0], m[1]))
    return latott - ketszer, hibak


def bemenetek(root):
    """A kötelező (kotelezo=igen) és aktív (allapot=aktiv) bemenetek [(id, utvonal, leiras)]."""
    fej, sorok = tsv_pars(fajl_szoveg(root, BEMENETEK))
    i_id = fejlec_index(fej, 'id')
    i_ut = fejlec_index(fej, 'utvonal')
    i_ko = fejlec_index(fej, 'kotelezo')
    i_ap = fejlec_index(fej, 'allapot')
    i_le = fejlec_index(fej, 'leiras')

    def mezo(r, ix):
        return r[ix].strip() if 0 <= ix < len(r) else ''

    ki = []
    for r in sorok:
        if mezo(r, i_ko) != 'igen' or mezo(r, i_ap) != 'aktiv':
            continue
        ki.append((mezo(r, i_id), mezo(r, i_ut), mezo(r, i_le)))
    return ki


# ----------------------------------------------------------------------------- motívumoszlop-felismerés
def motivum_oszlopok(fej, sorok, kanonikus):
    """A motívumoszlopok indexei a fejlécben; üres lista, ha nincs motívumoszlop.

    A `motivum…`, `id_a`, `id_b` nevű oszlop a fejléc alapján motívumoszlop (az üres, csak fejléces tábla is: épp ez
    a hiány, amelyet a kapu keres); az általános `id` oszlop csak akkor, ha van motívumazonosító alakú értéke."""
    ki = []
    for ix, nev in enumerate(fej):
        nev = nev.strip()
        if nev not in MOTIVUM_OSZLOP_NEV and not nev.startswith('motivum'):
            continue
        if nev != 'id':
            ki.append(ix)
            continue
        ertekek = [r[ix].strip() for r in sorok if ix < len(r) and r[ix].strip()]
        if any(e in kanonikus or e == MINDEN_MOTIVUM or MOTIVUM_ID_RX.match(e) for e in ertekek):
            ki.append(ix)
    return ki


def ures_id_tabla(fej, sorok):
    """Igaz, ha a tábla adatsor nélküli, és csak az általános `id` oszlop lehetne motívumoszlop (nem dönthető el)."""
    nevek = [n.strip() for n in fej]
    return not sorok and 'id' in nevek


def tsv_fajl_utak(utvonal, root):
    """(fájl-utak, jegyzetek) az utvonalból: a glob kifejtve, a <ID> és a nem TSV rész kihagyva."""
    utak, jegyzetek = [], []
    for resz in utvonal.split(';'):
        resz = resz.strip()
        if not resz or resz == '-':
            if resz == '-':
                jegyzetek.append('fájl nélküli forrás')
            continue
        if '<ID>' in resz:
            jegyzetek.append('motívumonkénti fájl (<ID>), nem oszlop-alapú: %s' % resz)
            continue
        if '*' in resz or '?' in resz:
            try:
                talalatok = sorted(glob.glob(resz, root_dir=root, recursive='**' in resz))
            except TypeError:  # régi Python: root_dir nincs
                talalatok = sorted(glob.glob(os.path.join(root, resz)))
                talalatok = [os.path.relpath(t, root).replace(os.sep, '/') for t in talalatok]
            utak.extend(t for t in talalatok if t.endswith('.tsv'))
            if not talalatok:
                jegyzetek.append('a glob nem ad találatot: %s' % resz)
            continue
        if resz.endswith('.tsv'):
            utak.append(resz)
        else:
            jegyzetek.append('nem TSV: %s' % resz)
    return utak, jegyzetek


# ----------------------------------------------------------------------------- az ellenőrzés
def ellenoriz(root=None):
    """A teljes ellenőrzés eredménye (a teszt ezt hívja, a main() csak rendereli)."""
    root = root or ROOT
    mot = kuszobos_motivumok(root)
    kanon = kanonikus_motivum_idk(root)
    kiv, kiv_hibak = kivetelek(root)
    bem = bemenetek(root)

    oszlopos = []     # [(bemenet_id, utvonal, tsv_fajl_utak)] — motívumoszlopos
    nem_mot = []      # [(bemenet_id, utvonal, jegyzet)]
    nem_eld = []      # [(bemenet_id, utvonal, indok)]
    sorok = {}        # {(motivum, bemenet_id): sor_szám}
    hibak = []        # [(motivum, bemenet_id)] — 0 sor, kivétel nélkül

    for bid, utvonal, _leiras in bem:
        utak, jegyzetek = tsv_fajl_utak(utvonal, root)
        if not utak:
            nem_mot.append((bid, utvonal, '; '.join(jegyzetek) if jegyzetek else 'nincs TSV-fájl'))
            continue
        oszlopos_utankent = {}
        hianyzo = []
        for u in utak:
            sz = fajl_szoveg(root, u)
            if sz is None:
                hianyzo.append(u)
                continue
            fej, s = tsv_pars(sz)
            if not fej:
                hianyzo.append('%s (nincs fejléc)' % u)
                continue
            m = motivum_oszlopok(fej, s, kanon)
            if m:
                oszlopos_utankent[u] = (fej, s, m)
            elif ures_id_tabla(fej, s):
                hianyzo.append('%s (adatsor nélküli, `id` oszlopos: a motívumoszlop nem dönthető el)' % u)
        if hianyzo:
            nem_eld.append((bid, utvonal, 'nem olvasható: %s' % '; '.join(hianyzo)))
            continue
        if not oszlopos_utankent:
            nem_mot.append((bid, utvonal, 'nincs motívumoszlop'))
            continue
        oszlopos.append((bid, utvonal, sorted(oszlopos_utankent)))
        for m0 in mot:
            db = 0
            for _u, (fej_u, s, moszlopok) in oszlopos_utankent.items():
                i_ap = fejlec_index([f.strip() for f in fej_u], 'allapot')
                for r in s:
                    if 0 <= i_ap < len(r) and r[i_ap].strip() in NEM_ELO_ALLAPOT:
                        continue
                    for ix in moszlopok:
                        if ix < len(r) and (r[ix].strip() == m0 or r[ix].strip() == MINDEN_MOTIVUM):
                            db += 1
                            break
            sorok[(m0, bid)] = db
            if db == 0 and (m0, bid) not in kiv:
                hibak.append((m0, bid))

    # Elavult kivétel: a pár ma nem hiány (van sora), vagy a pár nem vizsgált (nem küszöbös
    # motívum, nem motívumoszlopos vagy nem kötelező-aktív bemenet). Figyelmeztetés, nem HIBA.
    elavult = []      # [(motivum, bemenet_id, sor_szám vagy None, ha nem vizsgált)]
    for m0, bid in sorted(kiv):
        if (m0, bid) not in sorok:
            elavult.append((m0, bid, None))
        elif sorok[(m0, bid)] > 0:
            elavult.append((m0, bid, sorok[(m0, bid)]))

    return {
        'root': root,
        'motivumok': mot,
        'kanonikus': kanon,
        'kivetelek': kiv,
        'kivetel_hibak': kiv_hibak,
        'elavult_kivetelek': elavult,
        'oszlopos': oszlopos,
        'nem_motivumonkenti': nem_mot,
        'nem_eldontheto': nem_eld,
        'sorok': sorok,
        'hibak': hibak,
    }


def main():
    ap = argparse.ArgumentParser(description='Bemenet-teljesség kapu: a küszöbös motívumok '
                                             'kötelező motívumonkénti bemeneteihez legalább 1 sor kell.')
    ap.add_argument('--root', default=ROOT, help='a repó gyökere (alap: a szkript helyéből)')
    ap.add_argument('--kapu', action='store_true', help='kapu mód: kilépési kód 1, ha HIBA van')
    a = ap.parse_args()
    e = ellenoriz(a.root)

    print('BEMENET-TELJESSÉG')
    print('repó: %s' % e['root'])
    print('küszöbös motívumok (%d): %s' % (len(e['motivumok']), ', '.join(e['motivumok'])))
    print('jóváhagyott kivételek: %d' % len(e['kivetelek']))
    print()

    if not e['motivumok']:
        print('HIBA: a lap_kuszob.tsv-ből nem olvasható küszöbös motívum (elerte_kuszobot=igen).')
        return 2
    if not e['oszlopos']:
        print('HIBA: nincs motívumoszlopos kötelező-aktív bemenet.')
        return 2

    print('Táblázat — küszöbös motívum × kötelező motívumonkénti bemenet:')
    print('sorsz. | motívum | bemenet | sorok | állapot')
    sorsz = 0
    for bid, utvonal, _fajlok in e['oszlopos']:
        for m0 in e['motivumok']:
            sorsz += 1
            db = e['sorok'].get((m0, bid), 0)
            if (m0, bid) in e['kivetelek']:
                allapot = 'kivétel'
            elif db == 0:
                allapot = 'HIBA'
            else:
                allapot = 'rendben'
            print('%d | %s | %s (%s) | %d | %s' % (sorsz, m0, bid, utvonal, db, allapot))
    print()

    print('HIBA-k (0 sor, kivétel nélkül) — %d:' % len(e['hibak']))
    for m0, bid in e['hibak']:
        print('HIBA  %s  %s: 0 sor' % (m0, bid))
    for u in e['kivetel_hibak']:
        print('HIBA  kivétellista: %s' % u)
    print()

    if e['elavult_kivetelek']:
        print('FIGYELMEZTETÉS — elavult kivétel (%d; a sor törölhető):' % len(e['elavult_kivetelek']))
        for m0, bid, db in e['elavult_kivetelek']:
            ok = 'nem vizsgált pár' if db is None else '%d sora van' % db
            print('  %s  %s: %s' % (m0, bid, ok))
        print()

    print('nem_motivumonkenti (nem motívumonkénti) — %d:' % len(e['nem_motivumonkenti']))
    for bid, utvonal, jegyzet in e['nem_motivumonkenti']:
        print('  %s  %s  (%s)' % (bid, utvonal, jegyzet))
    print()
    print('nem_eldontheto — %d:' % len(e['nem_eldontheto']))
    for bid, utvonal, indok in e['nem_eldontheto']:
        print('HIBA  nem_eldontheto  %s  %s  (%s)' % (bid, utvonal, indok))
    print()

    van_hiba = bool(e['hibak'] or e['kivetel_hibak'] or e['nem_eldontheto'])
    if van_hiba:
        print('EREDMÉNY: HIBA (%d hiányzó, %d hibás kivételsor, %d nem eldönthető bemenet, %d kivétellel eltakart)' %
              (len(e['hibak']), len(e['kivetel_hibak']), len(e['nem_eldontheto']), len(e['kivetelek'])))
    else:
        print('EREDMÉNY: RENDBEN (%d kivétellel eltakart)' % len(e['kivetelek']))
    return 1 if (a.kapu and van_hiba) else 0


if __name__ == '__main__':
    sys.exit(main())
