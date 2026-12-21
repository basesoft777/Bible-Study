"""KI16.3 — a próza-ok (PROZA-TENY) lapszöveg-számlálója.

Mit számol: a KÉSZ LAP SZÖVEGÉT (`lexikon/<ID>_TUDOMANYOS.md`) nézi soronként, és
a kézzel írt próza két ismert ténytévesztését keresi. A számláló tiszta függvény
(`talalatok`): nincs benne fájl-, hálózat- vagy DB-művelet; az adat-igazolást a
külön `adat_helyes_szamok` függvény és a `--adat-ellenorzes` kapcsoló végzi.

Interfész (a KI16.4 kapu importálja): `OK_IDK`, `talalatok(lap_id, szoveg)`.

------------------------------------------------------------------------------
OK: PROZA-TENY (KI15 besorolás: `naplok/F241_KI15_besorolas_2026-12-21.md`,
H37 és I22; terv: `naplok/F241_KI16_TERV_2026-12-21.md` 3. pont). A forrás
kézi próza (`motivumok/*.md`), az értelmező próza egy kézben készül; a hibát
nem generátor vagy adat okozza, ezért a minta nem általános: az ismert téves
megfogalmazás rögzített alakját keresi. Egy találat = a lapon egy valódi,
javítandó ténytévesztés (a javítás a próza gazdájáé: KI16.8).

HIBA 1 — HAMART-001, `motivumok/HAMART-001.md:149`, lap-sor 3145 (H37):
  „az az 573, illetve 71 vers, amelyben csak ezek állnak, csoportosan kizárva
  szerepel” — a gonoszság (ra‘, H7451) csoportosan kizárt blokkja NEM 573, hanem
  571 vers; a qalal (H7043) blokkja 71 vers (az utóbbi helyes).
  Igazolás (repó-adat): `adat/jeloltek.tsv:735` — HAMART-001, 1Kir 1:52,
  „Összesítő sor 571 versre … a רַע (ra‘ …) szava áll bennük”; és
  `adat/jeloltek.tsv:736` — 1Kir 2:8, „Összesítő sor 71 versre … a קָלַל
  (qalal …)”. Ugyanezt a lap 3. szakaszának táblája is mondja (571). Az 573 az
  F123 U1 korai mérésének (2026-11-03) elavult értéke
  (`naplok/F123_U1_HAMART-001_jelolt_sorok.tsv`, `teszt_f212_cs3.py` mintája),
  amelyet a jeloltek.tsv a DT683/F212-körben 571-re javított.
  Nem igazolható / korlát: a TAHOT-ból újraszámolt érték (F224_proba: 582) a
  repó adatából nem igazolja sem az 571-et, sem az 573-at, és a két szám közötti
  eltérés okát (blokk-leválasztás az egyenként beépített versek után, 5 vers)
  itt nem döntöm el; a mérce a `adat/jeloltek.tsv` kimondott száma (az adat
  kanonikus, CLAUDE.md „Rétegek”). A számláló ezért NEM számol újra TAHOT-ból.
  Minta: (a) a „<N>, illetve <M> vers” szám-pár a „csak ezek állnak” mondatban:
  találat, ha a pár nem (571, 71) — így a helyes szám nem találat, és a számláló
  nem a „573” betűalakhoz, hanem az adat-értékhez mér; (b) a HAMART-lapon a
  „573 vers” alak bárhol (ugyanaz az elavult érték másik helyen).
  A számok (HELYES_BLOKKSZAM) kézzel rögzítettek, mert a `talalatok` tiszta; a
  teszt és a `--adat-ellenorzes` a jeloltek.tsv-ből veti össze őket.

HIBA 2 — ISTENTISZT-001, `motivumok/ISTENTISZT-001.md:55`, lap-sor 1086 (I22):
  „… az Úr nevét hívó 1Kir 18:24-et is a hamis istenekhez sorolja” — HAMIS
  állítás (a kapitány döntése, 2026-12-21): a BDB 4. jelentése („hamis
  istenekről”) az 1Kir 18:24-25, 26-ot egy isten nevén hívásként idézi, abból
  a mondatból („hívjátok segítségül a ti isteneteknek nevét”), nem az Úr nevét
  hívó mondatból; a lap tehát tévesen állítja, hogy a BDB az „Úr nevét hívó”
  1Kir 18:24-et sorolja a hamis istenekhez.
  Igazolás (repó-adat): `adat/bdb_szakasz_hu.tsv:33923` (H8034, BDB8776, 4.
  jelentés: „hamis istenekről … בְשׁ ׳קָרָא ׳א 1Kir 18:24-25, 26”) és
  `adat/bdb_vers_jelentes.tsv:150058` (H8034, 1Kir 18:24, I … -/4). A
  számláló a lapon álló téves megfogalmazást keresi; a javítás szövegét
  (KI16.8) a próza gazdája írja.
  Minta: a „Úr nevét hívó 1Kir 18:24” szerkezet, amelyet ugyanabban a mondatban
  (a következő ponttal vagy pontosvesszővel záródó szakaszban, legfeljebb
  120 karakterre) „hamis isten…” követ. Whitespace-robusztus (szóköz, NBSP,
  vékony szóköz, soft hyphen, zero-width), NFC-re normalizált szövegre; a
  ragozott alak (Úr nevét/nevén; 1Kir 18:24-et/-ben/-t) tűrt.

KIZÁRT ÁLPOZITÍV-OSZTÁLYOK (nem találat):
  - a helyes „az az 571, illetve 71 vers” mondat; bármely más (nem a „csak ezek
    állnak” mondatbeli) számpár; a táblázat „csoportosan kizárt 571 vers” sora;
  - az 1Kir 18:24 puszta említése (a Kármel-hegyi jelenet verselőszámlálása,
    „1Kir 18:24-26” tartomány, az 1Kir 18:24 sor a helytáblában, Illés-helyek);
  - a „hamis istenekről” BDB-jelentés említése az 1Kir 18:24-re vonatkozó
    „Úr nevét hívó” jellemzés nélkül; az 1Kir 18:25-26-ra (a Baál nevére)
    vonatkozó állítás.
KORLÁT: a szerkezetek soronként keresettek; a lap bekezdései egy sorban állnak
(generált lap), a sortöréssel két sorra tört mondat nem találat. A mintát más
téves megfogalmazás nem fogja meg: új PROZA-TENY eset új sor a `_MINTAK`-ban.

CLI: python eszkozok/ki16_szamlalo/proza.py --elonezet <mappa>
         [--lap HAMART-001 ...] [--tsv <ki>] [--proba-ki15 <ki15_leletek.tsv>]
         [--adat-ellenorzes]
Kilépési kód: 0 ha minden vizsgalista-sor MEGTALÁLT (és az adat-ellenőrzés
egyezik); egyébként 1.
"""

import argparse
import os
import re
import sys
import unicodedata

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

OK_IDK = ('PROZA-TENY',)
OK = 'PROZA-TENY'

# A ra' (H7451) és a qalal (H7043) csoportosan kizárt blokkjának versszáma:
# adat/jeloltek.tsv:735 (571) és :736 (71); l. a modulfejet.
HELYES_BLOKKSZAM = (571, 71)
ELAVULT_BLOKKSZAM = 573

ALAPLAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')

_KOZ = r'[ \u00a0\u2007\u2009\u202f\t]'  # szóköz-félék; a tisztítás után csak ' '


def _tisztit(sor: str) -> str:
    """NFC, láthatatlan jelek ki, szóköz-félék egységesítve (a találat-idézethez)."""
    sor = unicodedata.normalize('NFC', sor)
    sor = re.sub('[\u00ad\u200b\u200c\u200d\u2060\ufeff]', '', sor)
    sor = re.sub('[\u00a0\u2007\u2009\u202f\t]+', ' ', sor)
    return sor


# (a) a „<N>, illetve <M> vers, amelyben csak ezek állnak” számpár
_RE_PAR = re.compile(
    r'(\d+)\s*,\s*illetve\s+(\d+)\s+vers\b(?=[^.]{0,40}\bcsak\s+ezek\s+állnak)')
# (b) az elavult 573 a HAMART-lapon bárhol
_RE_ELAVULT = re.compile(r'(?<![\d.,])%d\s+vers\b' % ELAVULT_BLOKKSZAM)
# ISTENTISZT: az Úr nevét hívó 1Kir 18:24 + hamis istenek ugyanabban a mondatban
_RE_KIR = re.compile(
    r'\bÚr\s+nev(?:ét|én|e)\s+hívó\s+1\s*Kir\s*18:24\S*[^.;]{0,120}?hamis\s+isten\w*')


def _sor_talalatok(lap_id: str, sor: str) -> list:
    """Egy (már tisztított) sor találatai: az idézetek listája."""
    talalt = []  # (kezdet, veg, idezet); minden előfordulás számít
    if lap_id == 'HAMART-001':
        for m in _RE_PAR.finditer(sor):
            par = (int(m.group(1)), int(m.group(2)))
            if par != HELYES_BLOKKSZAM:
                talalt.append((m.start(), m.end(), m.group(0)))
        for m in _RE_ELAVULT.finditer(sor):
            # csak az egyazon pozíción átfedő (a) mintával közös találat duplikátum
            if not any(m.start() < v and k < m.end() for k, v, _ in talalt):
                talalt.append((m.start(), m.end(), m.group(0)))
    for m in _RE_KIR.finditer(sor):
        talalt.append((m.start(), m.end(), m.group(0)))
    talalt.sort()
    return [t[2] for t in talalt]


def talalatok(lap_id: str, szoveg: str) -> list:
    """(ok_id, sor_szam (1-tól), idézet) — a lap teljes szövegére; tiszta függvény."""
    ki = []
    szoveg = unicodedata.normalize('NFC', szoveg)
    for n, sor in enumerate(szoveg.split('\n'), 1):
        sor = sor.rstrip('\r')
        for idezet in _sor_talalatok(lap_id, _tisztit(sor)):
            ki.append((OK, n, idezet))
    return ki


def adat_helyes_szamok(jeloltek_tsv: str) -> tuple:
    """A (ra‘-blokk, qalal-blokk) versszám az adat/jeloltek.tsv-ből (HAMART-001
    „Összesítő sor N versre” sorai; a ra‘ a רַע, a qalal a קָלַל szavú sor)."""
    ra = qalal = None
    with open(jeloltek_tsv, encoding='utf-8', newline='') as f:
        for sor in f:
            mezok = sor.rstrip('\r\n').split('\t')
            if len(mezok) < 5 or mezok[0] != 'HAMART-001':
                continue
            m = re.match(r'Összesítő sor (\d+) versre', mezok[4])
            if not m:
                continue
            if 'ra‘' in mezok[4]:
                ra = int(m.group(1))
            elif 'qalal' in mezok[4]:
                qalal = int(m.group(1))
    return (ra, qalal)


def _lap_olvas(mappa: str, lap_id: str):
    ut = os.path.join(mappa, 'lexikon', lap_id + '_TUDOMANYOS.md')
    if not os.path.isfile(ut):
        return None
    with open(ut, encoding='utf-8', newline='') as f:
        return f.read()


def _ki15_sorok(ut: str) -> list:
    """A vizsgalista a modul okaihoz: (ok_id, lap, lelet, [sor_ki14...], idezet)."""
    ki = []
    with open(ut, encoding='utf-8', newline='') as f:
        for sor in f:
            sor = sor.rstrip('\r\n')
            if not sor or sor.startswith('#') or sor.startswith('ok_id\t'):
                continue
            m = sor.split('\t')
            if len(m) < 5 or m[0] not in OK_IDK:
                continue
            sorok = [int(x) for x in re.split(r'\s*,\s*', m[3].strip()) if x]
            ki.append((m[0], m[1], m[2], sorok, m[4]))
    return ki


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description='KI16.3 PROZA-TENY számláló')
    ap.add_argument('--elonezet', required=True)
    ap.add_argument('--lap', nargs='*')
    ap.add_argument('--tsv')
    ap.add_argument('--proba-ki15')
    ap.add_argument('--adat-ellenorzes', action='store_true')
    ap.add_argument('--ok', help='csak ennek az oknak a sorai és összege (az utolsó kiírt egész az ok összege a vizsgált lapokon); ismeretlen azonosítóra hibával (2) áll meg; a --proba-ki15-tel együtt tiltott (2)')
    a = ap.parse_args(argv)
    if a.ok is not None and a.proba_ki15:
        ap.error('az --ok és a --proba-ki15 együtt tiltott (a próba nem szűr az okra: a visszatérési kód minden okból számolódik)')
    if a.ok is not None and a.ok not in OK_IDK:
        print('HIBA: ismeretlen ok: %s (a modul okai: %s)' % (a.ok, ', '.join(OK_IDK)), file=sys.stderr)
        return 2

    lapok = a.lap or list(ALAPLAPOK)
    osszes = []  # (lap, sor, ok, idezet)
    szovegek = {}
    for lap in lapok:
        sz = _lap_olvas(a.elonezet, lap)
        if sz is None:
            print('# hiányzik: %s' % lap, file=sys.stderr)
            continue
        szovegek[lap] = sz
        for ok, n, idezet in talalatok(lap, sz):
            osszes.append((lap, n, ok, idezet))

    for ok in ((a.ok,) if a.ok else OK_IDK):
        for lap in szovegek:
            db = sum(1 for t in osszes if t[0] == lap and t[2] == ok)
            print('%s\t%s\t%d' % (ok, lap, db))
    if a.ok:
        print('OSSZES\t%s\t%d' % (a.ok, sum(1 for t in osszes if t[2] == a.ok)))
    else:
        print('OSSZES\t-\t%d' % len(osszes))

    if a.tsv:
        with open(a.tsv, 'w', encoding='utf-8', newline='') as f:
            f.write('lap\tsor\tok_id\tidezet\n')
            for lap, n, ok, idezet in osszes:
                f.write('\t'.join((lap, str(n), ok, idezet.replace('\t', ' '))) + '\n')

    kod = 0
    if a.proba_ki15:
        for ok, lap, lelet, sorok, idezet in _ki15_sorok(a.proba_ki15):
            if lap not in szovegek:
                allapot = 'ÁLNEGATÍV'
            else:
                ok_sorok = {t[1] for t in osszes if t[0] == lap and t[2] == ok}
                allapot = 'MEGTALÁLT' if all(s in ok_sorok for s in sorok) else 'ÁLNEGATÍV'
            if allapot != 'MEGTALÁLT':
                kod = 1
            print('%s\t%s\t%s\t%s\t%s' % (allapot, ok, lap, lelet,
                                          ','.join(str(s) for s in sorok)))
    if a.adat_ellenorzes:
        gyoker = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        szamok = adat_helyes_szamok(os.path.join(gyoker, 'adat', 'jeloltek.tsv'))
        egyezik = szamok == HELYES_BLOKKSZAM
        print('ADAT\tjeloltek.tsv\t%s\t%s' % (szamok, 'EGYEZIK' if egyezik else 'ELTÉR'))
        if not egyezik:
            kod = 1
    return kod


if __name__ == '__main__':
    sys.exit(main())
