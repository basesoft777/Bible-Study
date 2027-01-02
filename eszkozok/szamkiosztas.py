#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
szamkiosztas.py -- F30 (#30): dontes- (DT), nyitott-tetel- (N) es
dontesnaplo- (D) szamok kiosztasa merge-kor.

Az agon csak helyorzo all: DT-F<nn>, N-F<nn>, D-F<nn> (tobb eseten `a`, `b`
betuvel: DT-F21a). A veglegesszamot ez az eszkoz osztja ki a main-en, a
`.github/workflows/feladatok.yml` Action-bol (F201: a szamkiosztas, az utana
való ujragenerálas es a tobbi gepi frissites egy futasban, egy commitban; az
ujragenerálas: eszkozok/szamkiosztas_ujragen.py): a helyorzok a definicios
helyuk fajlbeli sorrendjeben kapjak a kovetkezo szabad szamot, es a repo
osszes .md es .tsv fajljaban cserelodnek; kivetel a `naplok/BEOLVASZTAS/<lanc>/`
almappak .tsv-je (a beolvasztas rogzitett adata: csak bovitheto naplok, hash-sel rogzitett
listak; a helyorzo feloldasa ott: `adat/szamkiosztas_naplo.tsv`). A kozvetlenul a
BEOLVASZTAS alatt allo .tsv (pl. a kezzel irt `dontes_terkep.tsv`) szamot kap.

Definicios hely:
  DT-F..  a DONTESEK.md tablazatsora elso cellaja:  | DT-F21a | ...
  N-F..   a NYITOTT_FELADATOK.md felsorolasi sora:   - **N-F34b -- ...
  D-F..   a FELADATOK.md Dontesnaplo tablazatsora:   | D-F30 | ...
Olyan helyorzo, amelynek nincs definicios sora (csak hivatkozas), NEM kap
szamot, es a jelentesben "arva"-kent szerepel.

PR-onkenti fajlok (dontes_nezet.py): a `dontesek/uj/*.md` es a `nyitott/uj/*.md`
tartalmat a kiosztas ELOTT beolvasztja a `DONTESEK.md` / `NYITOTT_FELADATOK.md`
megfelelo helyere (fajlnev szerinti sorrendben), es torli a kis fajlokat; igy
az agon a PR sajat fajlba ir, a main-en pedig minden a megszokott helyre kerul.
Idempotens: kis fajl nelkul nem valtoztat. `--proba` a beolvasztast is csak
szimulalja.

Kovetkezo szabad szam: a DONTESEK.md-ben elofordulo legnagyobb DT<n> + 1;
a NYITOTT_FELADATOK.md-ben elofordulo legnagyobb N<n> (1-3 jegyu) + 1; a
FELADATOK.md tablazatsorainak legnagyobb D<n> + 1. Kimaradt szamot nem
hasznal ujra.

Proza-ujjlenyomat (E41): a csere a forrassorokat is atirja, ezert az `adat/proza_forras.tsv` hash-ei elavulnak,
pedig csak az azonosito valtozott. A `--ir` futas csak azoknak a soroknak irja at a hash-et, amelyek a csere elott
frissek voltak, es amelyeknek a hash-elt sorai pontosan a regi sorok atirt alakjai; minden mas elavulas piros marad
(FIGYELMEZTETES), az E41 szabalya nem valtozik. A `--proba` nem ir hash-et.

Idempotens: helyorzo (definicios sor) nelkul nem valtoztat semmit.
Ugyanaz a helyorzo tobb helyen definialva (F0.71): a kiosztas hibaval (2) megall, semmit nem ir.

CLI:
    python eszkozok/szamkiosztas.py --proba            # csak kiirja
    python eszkozok/szamkiosztas.py --ir               # irja a fajlokat
    python eszkozok/szamkiosztas.py --ir --uzenet-fajl commit_uzenet.txt
    python eszkozok/szamkiosztas.py --proba --gyoker KONYVTAR

Egy sor a `szamkiosztas-kihagy` jelolest tartalmazva (es a KIZART fajlok)
kimarad a cserebol: a szabalyt magyarazo dokumentumok peldai ne
cserelodjenek.
"""

import argparse
import datetime
import os
import re
import subprocess
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dontes_nezet as DN  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --proba: a beolvasztott fajlok szovege a lemez helyett ({normalizalt ut: szoveg})
_FELULIR = {}

FAJL = {'DT': 'DONTESEK.md', 'N': 'NYITOTT_FELADATOK.md', 'D': 'FELADATOK.md'}

# Hatarok: elotte nem lehet betu/szam/kotojel, utana nem lehet betu/szam/kotojel.
# A kotojel utana is hatar: a briefek belso dontesnaploi `DT-F51-2`, `DT-F37-8`
# alakuak (F51 brief K0), ezek nem helyorzok -- a kotojel nelkul a sorszam elotti
# reszuk arva helyorzonek latszott, es egy kesobbi azonos nevu definicios sor
# felig atirta volna oket (konzisztencia-jelentes 2026-10-06, 2. talalat).
_HATAR_E = r'(?<![A-Za-z0-9-])'
_HATAR_U = r'(?![A-Za-z0-9-])'
HELYORZO = {
    k: re.compile(_HATAR_E + k + r'-F(\d+)([a-z]*)' + _HATAR_U)
    for k in ('DT', 'N', 'D')
}
_HELYORZO_BARMELY = re.compile(_HATAR_E + r'(?:DT|N|D)-F\d+[a-z]*' + _HATAR_U)

# definicios sor mintak (a sor elejen)
_DEF = {
    'DT': re.compile(r'^\|\s*(DT-F\d+[a-z]*)\s*\|'),
    'N': re.compile(r'^\s*(?:[-*]|\d+\.)\s*\**\s*(N-F\d+[a-z]*)' + _HATAR_U),
    'D': re.compile(r'^\|\s*(D-F\d+[a-z]*)\s*\|'),
}
_SZAM = {
    'DT': re.compile(r'\bDT(\d+)\b'),
    'N': re.compile(r'\bN(\d{1,3})\b'),
    'D': re.compile(r'^\|\s*D(\d+)\s*\|', re.M),
}

KIHAGY_JELOLES = 'szamkiosztas-kihagy'
# Oroklott helyorzok: a szabaly bevezetese (F30) elott mar a main-en allo
# helyorzok; amig itt vannak felsorolva, nem kapnak szamot (az elso kiosztas
# igy nem ir at tobb szaz sort tomegesen). A fajl torlese (vagy egy sor
# torlese) a kovetkezo futasra kiosztja a szamot. Egy sor = egy helyorzo.
OROKLOTT_FAJL = 'eszkozok/szamkiosztas_oroklott.txt'
NAPLO_FAJL = 'adat/szamkiosztas_naplo.tsv'
NAPLO_FEJLEC = 'helyorzo	vegleges	datum	forras'
KIZART = {
    NAPLO_FAJL,     # F244: a tabla a helyorzot es a veglegeset egymas mellett tartalmazza, nem cserelheto
    'F30_SZAMOZAS_BRIEF.md',
    'eszkozok/szamkiosztas.py',
    'eszkozok/ellenorzes/szabalyok.py',
    'eszkozok/ellenorzes/tesztek/test_szabalyok.py',
    'eszkozok/ellenorzes/tesztek/test_szamkiosztas.py',
}
KIZART_MAPPA = ('konkordancia/', 'generalt_proba/', '.git/',
                DN.DONTES_MAPPA + '/', DN.NYITOTT_MAPPA + '/')


def beolvasztas_adata(f):
    # a lancok almappaiban a naplok csak bovithetok, a listakat, terkepeket, jegyzekeket hash rogziti: a csere
    # megallitana a beolvasztot; a kozvetlenul a BEOLVASZTAS alatti tablak elok, azok szamot kapnak
    mappa, _, tobbi = f.partition('naplok/BEOLVASZTAS/')
    return not mappa and '/' in tobbi and tobbi.endswith('.tsv')


def kizart(f):
    return f in KIZART or f.startswith(KIZART_MAPPA) or beolvasztas_adata(f)


def _olvas(ut):
    if _FELULIR:
        felul = _FELULIR.get(os.path.normcase(os.path.abspath(ut)))
        if felul is not None:
            return felul
    with open(ut, 'rb') as f:
        return f.read().decode('utf-8')


def _fajlok(gyoker):
    """A helyorzot tartalmazo .md/.tsv fajlok (gyokerhez viszonyitott, '/'-es utak)."""
    try:
        # -z: NUL-lal elvalasztott, idezetlen utak -- e nelkul a nem ASCII
        # fajlnevet (core.quotepath) a git "naplok/mer\303\251s.md" alakban adja
        ki = subprocess.check_output(
            ['git', 'grep', '-l', '-z', '-I', '-E',
             r'(^|[^A-Za-z0-9-])(DT|N|D)-F[0-9]+', '--', '*.md', '*.tsv'],
            cwd=gyoker, stderr=subprocess.DEVNULL).decode('utf-8', errors='replace')
        talalat = [s for s in ki.split('\0') if s]
    except subprocess.CalledProcessError as e:
        if e.returncode == 1:       # nincs talalat
            talalat = []
        else:
            talalat = None
    except OSError:
        talalat = None
    if talalat is None or not os.path.isdir(os.path.join(gyoker, '.git')):
        talalat = []
        for mappa, almappak, fajlok in os.walk(gyoker):
            almappak[:] = [a for a in almappak if a != '.git']
            for nev in fajlok:
                if nev.endswith(('.md', '.tsv')):
                    talalat.append(os.path.relpath(os.path.join(mappa, nev), gyoker).replace(os.sep, '/'))
    if _FELULIR:
        talalat = list(talalat) + [f for f in FAJL.values() if f not in talalat
                                   and os.path.normcase(os.path.abspath(os.path.join(gyoker, f))) in _FELULIR]
    return sorted(f for f in talalat if not kizart(f))


def beolvaszt(gyoker, ir):
    """A dontesek/uj/ es nyitott/uj/ fajljait a fo fajlokba olvasztja (ir: lemezre, es a kis fajlokat torli;
    egyebkent csak a _FELULIR-be). Visszaad: a felhasznalt kis fajlok listaja."""
    fo = (('DONTESEK.md', DN.DONTES_MAPPA, DN.beolvaszt_dontesek),
          ('NYITOTT_FELADATOK.md', DN.NYITOTT_MAPPA, DN.beolvaszt_nyitott))
    felhasznalt = []
    for fonev, mappa, fv in fo:
        kicsik = DN.uj_fajlok(gyoker, mappa)
        if not kicsik:
            continue
        ut = os.path.join(gyoker, fonev)
        regi = _olvas(ut) if os.path.exists(ut) else ''
        uj = fv(regi, [_olvas(os.path.join(gyoker, k)) for k in kicsik])
        if ir:
            with open(ut, 'wb') as fh:
                fh.write(uj.encode('utf-8'))
            for k in kicsik:
                os.remove(os.path.join(gyoker, *k.split('/')))
        else:
            _FELULIR[os.path.normcase(os.path.abspath(ut))] = uj
        felhasznalt.extend(kicsik)
    return felhasznalt


def uj_fajl_utkozesek(gyoker):
    """F0.71: ugyanaz a helyorzo tobb kis fajlban (dontesek/uj/, nyitott/uj/) vagy a fo fajlban is definialt:
    a szamkiosztas az egesz repoban cserel, ezert ket kulonbozo dontes egy szamot kapna (2026-11-30, DT-F0a).
    Visszaad: [(helyorzo, [definialo fajlok])]; ures, ha nincs utkozes."""
    hol = {}
    for kulcs, mappa in (('DT', DN.DONTES_MAPPA), ('N', DN.NYITOTT_MAPPA)):
        for k in DN.uj_fajlok(gyoker, mappa):
            for sor in _olvas(os.path.join(gyoker, k)).splitlines():
                m = _DEF[kulcs].match(sor)
                if m:
                    hol.setdefault(m.group(1), []).append(k)
        ut = os.path.join(gyoker, FAJL[kulcs])
        if os.path.exists(ut) and DN.uj_fajlok(gyoker, mappa):
            for sor in _olvas(ut).splitlines():
                m = _DEF[kulcs].match(sor)
                if m and m.group(1) in hol:
                    hol[m.group(1)].append(FAJL[kulcs])
    return [(h, f) for h, f in sorted(hol.items()) if len(f) > 1]


def _definiciok(gyoker, fajl_kulcs):
    """Rendezett, egyedi lista: a helyorzok a definicios soruk fajlbeli sorrendjeben."""
    ut = os.path.join(gyoker, FAJL[fajl_kulcs])
    if not os.path.exists(ut):
        return [], []
    lista, ketszer = [], []
    for sor in _olvas(ut).splitlines():
        m = _DEF[fajl_kulcs].match(sor)
        if not m:
            continue
        if KIHAGY_JELOLES in sor:
            # F244: a kihagy-jelolesu sor sosem cserelodik (a csere kihagyja), ezert nem is kap szamot:
            # a DT-F141a sora minden futasban "kiosztodott", szamok egtek el es az uzenet felrevezeto volt
            continue
        if m.group(1) in lista:
            if fajl_kulcs != 'N' and m.group(1) not in ketszer:
                ketszer.append(m.group(1))
        else:
            lista.append(m.group(1))
    return lista, ketszer


def _oroklott(gyoker):
    ut = os.path.join(gyoker, *OROKLOTT_FAJL.split('/'))
    if not os.path.exists(ut):
        return set()
    return {s.strip() for s in _olvas(ut).splitlines()
            if s.strip() and not s.lstrip().startswith('#')}


def _kovetkezo_szam(gyoker, kulcs):
    ut = os.path.join(gyoker, FAJL[kulcs])
    if not os.path.exists(ut):
        return 1
    szoveg = _olvas(ut)
    if kulcs == 'N':       # F0.72: az archivalt lezart tetelek szamai is foglaltak
        arch = os.path.join(gyoker, *DN.NYITOTT_ARCHIVUM.split('/'))
        if os.path.exists(arch):
            szoveg += '\n' + _olvas(arch)
    szamok = [int(x) for x in _SZAM[kulcs].findall(szoveg)]
    return (max(szamok) if szamok else 0) + 1


def terv(gyoker=ROOT):
    """Visszaad: (hozzarendeles {helyorzo: vegleges}, figyelmeztetesek [str], arvak [str])."""
    hozzarendeles, figy, arvak = {}, [], []
    mindenhol = set()
    for f in _fajlok(gyoker):
        for m in _HELYORZO_BARMELY.finditer(_olvas(os.path.join(gyoker, f))):
            mindenhol.add(m.group(0))
    oroklott = _oroklott(gyoker)
    for kulcs in ('DT', 'N', 'D'):
        defek, ketszer = _definiciok(gyoker, kulcs)
        defek = [h for h in defek if h not in oroklott]
        for h in ketszer:
            figy.append('a(z) %s helyorzo a %s fajlban tobbszor definialt (az elso sor szamit)'
                        % (h, FAJL[kulcs]))
        if not defek:
            continue
        n = _kovetkezo_szam(gyoker, kulcs)
        for h in defek:
            hozzarendeles[h] = '%s%d' % (kulcs, n)
            n += 1
    for h in sorted(mindenhol):
        if h not in hozzarendeles and h not in oroklott:
            arvak.append(h)
    return hozzarendeles, figy, arvak


def _csere_szoveg(szoveg, hozzarendeles):
    """Sorrol sorra; a kihagy-jelolesu sor valtozatlan. Visszaad: (uj_szoveg, db)."""
    db = 0

    def csere(m):
        nonlocal db
        uj = hozzarendeles.get(m.group(0))
        if uj is None:
            return m.group(0)
        db += 1
        return uj

    sorok = szoveg.splitlines(keepends=True)
    ki = []
    for sor in sorok:
        if KIHAGY_JELOLES in sor:
            ki.append(sor)
        else:
            ki.append(_HELYORZO_BARMELY.sub(csere, sor))
    return ''.join(ki), db


def alkalmaz(gyoker, hozzarendeles, ir):
    """Visszaad: {fajl: csere_db}. `ir` hamis: nem ir."""
    eredmeny = {}
    if not hozzarendeles:
        return eredmeny
    for f in _fajlok(gyoker):
        ut = os.path.join(gyoker, f)
        regi = _olvas(ut)
        uj, db = _csere_szoveg(regi, hozzarendeles)
        if db and uj != regi:
            eredmeny[f] = db
            if ir:
                with open(ut, 'wb') as fh:
                    fh.write(uj.encode('utf-8'))
    return eredmeny


def _proza_tabla(gyoker):
    """(proza_allitas modul, a tabla utja), vagy None, ha nincs tabla. Az import lusta: csak ha van mit frissiteni."""
    ut = os.path.join(gyoker, 'adat', 'proza_forras.tsv')
    if not os.path.exists(ut):
        return None
    import proza_allitas as PA
    return PA, ut


def ujjlenyomat_elotte(gyoker, erintett):
    """A csere ELOTT (a beolvasztas utan) hivando. `erintett`: a csereben erintett fajlok. Visszaad:
    (elotte {sorindex: hash-elt sorok} az addig friss sorokra, piros [(sorszam, id, ok)] a mar elavultakra).
    Csak az erintett forrasfajlu sorok szamitanak."""
    elotte, piros = {}, []
    tabla = _proza_tabla(gyoker) if erintett else None
    if tabla is None:
        return elotte, piros
    PA, ut = tabla
    try:
        _, adat, _ = PA._tabla_sorok(PA._olvas(ut), PA.FRISS_FEJ)
    except PA.FrissHiba as h:
        return elotte, [(0, '-', 'a tabla nem olvashato: %s' % h)]
    fr, latott = PA.Frissesseg(gyoker, os.path.join(gyoker, 'motivumok'), ut), set()
    for i, mezok in adat:
        if len(mezok) != len(PA.FRISS_FEJ) or mezok[2] not in erintett:
            continue
        try:
            if fr.szamol(mezok, latott) != mezok[4]:
                raise PA.FrissHiba('a hash mar a csere elott elteresben volt')
            elotte[i] = fr.darabok(mezok[2], mezok[3])
        except PA.FrissHiba as h:
            piros.append((i + 1, mezok[0], str(h)))
    return elotte, piros


def ujjlenyomat_frissit(gyoker, hozzarendeles, elotte):
    """Az `alkalmaz(ir=True)` UTAN: uj hash annak a sornak, amely elotte friss volt, es a hash-elt sorai most
    pontosan a regiek `_csere_szoveg`-gel atirt alakjai. A tabla tobbi bajtja nem valtozik.
    Visszaad: (frissitett_db, piros [(sorszam, id, ok)])."""
    piros = []
    if not elotte:
        return 0, piros
    PA, ut = _proza_tabla(gyoker)
    sorok, adat, _ = PA._tabla_sorok(PA._olvas(ut, 'utf-8'), PA.FRISS_FEJ)
    fr, latott = PA.Frissesseg(gyoker, os.path.join(gyoker, 'motivumok'), ut), set()
    ujak = list(sorok)
    for i, mezok in adat:
        if i not in elotte:
            continue
        try:
            uj_hash = fr.szamol(mezok, latott)
            most = fr.darabok(mezok[2], mezok[3])
        except PA.FrissHiba as h:
            piros.append((i + 1, mezok[0], str(h)))
            continue
        if uj_hash == mezok[4]:
            continue
        vart = [_csere_szoveg(s, hozzarendeles)[0] for s in elotte[i]]
        if mezok[2].lower().endswith('.tsv'):
            vart = vart[:1] + sorted(vart[1:])
        if most != vart:
            piros.append((i + 1, mezok[0], 'a forrassor a szamcseren tul is valtozott'))
            continue
        veg = '\r' if sorok[i].endswith('\r') else ''
        uj_mezok = sorok[i].rstrip('\r').split('\t')
        uj_mezok[4] = uj_hash
        ujak[i] = '\t'.join(uj_mezok) + veg
    db = sum(1 for a, b in zip(sorok, ujak) if a != b)
    if not db:
        return 0, piros
    for a, b in zip(sorok, ujak):
        if a != b and (a.rstrip('\r').split('\t')[:4] != b.rstrip('\r').split('\t')[:4]
                       or a.count('\t') != b.count('\t') or a.endswith('\r') != b.endswith('\r')):
            raise RuntimeError('proza_forras.tsv: a hash mezon kivul mas is valtozna; semmit nem irtam')
    with open(ut, 'wb') as fh:
        fh.write('\n'.join(ujak).encode('utf-8'))
    return db, piros


def naplo_sorok(gyoker=ROOT):
    """A tabla adatsorai: [(helyorzo, vegleges, datum, forras)]. Hianyzo tabla: ures lista."""
    ut = os.path.join(gyoker, *NAPLO_FAJL.split('/'))
    if not os.path.exists(ut):
        return []
    sorok = _olvas(ut).splitlines()
    return [tuple(s.split('\t')) for s in sorok[1:] if s.strip() and len(s.split('\t')) == 4]


def naplo_hozzaad(gyoker, hozzarendeles, datum, forras='szamkiosztas.py'):
    """F244: a helyorzo -> vegleges parok hozzairasa a tablahoz (idempotens: a mar szereplo par nem kerul be ketszer).
    Visszaad: az ujonnan irt sorok szama. A fajl hianyakor a fejleccel jon letre."""
    ut = os.path.join(gyoker, *NAPLO_FAJL.split('/'))
    letezo = {(h, v) for h, v, _d, _f in naplo_sorok(gyoker)}
    uj = [(h, v) for h, v in hozzarendeles.items() if (h, v) not in letezo]
    if not uj:
        return 0
    szoveg = _olvas(ut) if os.path.exists(ut) else NAPLO_FEJLEC + '\n'
    if not szoveg.endswith('\n'):
        szoveg += '\n'
    szoveg += ''.join('%s\t%s\t%s\t%s\n' % (h, v, datum, forras) for h, v in uj)
    with open(ut, 'wb') as fh:
        fh.write(szoveg.encode('utf-8'))
    return len(uj)


_NAPLO_UZENET = re.compile(r'^szamkiosztas:\s*(.+)$')
_NAPLO_PAR = re.compile(r'^((?:DT|N|D)-F\d+[a-z]*)\s*→\s*((?:DT|N|D)\d+)$')


def _letezo_veglegesek(gyoker):
    """F244: a mar letezo veglegesszamok halmaza (DT: a DONTESEK.md tablazatsorai; N: a NYITOTT_FELADATOK.md es az
    archivuma barmely `N<n>` elofordulasa; D: a FELADATOK.md tablazatsorai). A kihagy-jelolesu definicios sor
    (DT-F141a) sosem kapott szamot, a commit-uzenetbeli `DT-F141a → DT996` fantom: a szam sehol nem all."""
    ki = set()
    ut = os.path.join(gyoker, FAJL['DT'])
    if os.path.exists(ut):
        ki |= {m.group(1) for m in re.finditer(r'^\|\s*(DT\d+)\s*\|', _olvas(ut), re.M)}
    ut = os.path.join(gyoker, FAJL['D'])
    if os.path.exists(ut):
        ki |= {m.group(1) for m in re.finditer(r'^\|\s*(D\d+)\s*\|', _olvas(ut), re.M)}
    szoveg = ''
    for rel in (FAJL['N'], DN.NYITOTT_ARCHIVUM):
        ut = os.path.join(gyoker, *rel.split('/'))
        if os.path.exists(ut):
            szoveg += '\n' + _olvas(ut)
    ki |= {'N' + n for n in re.findall(r'(?<![A-Za-z0-9-])N(\d{1,3})(?![A-Za-z0-9])', szoveg)}
    return ki


def naplo_visszamenoleges(gyoker=ROOT):
    """F244: a tabla feltoltese a git log szamkiosztas-commitjaibol (a commit-uzenet `A → B, C → D` alakjabol).
    Csak a VALODI kiosztas kerul be (a vegleges szam letezik, l. _letezo_veglegesek), parok egyszer.
    Visszaad: [(helyorzo, vegleges, datum, forras)] a tortenelmi sorrendben."""
    ki = subprocess.check_output(
        ['git', 'log', '--reverse', '--format=%H%x09%cs%x09%s', '--grep=^szamkiosztas:'],
        cwd=gyoker).decode('utf-8')
    letezo = _letezo_veglegesek(gyoker)
    sorok, lattam = [], set()
    for sor in ki.splitlines():
        reszek = sor.split('\t', 2)
        if len(reszek) != 3:
            continue
        m = _NAPLO_UZENET.match(reszek[2])
        if not m:
            continue
        for par in m.group(1).split(', '):
            pm = _NAPLO_PAR.match(par.strip())
            if pm and pm.group(2) in letezo and (pm.group(1), pm.group(2)) not in lattam:
                lattam.add((pm.group(1), pm.group(2)))
                sorok.append((pm.group(1), pm.group(2), reszek[1], 'git:' + reszek[0][:8]))
    return sorok


def naplo_potol(gyoker=ROOT):
    """F244: a tablabol hianyzo, a git logban szereplo valodi parok hozzaadasa (onjavito: a feltoltes es egy ag
    merge-e kozott kiosztott parok sem maradnak ki). Visszaad: az irt sorok szama."""
    letezo = {(h, v) for h, v, _d, _f in naplo_sorok(gyoker)}
    hianyzo = [x for x in naplo_visszamenoleges(gyoker) if x[:2] not in letezo]
    if not hianyzo:
        return 0
    ut = os.path.join(gyoker, *NAPLO_FAJL.split('/'))
    szoveg = _olvas(ut) if os.path.exists(ut) else NAPLO_FEJLEC + '\n'
    if not szoveg.endswith('\n'):
        szoveg += '\n'
    szoveg += ''.join('\t'.join(x) + '\n' for x in hianyzo)
    os.makedirs(os.path.dirname(ut), exist_ok=True)
    with open(ut, 'wb') as fh:
        fh.write(szoveg.encode('utf-8'))
    return len(hianyzo)


def uzenet(hozzarendeles):
    return 'szamkiosztas: ' + ', '.join('%s → %s' % (h, v) for h, v in hozzarendeles.items())


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[1])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--naplo-feltolt', action='store_true',
                   help='egyszeri (F244): a %s feltoltese a git log szamkiosztas-commitjaibol' % NAPLO_FAJL)
    g.add_argument('--proba', action='store_true', help='csak kiirja, mit cserelne')
    g.add_argument('--ir', action='store_true', help='kiosztja a szamokat es irja a fajlokat')
    ap.add_argument('--gyoker', default=ROOT, help='a repo gyokere (alapertelmezes: ez a repo)')
    ap.add_argument('--uzenet-fajl', default=None,
                    help='--ir modban ide irja a commit-uzenetet (UTF-8), ha tortent csere')
    a = ap.parse_args()

    if a.naplo_feltolt:
        sorok = naplo_visszamenoleges(a.gyoker)
        ut = os.path.join(a.gyoker, *NAPLO_FAJL.split('/'))
        with open(ut, 'wb') as fh:
            fh.write((NAPLO_FEJLEC + '\n' + ''.join('\t'.join(x) + '\n' for x in sorok)).encode('utf-8'))
        print('%s: %d par (%d helyorzo)' % (NAPLO_FAJL, len(sorok), len({x[0] for x in sorok})))
        return 0

    utkozesek = uj_fajl_utkozesek(a.gyoker)
    if utkozesek:
        for h, f in utkozesek:
            print('HIBA: a(z) %s helyorzo tobb helyen definialt (%s): a kiosztas megallt, semmi nem irodott. '
                  'Nevezd at az egyiket (kulon PR-ban), majd futtasd ujra.' % (h, ', '.join(f)), file=sys.stderr)
        return 2

    felhasznalt = beolvaszt(a.gyoker, ir=a.ir)
    if felhasznalt:
        print('%s: %s' % ('Beolvasztana' if a.proba else 'Beolvasztva', ', '.join(felhasznalt)))
    hozzarendeles, figy, arvak = terv(a.gyoker)
    for s in figy:
        print('FIGYELMEZTETES: ' + s)
    if arvak:
        print('Arva helyorzo (nincs definicios sor, nem kap szamot): ' + ', '.join(arvak))
    if not hozzarendeles:
        print('Nincs kiosztando helyorzo.')
        if a.ir and a.uzenet_fajl and felhasznalt:
            with open(a.uzenet_fajl, 'wb') as fh:
                fh.write(('szamkiosztas: beolvasztas (%s)\n' % ', '.join(felhasznalt)).encode('utf-8'))
        return 0
    print('%s kiosztas (%d helyorzo):' % ('Proba:' if a.proba else 'Kiosztas', len(hozzarendeles)))
    for h, v in hozzarendeles.items():
        print('  %s → %s' % (h, v))
    erintett = alkalmaz(a.gyoker, hozzarendeles, ir=False)
    if a.ir:
        elotte, piros = ujjlenyomat_elotte(a.gyoker, erintett)
    eredmeny = alkalmaz(a.gyoker, hozzarendeles, ir=True) if a.ir else erintett
    if a.ir:
        frissitett, piros_utana = ujjlenyomat_frissit(a.gyoker, hozzarendeles, elotte)
        if elotte or piros:
            print('adat/proza_forras.tsv: %d ujjlenyomat frissitve' % frissitett)
        for sorszam, mid, ok in piros + piros_utana:
            print('FIGYELMEZTETES: proza_forras.tsv sor %d (%s) piros marad: %s' % (sorszam, mid, ok))
        db = naplo_hozzaad(a.gyoker, hozzarendeles, datetime.date.today().isoformat())
        db += naplo_potol(a.gyoker)
        print('%s: %d uj par' % (NAPLO_FAJL, db))
    print('%s %d fajlt, osszesen %d cserevel:' %
          ('Erintene' if a.proba else 'Erintett', len(eredmeny), sum(eredmeny.values())))
    for f, db in sorted(eredmeny.items()):
        print('  %s (%d)' % (f, db))
    if a.proba and eredmeny and os.path.exists(os.path.join(a.gyoker, 'adat', 'proza_forras.tsv')):
        print('Proba: a proza_forras.tsv ujjlenyomatait csak az --ir frissiti.')
    if a.ir and a.uzenet_fajl and (eredmeny or felhasznalt):
        with open(a.uzenet_fajl, 'wb') as fh:
            fh.write((uzenet(hozzarendeles) + '\n').encode('utf-8'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
