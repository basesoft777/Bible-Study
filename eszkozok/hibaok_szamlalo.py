#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hibaok_szamlalo.py -- F241-D20: okonkénti gépi számláló a teljes adaton.

Az F241 feladat D20 lépése: minden hibaokra egy függvény, amely a TELJES adaton
(a releváns `adat/*.tsv` / `konkordancia/*.tsv` tábla minden során) megszámolja
az ok előfordulásait, és külön lap-hatásmutatót ad. A lapmutató kizárólag a
négy megnevezett, frissen generált külső előnézetet méri; a kiadott lapfájlokat
nem olvassa és nem írja. Küszöb alatti motívum nincs a laphatás körében.

Kimeneti formátum (soronként egy ok, kiegészítve proveniencia-sorral):
    ok_id<TAB>tabla_db<TAB>lap_db<TAB>pelda(legfeljebb 3)
    scope=teljes adattábla; lapelőnézet=<négy cél ID> | forras=... | ts=<ISO>

A folt-kapu (`eszkozok/folt_kapu.py`, E49) az utolsó kiírt egész számot veszi
mért értéknek (`re.findall(r'-?\\d+', kimenet)[-1]`); ezért a sor végén egy
összesített egész számot is kiírunk. Ha egy ok mintája a fájlokból nem
egyértelmű, a függvény `NotImplementedError`-t dob, és a jelentésben
dokumentáljuk a hiányt.

Futtatás (a repó gyökeréből):
    python eszkozok/hibaok_szamlalo.py                  # minden regisztrált ok, mérési TSV
    python eszkozok/hibaok_szamlalo.py --ok szotari_jel # egy ok részletesen
    python eszkozok/hibaok_szamlalo.py --ok hu_illeszt_szemelyjel  # F241 HU-ILLESZT-SZEMELYJEL (a mai táblán 0)
    python eszkozok/hibaok_szamlalo.py --ok heber_sorrend_magyar_atrendez  # F241: átrendezett = hibaszám; a beágyazott külön sor
    python eszkozok/hibaok_szamlalo.py --ok sece_homonim_alsor --lap-kimenet <előnézet-gyökér>
                                                        # a B81 öt forrásolt G–H páros alsor-hibája (tábla + lap)
    python eszkozok/hibaok_szamlalo.py --ir <path>      # kimenet fájlba (TSV)
"""
import argparse
import datetime
import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8')

ESZKOZOK = os.path.dirname(os.path.abspath(__file__))
GYOKER = os.path.abspath(os.path.join(ESZKOZOK, '..'))
ADAT = os.path.join(GYOKER, 'adat')
KONK = os.path.join(GYOKER, 'konkordancia')

# A három induló ok (a gazda 9 állapotfájl, 2026-12-10).
OK_SZOTARI_JEL = 'szotari_jel'
OK_PONTCIM = 'pontcim'
OK_PONTCIM_MARKER = 'pontcim_marker'
OK_PONTCIM_LAP_JELOLT = 'pontcim_lap_jelolt'
OK_GONDOLATJEL_NEM_JELENTES = 'gondolatjel_nem_jelentes'
OK_SECE_HOMONIM = 'sece_homonim'
OK_SECE_HOMONIM_G1311_H2254 = 'sece_homonim_g1311_h2254'
OK_SECE_HOMONIM_ALSOR = 'sece_homonim_alsor'
OK_GK27_HIANY_ELFEDES = 'gk27_hiany_elfedes'
OK_HU_ILLESZT_SZEMELYJEL = 'hu_illeszt_szemelyjel'
OK_S9_USZ_EGYELEMU = 's9_usz_egyelemu'
OK_BDB_GLOSSZA_ELSO_ALANY = 'BDB-GLOSSZA-ELSO-ALANY'
OK_BDB_MAQQEF_ALEF = 'BDB-MAQQEF-ALEF'

# A B81 (`adat/sece_homonim_alsor.tsv`) mérési referenciája: a forrással igazolt 5 G–H pár és a B15 alsor
# (entry_id). A forrásuk a `naplok/F241_D20_SECE_*megallapitas*.md` fájlok és a B81 `forras` oszlopa.
SECE_ALSOR_REFERENCIA = (
    ('G1311', 'H2254', 'H2254B'),
    ('G5351', 'H2254', 'H2254B'),
    ('G5356', 'H2256', 'H2256D'),
    ('G1311', 'H2717', 'H2717A'),
    ('G5590', 'H2416', 'H2416E'),
)

# (a) Nyers BDB/Thayer szövegkritikai jel/rövidítés a magyar szótári szövegben.
# A gazda 9 kéri ezeket a mintákat; a mért számot az adott sor forditas_hu
# cellájában való előfordulásként számoljuk.
SIGLA_MINTAK = ('ᵐ5', 'ᵑ6', 'Kt', 'Qr', 'Jastr', 'We', 'Dy')
SZOTARAK = ('BDB', 'Thayer')
# A K48 (F241-D20) szűkítése: a mintán (80 tétel, rétegzett, seed 42;
# naplok/F241_D20_team_jegyzetek/szotari_jel/minta_itelettel.tsv) a 7 645 nyers előfordulásból 0 volt hiba: a
# forráshű jel, amelyet a megjelenítés felold, nem hiba; a részsztring („Weiss”, „Dyck”) álpozitív. Hiba tehát az
# a jel, amelyet egyik megjelenítő réteg sem old fel: sem a lapgen `_BDB_CSERE`-je (eszkozok/lapgen/bemenet/kartya.py),
# sem a BDB-jelmagyarázat (eszkozok/olvaso_szerver/konfig/bdb_jelek.tsv; ez csak a BDB-szöveget oldja fel, a Thayert
# nem). Az `elavult` sor a lapra nem kerül (SEMA 2.14), nem számít.
BDB_JELEK_UT = os.path.join(GYOKER, 'eszkozok', 'olvaso_szerver', 'konfig', 'bdb_jelek.tsv')

# A lap-hatásmutató kizárólag frissen generált külső előnézeteket olvas. A három
# kiadott mérőlap és az ANTROP próbalap szerepel; küszöb alatti ID nincs köztük.
CEL_LAPOK = ('HAMART-001', 'ISTENTISZT-001', 'TEREMT-001', 'ANTROP-001')
LAP_KIMENET = None

# (b) Jelentés nélküli pontcím (B17): a `bdb_szakasz_hu.tsv` táblában az
# `utvonal` oszlop "cim" vagy "-/N/-" mintára illeszkedik, a `szoveg_hu` üres,
# és a `kategoria` mező "jelolo_nelkul". A B17-es horgony nélküli sorok
# pontcímek, amelyekhez nem tartozik magyar szöveg.
PONTCIM_FORRAS_JELOLOK = frozenset(('point', 'section', 'remarks'))


# --- TSV olvasás (a `csv` modul ezeken a táblákon tilos; CLAUDE.md) ---
def tsv_sorok(ut):
    """Soronként egy listát ad; az első sor a fejléc, a többi adat. A `#` sorok kimaradnak."""
    sorok = []
    with open(ut, 'r', encoding='utf-8', newline='\n') as f:
        for sor in f:
            sor = sor.rstrip('\n')
            if not sor or sor.startswith('#'):
                continue
            sorok.append(sor.split('\t'))
    return sorok


def iras_ts(most=None):
    """Aktuális idő ISO-formátumban (UTC)."""
    if most is None:
        most = datetime.datetime.now(datetime.timezone.utc)
    return most.replace(microsecond=0).isoformat().replace('+00:00', 'Z')


def _lap_keszlet():
    """(a meglévő egyeztetett előnézeti lapok útjai, a hiányzó lapok nevei) a LAP_KIMENET alatt; LAP_KIMENET
    nélkül (None, [])."""
    if LAP_KIMENET is None:
        return None, []
    utvonalak = [os.path.join(LAP_KIMENET, 'lexikon', azon + '_TUDOMANYOS.md') for azon in CEL_LAPOK]
    return ([ut for ut in utvonalak if os.path.isfile(ut)],
            [azon for azon, ut in zip(CEL_LAPOK, utvonalak) if not os.path.isfile(ut)])


def _lap_scope():
    """A proveniencia-sor lapelőnézet-része: csak a ténylegesen mért lapok neve, a hiányzók utána „hiányzik: …"
    alakban (F241-KU6-KIS-ÚJ)."""
    if not LAP_KIMENET:
        return 'nincs megadva'
    utak, hianyzo = _lap_keszlet()
    mert = [os.path.basename(u).split('_TUDOMANYOS.md')[0] for u in utak or []]
    return ','.join(mert) + (' (hiányzik: %s)' % ','.join(hianyzo) if hianyzo else '')


def lap_utak():
    """A meglévő egyeztetett előnézeti lapok útja; a hiányzó lap név szerint kimarad, figyelmeztetéssel a
    stderr-re (F241-KU6-KIS-ÚJ). Ha egyik lap sincs meg, az mérési hiba marad."""
    utak, hianyzo = _lap_keszlet()
    if utak is None:
        return None
    if hianyzo and not utak:
        raise FileNotFoundError('A D20 lap-hatásméréshez hiányzó előnézet: ' + ', '.join(hianyzo))
    if hianyzo:
        print('FIGYELMEZTETÉS: a D20 lap-hatásmérésből kimarad (hiányzó előnézet): ' + ', '.join(hianyzo),
              file=sys.stderr)
    return utak


ABBR_RX = re.compile(r'<abbr\b[^>]*>.*?</abbr>', re.S)


def minta_helyek(szoveg, minta):
    """A minta kezdőhelyei: a rövid ASCII sigla teljes szóként, a speciális jelalak szó szerint."""
    helyek = [t.start() for t in re.finditer(re.escape(minta), szoveg)] if minta else []
    if minta and minta[0].isascii() and minta[0].isalpha():
        vege = len(minta)
        return [i for i in helyek
                if not (i and szoveg[i - 1].isalpha())
                and not (i + vege < len(szoveg) and szoveg[i + vege].isalpha())]
    return helyek


def minta_db(szoveg, minta):
    """A rövid ASCII siglát teljes szóként, a speciális jelalakot szó szerint számolja."""
    return len(minta_helyek(szoveg, minta))


def szamlalo_lapokon(minta, abbr_nelkul=False):
    """A minta (sztring vagy tuple) lapelőfordulásai; az ASCII sigla teljes
    szóként számít. Visszaadja a darabszámot és legfeljebb 3 példát. `abbr_nelkul`:
    a `<abbr …>…</abbr>` jelölt előfordulás (a jelmagyarázattal feloldott jel) nem számít,
    csak a nyers (F241-KI16)."""
    if isinstance(minta, str):
        mintak = (minta,)
    else:
        mintak = tuple(minta)
    utak = lap_utak()
    if utak is None:
        return None, []
    lap_db = 0
    peldak = []
    for ut in utak:
        with open(ut, 'r', encoding='utf-8', newline='\n') as f:
            szoveg = f.read()
        if abbr_nelkul:
            szoveg = ABBR_RX.sub('', szoveg)
        for m in mintak:
            # Az ASCII siglák egész szavak: pl. `We` nem talál rá a
            # `Weiss`, `Wetstein`, `Wenham` vagy `Weltschöpfung` szóra.
            darab = minta_db(szoveg, m)
            if darab:
                lap_db += darab
                if len(peldak) < 3:
                    sor_minta = None
                    for sor in szoveg.split('\n'):
                        if minta_db(sor, m):
                            sor_minta = sor.strip()[:80]
                            break
                    rel = os.path.relpath(ut, GYOKER).replace('\\', '/')
                    peldak.append('%s: %s [%s]' % (rel, m, sor_minta or ''))
    return lap_db, peldak


# --- (a) Nyers BDB/Thayer szövegkritikai jel/rövidítés a magyar szótári szövegben ---
def bdb_jelmagyarazat(ut=None):
    """A BDB-jelmagyarázat (`bdb_jelek.tsv`) jelei; a fájl hiánya hiba (nem néma üres halmaz)."""
    sorok = tsv_sorok(ut or BDB_JELEK_UT)
    i_jel = sorok[0].index('jel')
    return {s[i_jel] for s in sorok[1:] if len(s) > i_jel and s[i_jel]}


def lapgen_feloldja(jel):
    """Igaz, ha a lapgen BDB-cseréje (`kartya._BDB_CSERE`) a jelet önmagában is lecseréli (ᵐ5, ᵑ6, Kt, Qr)."""
    sys.path.insert(0, ESZKOZOK)
    from lapgen.bemenet.kartya import _BDB_CSERE
    return any(rx.sub(uj, jel) != jel for rx, uj in _BDB_CSERE)


def feloldott_jelek(szotar, jelmagyarazat):
    """A szótár szövegében a megjelenítés által feloldott minták: a lapgen-csere mindkét szótárra, a
    jelmagyarázat csak a BDB-re."""
    return {m for m in SIGLA_MINTAK if lapgen_feloldja(m) or (szotar == 'BDB' and m in jelmagyarazat)}


def szamol_szotari_jel():
    """K48 (F241-D20): a SIGLA_MINTAK fel nem oldott, szóhatáros előfordulásai (`minta_db`) a `forditasok.tsv`
    `forditas_hu` oszlopának nem `elavult` BDB- és Thayer-soraiban. A régi definíció (minden részsztring, minden
    sor, feloldottak is: 7 645) leltár volt, nem hibaszám. A lapmutató (F241-KI16, D7) a jelmagyarázatban (`bdb_jelek.tsv`)
    álló, de `<abbr>` nélküli, nyers, szóhatáros előfordulás: a lapgen a jelmagyarázat jeleit abbr-ral jelöli, a jelölt nem
    hiba. A tábla-oldal változatlan."""
    jelmagyarazat = bdb_jelmagyarazat()
    feloldott = {sz: feloldott_jelek(sz, jelmagyarazat) for sz in SZOTARAK}
    # A B78 (`adat/szotar_hu_javitas.tsv`) cseréi a lapgen módján (a folt-számláló `javit`-ja): a javítósorral
    # javított jel nem számít.
    sys.path.insert(0, ESZKOZOK)
    import folt_szamlalo as FSZ
    b78_ut = os.path.join(ADAT, 'szotar_hu_javitas.tsv')
    jav = FSZ.b78(GYOKER) if os.path.isfile(b78_ut) else {}
    tabla_db = 0
    peldak = []
    ut = os.path.join(ADAT, 'forditasok.tsv')
    sorok = tsv_sorok(ut)
    fej = sorok[0]
    try:
        idx_szotar = fej.index('szotar')
        idx_mezo = fej.index('mezo')
        idx_forditas = fej.index('forditas_hu')
        idx_allapot = fej.index('allapot')
    except ValueError as e:
        raise RuntimeError('forditasok.tsv fejlece nem tartalmazza a szukseges oszlopot: %s' % e)
    for sor in sorok[1:]:
        if len(sor) <= max(idx_szotar, idx_mezo, idx_forditas, idx_allapot):
            continue
        if sor[idx_szotar] not in SZOTARAK:
            continue
        if sor[idx_mezo] != 'forditas_hu' or sor[idx_allapot] == 'elavult':
            continue
        strong = sor[fej.index('strong')]
        if sor[idx_szotar] == 'Thayer' and re.match(r'^G\d{1,3}$', strong):
            strong = 'G%04d' % int(strong[1:])
        forras = FSZ.javit(jav, (sor[idx_szotar], strong, sor[fej.index('jelentes_szam')]), sor[idx_forditas])
        for m in SIGLA_MINTAK:
            if m in feloldott[sor[idx_szotar]]:
                continue
            helyek = minta_helyek(forras, m)
            tabla_db += len(helyek)
            if helyek and len(peldak) < 3:
                i = helyek[0]
                peldak.append('%s %s %s %s: …%s…' % (
                    sor[idx_szotar], sor[fej.index('strong')], sor[fej.index('jelentes_szam')], m,
                    forras[max(0, i - 40):i + 40].replace('\t', ' ')))
    # F241-KI16 (D7): a lapgen a jelmagyarázat jeleit <abbr>-ral jelöli (a lap és az olvasó ugyanabból a bdb_jelek.tsv-ből
    # old fel); a lap-oldal a jelmagyarázatban álló, de <abbr> nélküli (nyers) előfordulást számolja. A jelmagyarázatban
    # nem álló jeleket (a lapokon pl. Dl, Zim, Lzb, Ba, Gei, Wh, Baen, Gi) a számláló nem méri: a SIGLA_MINTAK minden
    # jele a jelmagyarázatban áll; a hiányzók pótlása a KU6-tétel (a BDB rövidítésjegyzékéből, forrással).
    lap_db, lap_peldak = szamlalo_lapokon(tuple(m for m in SIGLA_MINTAK if m in jelmagyarazat), abbr_nelkul=True)
    peldak.extend(lap_peldak[:max(0, 3 - len(peldak))])
    return tabla_db, lap_db, peldak


# --- (b) Jelentés nélküli pontcím (B17) ---
def itelet_tabla(nev, ertelmezo_nev):
    """Az `adat/<nev>` ítélettábla a lapgen tiszta értelmezőjével (`lapgen.bemenet.szotari.<ertelmezo_nev>`; hibánál
    BemenetHiba, nem néma {}); a tábla hiánya: {}."""
    ut = os.path.join(ADAT, nev)
    if not os.path.isfile(ut):
        return {}
    sys.path.insert(0, ESZKOZOK)
    from lapgen.bemenet import szotari
    with open(ut, encoding='utf-8') as f:
        return getattr(szotari, ertelmezo_nev)(f.read())


# A nem hiba, nem nulla tételek (DT-F241tma, DT-F241tmf): okonként a legutóbbi mérés név szerinti listája; a kimenet
# külön „nyitott” sorban adja.
NYITOTT = {}


def pontcim_jelolheto():
    """A B17 előszűrője a glossza-próba nélkül (illesztett, nem üres, nem cím/fej, kézi címke nélkül):
    [(strong, sorszam, bdb_id, utvonal)]."""
    return [j[:4] for j in _pontcim_sorok(lambda jel, hu, kk: True)]


def pontcim_jeloltek():
    """A B17 jelöltjei (lásd `_pontcim_sorok`): azok a jelölhető sorok, amelyekre a glosszaszabály üreset ad."""
    sys.path.insert(0, ESZKOZOK)
    from lapgen.bemenet import kartya_lap
    return _pontcim_sorok(lambda jel, hu, kk: not kartya_lap._szakasz_glossza(jel, None, hu, False, kk))


def _pontcim_sorok(proba):
    """A B17 sorai a teljes BDB-szakasztáblán (a 2026-12-11-i leltár szabálya,
    naplok/F241_D20_B17_glossza_nelkul_leltar_2026-12-11.tsv fejléce): `kategoria=illeszkedik`, nem üres `szoveg_hu`,
    az `utvonal` nem cím/fej, nincs kézi szakaszcímke (`szotar_szakasz_cimke.tsv`), és a generátor glosszaszabálya
    a sor a `proba(jel, szoveg_hu)` szerint (a jelöltnél: a `_szakasz_glossza` üres glosszát ad):
    [(strong, sorszam, bdb_id, utvonal, jel)]."""
    cimke = {(s[1], s[3]) for s in tsv_sorok(os.path.join(ADAT, 'szotar_szakasz_cimke.tsv'))[1:]
             if len(s) > 3 and s[0] == 'BDB'}
    sorok = tsv_sorok(os.path.join(ADAT, 'bdb_szakasz_hu.tsv'))
    i = {k: n for n, k in enumerate(sorok[0])}
    ki = []
    for s in sorok[1:]:
        if len(s) <= i['szoveg_hu'] or s[i['kategoria']] != 'illeszkedik' or not s[i['szoveg_hu']].strip():
            continue
        ut = s[i['utvonal']]
        if ut.startswith(('cim', 'fej')) or (s[i['strong']], ut) in cimke:
            continue
        if proba(s[i['jel']], s[i['szoveg_hu']], (s[i['bdb_id']], ut)):
            ki.append((s[i['strong']], s[i['sorszam']], s[i['bdb_id']], ut, s[i['jel']]))
    return ki


def szamol_pontcim():
    """B17 (jelentés nélküli pontcím), DT-F241tmf (c): a jelöltek (`pontcim_jeloltek`) a pontcím-ítélettábla
    (`adat/pontcim_itelet.tsv`, SEMA 2.98, kulcs strong + sorszam) szerint: `hiba` → hiba; `alak_szerkezeti` → kizárva;
    `kontextusfuggo`, `nem_eldontheto` → nyitott (név szerint). Amíg van besorolatlan jelölt, a mért szám a jelöltek
    száma, „jelölt, nem hibaszám” jelöléssel (a példák első eleme); a tanú (`bdb_id`, `utvonal`) eltérése és a
    jelöltlistán kívüli ítéletsor elavult sorként jelenik meg."""
    jeloltek = pontcim_jeloltek()
    itelet = itelet_tabla('pontcim_itelet.tsv', 'pontcim_itelet_ertelmez')
    hiba, nyitott, besorolatlan, elavult = [], [], [], []
    kulcsok = set()
    for strong, sorszam, bdb_id, ut, jel in jeloltek:
        kulcsok.add((strong, sorszam))
        nev = '%s|%s %s' % (strong, sorszam, ut)
        t = itelet.get((strong, sorszam))
        if t is None:
            besorolatlan.append(nev)
            continue
        if (t[0], t[1]) != (bdb_id, ut):
            elavult.append(nev + ' (tanú: %s %s)' % (t[0], t[1]))
            continue
        if t[3] == 'hiba':
            hiba.append(nev)
        elif t[3] in ('kontextusfuggo', 'nem_eldontheto'):
            nyitott.append(nev + ' [%s]' % t[3])
    # A jelöltlistán kívüli ítéletsor (a sor ma glosszát kap): a `hiba` ítéletű megoldott; a nem-hiba ítéletű
    # (`alak_szerkezeti`, `kontextusfuggo`, `nem_eldontheto`) fordított hiba: a generátor glosszát ad oda, ahol a
    # besorolás szerint nincs önálló jelentés (hamis olvasói tartalom; F241-D20, a pontcim-kör). A már nem jelölhető
    # (nem illesztett, cím/fej, kézi címkés, eltűnt) sor és a tanú-eltérés elavult.
    jelolheto = {(s, n): (b, u) for s, n, b, u in pontcim_jelolheto()}
    megoldott, forditott = [], []
    for k, t in itelet.items():
        if k in kulcsok:
            continue
        if jelolheto.get(k) != (t[0], t[1]):
            elavult.append('%s|%s (nem jelölhető)' % k)
        elif t[3] == 'hiba':
            megoldott.append(k)
        else:
            forditott.append('%s|%s %s [forditott: %s]' % (k[0], k[1], t[1], t[3]))
    hiba += forditott
    NYITOTT[OK_PONTCIM] = nyitott
    fej = ('jeloltek=%d; hiba=%d (ebből fordított %d); nyitott=%d; megoldott=%d; besorolatlan=%d; elavult_itelet=%d'
           % (len(jeloltek), len(hiba), len(forditott), len(nyitott), len(megoldott), len(besorolatlan),
              len(elavult)))
    if besorolatlan or elavult:
        return len(jeloltek), None, ['jelölt, nem hibaszám: ' + fej] + (elavult + besorolatlan)[:2]
    return len(hiba), None, [fej] + hiba[:2]


def szamol_pontcim_marker():
    """A ténylegesen elveszett BDB pontjelölőket számolja a teljes illesztésben.

    Csak akkor hiba, ha a forrássor valódi pont/szakasz/megjegyzés-jelölőt
    hordoz, a magyar illesztés pedig üres jelölőt adott neki. A `cim` fejléc,
    illetve a jelöletlen bekezdés (`jelolo_nelkul`) önmagában nem pontcímhiba.
    """
    tabla_db = 0
    peldak = []
    ut = os.path.join(ADAT, 'bdb_szakasz_hu.tsv')
    sorok = tsv_sorok(ut)
    fej = sorok[0]
    try:
        idx_utvonal = fej.index('utvonal')
        idx_kategoria = fej.index('kategoria')
        idx_szoveg = fej.index('szoveg_hu')
        idx_strong = fej.index('strong')
        idx_sorszam = fej.index('sorszam')
    except ValueError as e:
        raise RuntimeError('bdb_szakasz_hu.tsv fejlece nem tartalmazza a szukseges oszlopot: %s' % e)
    forras_ut = os.path.join(ADAT, 'bdb_szakaszok.tsv')
    forras_sorok = tsv_sorok(forras_ut)
    forras_fej = forras_sorok[0]
    try:
        fi_strong = forras_fej.index('strong')
        fi_sorszam = forras_fej.index('sorszam')
        fi_jelolo = forras_fej.index('jelolo')
        fi_jel = forras_fej.index('jel')
    except ValueError as e:
        raise RuntimeError('bdb_szakaszok.tsv fejlece nem tartalmazza a szukseges oszlopot: %s' % e)
    forrasok = {(s[fi_strong], s[fi_sorszam]): s for s in forras_sorok[1:]}
    for sor in sorok[1:]:
        if len(sor) <= max(idx_utvonal, idx_kategoria, idx_szoveg, idx_strong, idx_sorszam):
            continue
        forras = forrasok.get((sor[idx_strong], sor[idx_sorszam]))
        if forras is None:
            continue
        if forras[fi_jelolo] not in PONTCIM_FORRAS_JELOLOK or not forras[fi_jel].strip():
            continue
        if sor[fej.index('jel')].strip():
            continue
        tabla_db += 1
        if len(peldak) < 3:
            peldak.append('%s %s %s utvonal=%s' % (
                sor[idx_strong], sor[idx_sorszam], ut.split(os.sep)[-1], sor[idx_utvonal]
            ))
    # A pontjelölő táblaillesztési mező; a lapokon nincs hozzá stabil nyers minta.
    lap_db = 0
    return tabla_db, lap_db, peldak


def szamol_pontcim_lap_jelolt():
    """Négy előnézetben a BDB-apparátus olyan félkövér címeit számolja, amelyek
    csak pontjelet mutatnak. Ez laphatás-jelölt, nem szemantikailag igazolt hiba;
    a teljes adattáblás `pontcim` számlálót nem helyettesíti."""
    utak = lap_utak()
    if utak is None:
        return None, None, []
    lap_db, peldak = 0, []
    for ut in utak:
        aktiv = False
        with open(ut, 'r', encoding='utf-8', newline='\n') as f:
            for sor in f:
                if sor.startswith('<!-- APPARATUS-KEZDET: H'):
                    aktiv = True
                    continue
                if sor.startswith('<!-- APPARATUS-VÉGE: H'):
                    aktiv = False
                    continue
                if not aktiv:
                    continue
                m = re.match(r'^- \*\*([^*]+)\*\*$', sor.rstrip('\n'))
                if m and not re.search(r'\s[—–]\s', m.group(1)):
                    lap_db += 1
                    if len(peldak) < 3:
                        rel = os.path.relpath(ut, GYOKER).replace('\\', '/')
                        peldak.append('%s: %s' % (rel, m.group(1)))
    return None, lap_db, peldak


# --- (c) SECE homonim alsor ---
def b81_sorok():
    """A B81 (`adat/sece_homonim_alsor.tsv`) sorai közvetlenül a TSV-ből:
    (gorog_strong, heber_strong, b15_entry_id) hármasok."""
    sorok = tsv_sorok(os.path.join(ADAT, 'sece_homonim_alsor.tsv'))
    fej = sorok[0]
    ig, ih, ie = fej.index('gorog_strong'), fej.index('heber_strong'), fej.index('b15_entry_id')
    return [(s[ig], s[ih], s[ie]) for s in sorok[1:]]


def vart_glossza(heber_strong, entry_id):
    """A várt magyar glossza a `glosszak_heber_hu.tsv`-ből (strong + entry_id egyezés, nem üres
    glossza_hu); hiány vagy többértelműség esetén None."""
    sorok = tsv_sorok(os.path.join(ADAT, 'glosszak_heber_hu.tsv'))
    fej = sorok[0]
    i_strong, i_entry, i_hu = fej.index('strong'), fej.index('entry_id'), fej.index('glossza_hu')
    illeszkedo = [s[i_hu] for s in sorok[1:]
                  if s[i_strong] == heber_strong and s[i_entry] == entry_id and s[i_hu]]
    return illeszkedo[0] if len(illeszkedo) == 1 else None


def glossza_cellabol(strong_cella, glossza_cella, heber_strong):
    """A lapsor 3. (strong) és 4. (glossza) cellájából a heber_strong-hoz tartozó glossza.
    Egy-strongos cellánál a 4. cella maga; több strongnál a 4. cella ' / ' szerinti darabjai
    közül a `H####: glossza` alakú, a heber_strong-hoz tartozó. Kiolvashatatlan: RuntimeError."""
    if strong_cella == heber_strong:
        return glossza_cella
    for darab in glossza_cella.split(' / '):
        m = re.match(r'^(H\d{4}[A-Z]?):\s*(.+)$', darab.strip())
        if m and m.group(1) == heber_strong:
            return m.group(2).strip()
    raise RuntimeError('A lapsor %s glosszája nem olvasható ki a %s cellákból: strong=%r; glossza=%r'
                       % (heber_strong, 'strong/glossza', strong_cella, glossza_cella))


def lap_par_latott(gorog_strong, heber_strong):
    """A négy előnézeten a `**G#### —` blokkban látott glosszák: [(lap_azon, glossza), ...].
    A blokk G-száma == gorog_strong; a `|`-kezdetű táblasor 3. cellája tartalmazza a heber_strong-ot."""
    utak = lap_utak()
    if utak is None:
        return None
    talalat = []
    rx_strong = re.compile(re.escape(heber_strong) + r'(?![0-9A-Za-z])')
    for ut in utak:
        azon = os.path.basename(ut).split('_TUDOMANYOS.md')[0]
        with open(ut, 'r', encoding='utf-8', newline='\n') as f:
            sorok = f.read().splitlines()
        aktiv = False
        for sor in sorok:
            m = re.match(r'^\*\*(G\d{4})\s+[—–-]', sor)
            if m:
                aktiv = m.group(1) == gorog_strong
                continue
            if aktiv and sor.startswith('|'):
                cellak = [c.strip() for c in sor.strip().strip('|').split('|')]
                if len(cellak) >= 4 and rx_strong.search(cellak[2]):
                    talalat.append((azon, glossza_cellabol(cellak[2], cellak[3], heber_strong)))
    return talalat


def szamol_sece_homonim_g1311_h2254():
    """A bizonyított G1311–H2254 pár entry_id-ját (B81) és a 4 külső előnézet kimenetét méri."""
    entry_id = next((e for g, h, e in b81_sorok() if (g, h) == ('G1311', 'H2254')), None)
    vart = vart_glossza('H2254', 'H2254B')
    # A forrásból igazolt szabály: G1311|H2254 → H2254B. Ennek hiánya egy adatoldali hiba.
    tabla_db = int(entry_id != 'H2254B' or not vart)
    talalatok = lap_par_latott('G1311', 'H2254')
    if talalatok is None:
        return tabla_db, None, ['G1311|H2254 → %s; várt=%s' % (entry_id, vart)]
    if not vart:
        raise RuntimeError('A G1311–H2254 → H2254B glosszasor hiányzik; a lap-hatás nem mérhető.')
    hamart = [t for t in talalatok if t[0] == 'HAMART-001']
    if len(hamart) != 1:
        raise RuntimeError('A friss HAMART-előnézetben a G1311–H2254 sornak pontosan egyszer kell állnia; '
                           'találat=%d' % len(hamart))
    if not talalatok:
        raise RuntimeError('A négy előnézet egyikében sem található G1311–H2254 sor; a lap-hatás nem mérhető.')
    peldak = ['%s G1311|H2254: várt=%s; lapon=%s' % (azon, vart, szoveg)
              for azon, szoveg in talalatok if szoveg != vart][:3]
    hibas = sum(1 for _, szoveg in talalatok if szoveg != vart)
    if not peldak:
        peldak.append('HAMART-001 G1311|H2254: H2254B → %s' % vart)
    return tabla_db, hibas, peldak


def szamol_sece_homonim_alsor():
    """A B81 öt forrásolt G–H párja: tábla (hiányzó/más entry_id, hiányzó glossza) és a lapok
    eltérő sorai. A B81 referencián kívüli sorait is méri a lapon."""
    b81 = b81_sorok()
    tabla_db = 0
    for g, h, e in SECE_ALSOR_REFERENCIA:
        sorok = [x for x in b81 if x[0] == g and x[1] == h]
        if not (len(sorok) == 1 and sorok[0][2] == e and vart_glossza(h, e)):
            tabla_db += 1
    kivul = [x for x in b81 if (x[0], x[1], x[2]) not in SECE_ALSOR_REFERENCIA]
    kozos = 'B81 referencián kívüli sor: %d' % len(kivul)
    if lap_utak() is None:
        return tabla_db, None, [kozos]
    lap_db, peldak, nincs_lapon = 0, [], 0
    hianyzo_referencia = []   # F241-KU6-KIS-s: a referencia párja egyik előnézeten sem áll → nem mérhető, nem hiba
    for g, h, e in b81:
        vart = vart_glossza(h, e)
        if not vart:
            raise RuntimeError('A B81 %s|%s → %s glosszasora hiányzik; a lap-hatás nem mérhető.' % (g, h, e))
        latott = lap_par_latott(g, h)
        if not latott:
            # A referencia öt párja ismerten a négy lapon áll; ha egyik előnézeten sem áll, a mérés nem áll meg
            # (F241-KU6-KIS-s): a pár név szerint a példák közé kerül, a lapszám a mért párokra szól. A többi B81-pár
            # a teljes SECE-adatra szól, a négy lapon jellemzően nem áll (F241-D20, sece_homonim kör): nem mérhető,
            # de nem hiba.
            if (g, h, e) in SECE_ALSOR_REFERENCIA:
                # a lapmérés nem teljes: valódi eltérés nélkül a lap_db None („nem mérhető"), nem 0 (hibátlannak
                # olvasható lenne); talált eltérés esetén a szám megmarad (lásd a visszatérésnél)
                hianyzo_referencia.append('%s|%s: a négy előnézet egyikén sem áll (nem mérhető)' % (g, h))
                continue
            nincs_lapon += 1
            continue
        for azon, szoveg in latott:
            if szoveg != vart:
                lap_db += 1
                peldak.append('%s %s|%s: várt=%s; lapon=%s' % (azon, g, h, vart, szoveg))
    # a valódi eltérés a „nem mérhető" jelölés előtt áll, hogy a peldak[:3] vágás ne szorítsa ki.
    # Az újraellenőrzés lelete (2026-12-21): a None csak akkor áll, ha a hiányos mérés valódi eltérést NEM talált;
    # ha talált, a talált szám nem veszhet el (alsó korlát), a nem teljességet a „nem mérhető" példa jelöli.
    return tabla_db, (None if (hianyzo_referencia and not lap_db) else lap_db), (
        ['%s; a négy lapon nem álló B81-pár: %d' % (kozos, nincs_lapon)] + peldak[:2] + hianyzo_referencia)


_GLOSSZA_SZO_RX = re.compile(r'[a-z]+')
_GLOSSZA_TOLTELEK = frozenset(('to', 'be', 'a', 'an', 'the', 'of', 'oneself', 's'))


def glossza_tovek(glossza):
    """Egy B15-glossza (`glossza_en`) változatai szótőként: a `/ : ; ,` szerint bontva, a zárójeles rész, a töltelékszó
    („to”, „the” …) nélkül; a 3 betűnél hosszabb szó végső e/y/d-je levágva (dry ~ dried, profane ~ profaning)."""
    ki = []
    for v in re.split(r'[/:;,]', re.sub(r'\[[^\]]*\]|\([^)]*\)', '', glossza.lower())):
        szavak = [w for w in _GLOSSZA_SZO_RX.findall(v) if w not in _GLOSSZA_TOLTELEK]
        if szavak:
            ki.append(tuple(w[:-1] if len(w) > 3 and w[-1] in 'eyd' else w for w in szavak))
    return ki


def glossza_illik(tovek, token_szavak):
    """Igaz, ha a glossza valamelyik változatának minden szótöve a token-glossza egy szavának eleje."""
    return any(all(any(t.startswith(sz) for t in token_szavak) for sz in v) for v in tovek)


def _lexema_fej(glossza):
    v = glossza_tovek(glossza.split(':')[0])
    return v[0] if v else ()


_HEBER_EKEZET_RX = re.compile('[֑-ֽ֯׀׃]')
_SECE_LEXEMA_KUSZOB = 0.75


def heber_lemma(lemma):
    """A héber lemma összevetési alakja: NFC, a kantillációs és a meteg-jel nélkül (a magánhangzó-pont marad)."""
    import unicodedata
    return _HEBER_EKEZET_RX.sub('', unicodedata.normalize('NFC', lemma or '')).strip()


def macula_szofaj(morf):
    """A Macula `morf` kódjából a szófaj-osztály: Np (tulajdonnév), különben az első betű (N, A, V, …)."""
    return 'Np' if (morf or '')[:2] == 'Np' else (morf or '')[:1]


# A TBESH morfológia-fejének megfelelője a Macula (OSHB) szófaj-betűjében (a `macula_szofaj` alakja: az első betű, a
# tulajdonnév Np): A melléknév, D határozószó, R elöljáró, C kötőszó (a feltételes אִם is: Macula C), P névmás,
# T partikula (a kérdőszó Ti, a vonatkozó אֲשֶׁר Tr, az indulatszó, a tagadás), N főnév, V ige. A név (N:…) Np.
# Ismeretlen fej: '' — ez soha nem egyezik és nem szűkít (`sece_homonim_szukites_oka`).
_TBESH_SZOFAJ = {'N': 'N', 'V': 'V', 'A': 'A', 'Adv': 'D', 'Prep': 'R', 'Conj': 'C', 'Cond': 'C', 'PerP': 'P',
                 'DemP': 'P', 'Intg': 'T', 'RelP': 'T', 'Intj': 'T', 'Neg': 'T', 'Part': 'T'}


def tbesh_szofaj(morph):
    """A TBESH morfológiájából (`H:Adv`, `A:N-M`, `N:N-M-T`, összetett `H:A / H:N-M` és `H:Prep+H:RelP`: az első elem)
    a Macula szófaj-betűje (`_TBESH_SZOFAJ`); a név (`N:N…`) Np; ismeretlen: ''."""
    fej = (morph or '').split(' / ')[0].split('+')[0].strip()
    if ':' not in fej:
        return ''
    nyelv, maradek = fej.split(':', 1)
    kod = maradek.split('-')[0]
    if nyelv == 'N' and kod == 'N':
        return 'Np'
    return _TBESH_SZOFAJ.get(kod, '')


def tbesh_alsorok(strongok):
    """A TBESH (`konkordancia/TBESH.txt`) alsorai a megadott héber Strong-számokra: {entry_id: (kapcsolat, lemma,
    szófaj-osztály, név-e)}. A szófaj-osztály a Macula betűje (`tbesh_szofaj`: H:N-M → N, H:A → A, H:Adv → D,
    H:Prep → R, H:V/A:V → V); név, ha a
    morfológia `N:`-nel kezdődik, vagy a kapcsolat „a Name of”/„a Part of” (névhez tartozó alsor)."""
    ki = {}
    with open(os.path.join(KONK, 'TBESH.txt'), 'r', encoding='utf-8-sig', newline='\n') as f:
        for sor in f:
            c = sor.rstrip('\n').split('\t')
            if len(c) < 7 or not re.match(r'^H\d{4}[A-Z]? =', c[1]):
                continue
            e, kapcs = c[1].split(' =', 1)
            if e[:5] not in strongok:
                continue
            kapcs, morph = kapcs.strip(), c[5]
            nev = morph.startswith('N:') or kapcs.startswith(('a Name of', 'a Part of'))
            osztaly = tbesh_szofaj(morph)
            ki[e] = (kapcs, heber_lemma(c[3]), osztaly, nev)
    return ki


def sece_homonim_szukites_oka(lexema, tb, jelolt, fo):
    """A jelölt (G, H, alsor) bizonyított álpozitív osztálya a token-lexémák alapján, vagy None (F241-D20, a K54-mérés
    után; ítéletek: `naplok/F241_sece_homonim_parok_itelet_2026-12-13.tsv`). `lexema`: {(lemma, szófaj): tokenszám}.
    (A) `lexema`: a jelölt alsor TBESH-lexémájára (lemma + szófaj) egy token sem mutat, a fő alsoréra legalább 75%.
    (B) `nev`: a jelölt név- vagy névrész-alsor, a fő nem az, és a fő TBESH-lexémájára (lemma + szófaj) a tokenek
    legalább 75%-a mutat (a fő istencím „in Hebrew of” kapcsolatú lehet, ezért a szófaj is kell: G1883|H5945)."""
    ossz = sum(lexema.values())
    if not ossz or jelolt not in tb or fo not in tb:
        return None
    _jk, j_lemma, j_szf, j_nev = tb[jelolt]
    _fk, f_lemma, f_szf, f_nev = tb[fo]
    if not f_szf or not f_lemma:
        return None  # ismeretlen szófajú vagy lemmájú fő: nem szűkít (a '' kulcs nem egyezhet)
    if j_szf and j_lemma and lexema.get((j_lemma, j_szf), 0) == 0 \
            and lexema.get((f_lemma, f_szf), 0) >= _SECE_LEXEMA_KUSZOB * ossz:
        return 'lexema'
    if j_nev and not f_nev and lexema.get((f_lemma, f_szf), 0) >= _SECE_LEXEMA_KUSZOB * ossz:
        return 'nev'
    return None


SECE_HOMONIM_SZUKITETT = []


def sece_homonim_jeloltek():
    """A SECE homonim-alsor jelöltjei a teljes adaton (DT-F241tmf (a)): (G, H) pár, ha (1) a SECE G-szócikkének héber
    listája tartalmazza a H valamelyik Macula-lemmáját (mássalhangzókra); (2) H-nak több B15-alsora van, és pontosan
    egy fő (`fo=igen`); (3) a teljes Macula G–H tokenjeinek glosszái közül egy NEM fő, más lexémájú alsor (a `:` előtti
    fej eltér a főétől: a fő lexéma alpontja nem homonim) glosszájára több token illik, mint a főére. A jelölt alsora a
    legtöbb tokenű ilyen alsor. [(G, H, alsor_entry_id, fo_entry_id, token_db, alsor_db, fo_db)]."""
    sys.path.insert(0, ESZKOZOK)
    import folt_szamlalo as FSZ
    import lxx_strong_javitas as LXJ
    sorok = tsv_sorok(os.path.join(ADAT, 'glosszak_heber_hu.tsv'))
    i = {k: n for n, k in enumerate(sorok[0])}
    alsor = {}
    for s in sorok[1:]:
        alsor.setdefault(s[i['strong']], []).append((s[i['entry_id']], s[i['glossza_en']], s[i['fo']] == 'igen'))
    tobb = {h for h, a in alsor.items() if len(a) > 1}
    token = {}
    lemma = {}
    lexema = {}
    for r, g, _jv in LXJ.macula_tokenek(KONK, LXJ.javitasok(GYOKER)):
        h = r.get('strong', '')
        if h not in tobb:
            continue
        lemma.setdefault(h, set()).add(FSZ.massalhangzo(r.get('lemma', '')))
        if g:
            szavak = tuple(_GLOSSZA_SZO_RX.findall(r.get('gloss', '').lower().replace('_', ' ')))
            c = token.setdefault((g, h), {})
            c[szavak] = c.get(szavak, 0) + 1
            lx = lexema.setdefault((g, h), {})
            k = (heber_lemma(r.get('lemma', '')), macula_szofaj(r.get('morf', '')))
            lx[k] = lx.get(k, 0) + 1
    tb = tbesh_alsorok(tobb)
    del SECE_HOMONIM_SZUKITETT[:]
    rx = re.compile(r'\sHebrew:\s(.*?)\sDerivation:')
    sece = {}
    for s in tsv_sorok(os.path.join(KONK, 'SECE_G_teljes.tsv'))[1:]:
        m = rx.search(' ' + s[2] + ' ') if len(s) > 2 and re.match(r'^G\d{4}$', s[0]) else None
        if m:
            sece[s[0]] = {FSZ.massalhangzo(e.strip()) for e in m.group(1).split(',')}
    ki = []
    for (g, h), c in sorted(token.items()):
        if not lemma.get(h, set()) & sece.get(g, set()):
            continue
        fo = [a for a in alsor[h] if a[2]]
        if len(fo) != 1:
            continue
        fo = fo[0]

        def db(glossza):
            tv = glossza_tovek(glossza)
            return sum(n for szavak, n in c.items() if glossza_illik(tv, szavak))
        fo_db = db(fo[1])
        mas = [(db(gl), e) for e, gl, f in alsor[h] if not f and _lexema_fej(gl) != _lexema_fej(fo[1])]
        mas = sorted((m for m in mas if m[0] > fo_db), key=lambda m: (-m[0], m[1]))
        if mas:
            oka = sece_homonim_szukites_oka(lexema.get((g, h), {}), tb, mas[0][1], fo[0])
            if oka:
                SECE_HOMONIM_SZUKITETT.append((g, h, mas[0][1], oka))
                continue
            ki.append((g, h, mas[0][1], fo[0], sum(c.values()), mas[0][0], fo_db))
    return ki


def szamol_sece_homonim():
    """SECE homonim-alsor (DT-F241tmf (b)): hiba = jelölt (`sece_homonim_jeloltek`) − a B81-ben feloldott (G, H) pár
    − az ítélettábla (`adat/sece_homonim_itelet.tsv`, SEMA 2.97, kulcs G + H + a jelölt alsora) `nem_hiba` sora; a
    `nem_eldontheto` nem hiba és nem nulla: név szerint a nyitott sorban. A lapmutató nincs (a B81-es párok lapmérése
    a `sece_homonim_alsor` ok)."""
    feloldott = {(g, h) for g, h, _e in b81_sorok()}
    itelet = itelet_tabla('sece_homonim_itelet.tsv', 'sece_homonim_itelet_ertelmez')
    hiba, nyitott = [], []
    jeloltek = sece_homonim_jeloltek()
    for g, h, e, fo, n, n_alsor, n_fo in jeloltek:
        if (g, h) in feloldott:
            continue
        nev = '%s|%s→%s (fő %s; token %d, alsor %d, fő %d)' % (g, h, e, fo, n, n_alsor, n_fo)
        t = (itelet.get((g, h, e)) or ('',))[0]
        if t == 'nem_hiba':
            continue
        (nyitott if t == 'nem_eldontheto' else hiba).append(nev)
    NYITOTT[OK_SECE_HOMONIM] = nyitott
    return len(hiba), None, ['jelöltek=%d; B81-ben feloldott=%d; nyitott=%d; szűkítve (lexema/nev)=%d' % (
        len(jeloltek), sum(1 for j in jeloltek if (j[0], j[1]) in feloldott), len(nyitott),
        len(SECE_HOMONIM_SZUKITETT))] + hiba[:2]


# --- Gondolatjeles tartalék, nem jelentés (DT-F241tmk) ---
# A számláló a generátor szabályától függetlenül, a kimenet alakjából dönt: a hiba a glossza, amely (1) a forrásban
# zárójel vagy szögletes zárójel belsejében áll, (2) kiegyensúlyozatlan zárójelű, (3) nyelvtani alakot ír le (törzsnév,
# „alakja”, passzív/aktív/szenvedő, igealak-név), vagy (4) nem magyar idegen szó („en honnête”-féle: ékezetes
# nem magyar betű), vagy (5) a K47 nem-jelentés szólistájának eleme.
_GJ_TORZS = re.compile(r"(?i)\b(?:qal|niph\W?al|pi\W?el|pu\W?al|hiph\W?il|hoph\W?al|hithpa\W?el|hithpo\W?el|po\W?el|"
                       r"pe\W?al|pa\W?el|aph\W?el|haph\W?el|pilpel|polel)\b")
_GJ_NYELVTANI = re.compile(r"(?i)\balakja\b|\bpassz[ií]v|\baktív\b|\bszenved[őo]\b|\b(?:perfectum|imperfectum|participium|"
                           r"infinitivus|imperativus|jussivus|cohortativus|consecutivummal|suffixummal)\b")
_GJ_IDEGEN = re.compile(r"[àâçèêëîïôùûœæ]")
_GJ_SZOLISTA = frozenset(('csak', 'olv', 'így', 'stb', 'vö', 'l', 'legvalószínűbben'))
# Szerkezeti osztályok, a generátor `jo()`-jától függetlenül (F241-D20, H1931|7, H2015|22): igehely + legfeljebb 3 szó a
# „ — ” előtt (az igehely fordítása, nem a szakasz meghatározása); minden szó a zárt igenem-szókincsből való (igenem-
# jellemzés); kötőszóval nyíló jelölt (mondatfolytatás); „… vö/l/olv” végű jelölt (utaló csonk).
_GJ_IGEHELY_ELOTT = re.compile(r'\d+:\d+[a-c]?,?(?:\s+[^\W\d_]+){1,3}\s+—\s+(?:(?:\d+\.?|[a-z]\.)\s+)*$')
_GJ_IGENEM_SZO = frozenset(('visszaható', 'átható', 'átmenő', 'tárgyas', 'tárgyatlan', 'műveltető', 'ható'))
_GJ_IGENEM_KOTO = frozenset(('nem', 'és', 'vagy', 'is', 'csak'))
_GJ_KOTOSZO_NYIT = frozenset(('de', 'és', 'vagy', 'mint', 'így'))
_GJ_UTALO_VEG = re.compile(r'\s(?:vö|l|olv)$')


def _zarojel_egyensulyban(g):
    """Igaz, ha a kerek és szögletes zárójelek párosan, nyitó-záró sorrendben állnak."""
    for ny, z in (('(', ')'), ('[', ']')):
        mely = 0
        for c in g:
            mely += (c == ny) - (c == z)
            if mely < 0:
                return False
        if mely:
            return False
    return True


def gondolatjel_nem_jelentes_oka(hu, gl):
    """A tartalék-glossza hibaoka (rövid szöveg) vagy None, ha jelentésnek elfogadható."""
    if not gl:
        return None
    # minden előfordulás számít: a „hozzátesz” első találata a zárójeles „(… hozzáteszi …)” szóban állhat, a glossza
    # pedig a gondolatjel utáni, zárójelen kívüli helyről jön (H3254/3; F241-D20, pontcim-kör)
    # szóhatárral: a „hozzáteszi” részszava nem fedi el a csak zárójelben álló „hozzátesz” glosszát (külső bírálat 11.)
    helyek = [m.start() for m in re.finditer(r'(?<!\w)' + re.escape(gl) + r'(?!\w)', hu)]
    if helyek:
        sys.path.insert(0, ESZKOZOK)
        from lapgen.bemenet.kartya import _zarojelben_van  # egy szabály, egy hely: ugyanaz, mint a generátor kapuja
        if all(_zarojelben_van(hu, hol) for hol in helyek):
            return 'zarojelben'
    if not _zarojel_egyensulyban(gl):          # a lezárt pár („néz (szó szerint)”) nem hiba, csak a páratlan (külső bírálat 11.)
        return 'zarojel_egyensuly'
    if _GJ_TORZS.search(gl) or _GJ_NYELVTANI.search(gl):
        return 'nyelvtani_alak'
    if _GJ_IDEGEN.search(gl.lower()):
        return 'idegen_szo'
    if gl.lower().strip(' .') in _GJ_SZOLISTA:
        return 'nem_jelentes_szo'
    szavak = re.findall(r'[^\W\d_]+', gl.lower())
    if szavak and any(w in _GJ_IGENEM_SZO for w in szavak) and all(w in _GJ_IGENEM_SZO or w in _GJ_IGENEM_KOTO for w in szavak):
        return 'igenem_jellemzes'
    if szavak and szavak[0] in _GJ_KOTOSZO_NYIT:
        return 'kotoszoval_nyilik'
    if _GJ_UTALO_VEG.search(gl.lower().strip(' .')):
        return 'utalo_veg'
    if any(_GJ_IGEHELY_ELOTT.search(hu[:hol]) for hol in helyek):
        return 'igehely_fordites'
    return None


def szamol_gondolatjel_nem_jelentes():
    """A BDB-szakasz tartalék-glosszái közül a gondolatjeles ág (`kartya.gondolatjel_utani_glossza`) kimenete, amely a
    `gondolatjel_nem_jelentes_oka` szerint nem jelentés. Hatókör: a teljes BDB-szakasztábla (illeszkedik és szakasz kategória, nem cím/fej,
    nincs kézi címke), a `bdb_olvasoi_glossza` üres, a gondolatjeles ág nem üres. A tábla db a hibák száma; a példák az
    első hibák (strong|sorszam: glossza [ok])."""
    sys.path.insert(0, ESZKOZOK)
    from lapgen.bemenet import kartya, kartya_lap
    import szotari_glossza
    cimke = {(s[1], s[3]) for s in tsv_sorok(os.path.join(ADAT, 'szotar_szakasz_cimke.tsv'))[1:]
             if len(s) > 3 and s[0] == 'BDB'}
    sorok = tsv_sorok(os.path.join(ADAT, 'bdb_szakasz_hu.tsv'))
    i = {k: n for n, k in enumerate(sorok[0])}
    hibak = []
    for s in sorok[1:]:
        if len(s) <= i['szoveg_hu'] or s[i['kategoria']] not in ('illeszkedik', 'szakasz') or not s[i['szoveg_hu']].strip():
            continue
        ut = s[i['utvonal']]
        if ut.startswith(('cim', 'fej')) or (s[i['strong']], ut) in cimke:
            continue
        hu = s[i['szoveg_hu']]
        if szotari_glossza.bdb_olvasoi_glossza(s[i['jel']], None, hu):
            continue
        gl = kartya.gondolatjel_utani_glossza(hu)
        ok = gondolatjel_nem_jelentes_oka(hu, gl)
        if not ok:
            # az igenem-jellemzés a lánc másik tartalék-ágán (alaklista) is a lapra juthat: a sor végső glosszája is mérve (a
            # független ellenőr lelete: H2891|15, H7503|12); a szókészlet a számláló sajátja, nem a generátoré
            gl = kartya_lap._szakasz_glossza(s[i['jel']], None, hu, False, (s[i['bdb_id']], ut))
            szavak = re.findall(r'[^\W\d_]+', (gl or '').lower())
            if szavak and any(w in _GJ_IGENEM_SZO for w in szavak) and all(w in _GJ_IGENEM_SZO or w in _GJ_IGENEM_KOTO for w in szavak):
                ok = 'igenem_jellemzes_a_lapon'
        if ok:
            hibak.append('%s|%s: %s [%s]' % (s[i['strong']], s[i['sorszam']], gl, ok))
    return len(hibak), None, hibak[:3]


# --- GK27-HIANY-ELFEDES: a szerzői jóváhagyás bemeneteinek útvonalai a munkafán ---
def szamol_gk27_hiany_elfedes():
    """GK27-HIANY-ELFEDES: a kiadott motívumok (`adat/kiadasok.tsv`, minden különböző `id`) jóváhagyási bemeneteinek
    (`lapgen.bemenet.jovahagyas.hianyzo_utvonalak`) a munkafán nem álló útvonalai. A tábla db a hiányzó útvonalak
    összesen; lapmutató nincs. Egy hiányzó útvonal mellett a lenyomat mindkét oldala üres lenne, és a bemenet csendben
    kiesne a jóváhagyás tárgyából."""
    sys.path.insert(0, ESZKOZOK)
    from lapgen import bemenet
    from lapgen.bemenet import jovahagyas
    from lapgen.szoveg import MotivumId
    sorok = tsv_sorok(os.path.join(ADAT, 'kiadasok.tsv'))
    i_id = sorok[0].index('id')
    azonok = []
    for s in sorok[1:]:
        if len(s) > i_id and s[i_id] and s[i_id] not in azonok:
            azonok.append(s[i_id])
    b = bemenet.Bemenet(GYOKER)
    tabla_db = 0
    peldak = []
    for azon in azonok:
        for b_id, utvonal in jovahagyas.hianyzo_utvonalak(b, MotivumId(azon)):
            tabla_db += 1
            if len(peldak) < 3:
                peldak.append('%s %s %s' % (azon, b_id, utvonal))
    return tabla_db, None, peldak


# F241 HU-ILLESZT-SZEMELYJEL: a magyar alaklista személyjele („1. egyes szám”) szakaszjelnek vett, ezért a szöveg elcsúszott
_SZEMELYJEL_HU = re.compile(r'^[123]\.? (?:(?:hímnemű|nőnemű|közös nemű) )?(?:egyes|többes|kettes) szám')
_EN_NYELVTAN = re.compile(r'^(?:[123]\s?)?(?:with an? |in |before |construct )?'
                          r'(?:(?:masculine|feminine|common|singular|plural|dual)\b|plur\.)', re.I)
_HEBER_SZO = re.compile(r'[\u05D0-\u05EA][\u0590-\u05FF]*')


def szamol_hu_illeszt_szemelyjel(hu_ut=None):
    """HU-ILLESZT-SZEMELYJEL: a `bdb_szakasz_hu.tsv` azon sorai, amelyek `szoveg_hu`-ja nyelvtani személyjellel
    („1. egyes szám”, „3. hímnemű többes szám”: `^[123]\\.? ((hímnemű|nőnemű|közös nemű) )?(egyes|többes|kettes) szám`) kezdődik,
    holott a forrássor (`bdb_szakaszok.tsv`, kulcs: strong + sorszam, a `szoveg` címkék nélkül) nem nyelvtani szóval nyit
    (`_EN_NYELVTAN`), vagy a magyar minta utáni első héber szó mássalhangzó-váza eltér a forrás első 60 karakterének első
    héber szavától: a magyar szöveg ilyenkor egy másik szakasz alaklistájából való. Nem hiba, ha a forrás is nyelvtani szóval
    nyit (a kétes öt, H0430, H1730, H4908, H6106, H7970: a szakasz valóban személyjellel kezdődik). A H5927/50 a héber szó
    eltérése miatt hiba. `hu_ut`: másik tábla (a javítás előtti állapot méréséhez); alap: `adat/bdb_szakasz_hu.tsv`.
    Visszatérés: (hibaszám, None, példák legfeljebb 3, „Strong|sorszam: ok” alakban)."""
    def tabla(ut):
        sorok = tsv_sorok(ut)  # a `#` sorok kimaradnak; a bdb_szakaszok.tsv 3. sora (fejléc) az első adat
        fej = sorok[0]
        return [dict(zip(fej, s)) for s in sorok[1:]]

    def mag(w):
        return re.sub(r'[^\u05D0-\u05EA]', '', w)

    import unicodedata
    def nfd(z):  # csak a héber prezentációs alakok bontása (U+FB2A שׁ → ש + pont); a magyar ékezet marad
        return re.sub('[\uFB1D-\uFB4F]', lambda m: unicodedata.normalize('NFD', m.group(0)), z)
    hu = tabla(hu_ut or os.path.join(ADAT, 'bdb_szakasz_hu.tsv'))
    forras = {(r['strong'], r['sorszam']): r for r in tabla(os.path.join(ADAT, 'bdb_szakaszok.tsv'))}
    hibak = []
    for r in hu:
        szoveg_hu = nfd(r.get('szoveg_hu', ''))
        m = _SZEMELYJEL_HU.match(szoveg_hu)
        if not m:
            continue
        en = nfd(re.sub(r'<[^>]+>', '', forras.get((r['strong'], r['sorszam']), {}).get('szoveg', ''))).strip()
        if not _EN_NYELVTAN.match(en):
            hibak.append('%s|%s: a forrás nem nyelvtani szóval nyit' % (r['strong'], r['sorszam']))
            continue
        h_hu = _HEBER_SZO.match(szoveg_hu[m.end():].lstrip(' ú:'))
        h_en = _HEBER_SZO.search(en[:60])
        if h_hu and h_en and mag(h_hu.group(0)) != mag(h_en.group(0)):
            hibak.append('%s|%s: héber szó eltér' % (r['strong'], r['sorszam']))
    return len(hibak), None, hibak[:3]


# F241 HEBER-SORREND-MAGYAR-ATRENDEZ: az ok számlálója a `beagyazott` csoportot külön sorban írja ki (nem hibaszám)
CSOPORT_SOROK = {}
OK_HEBER_SORREND_MAGYAR_ATRENDEZ = 'heber_sorrend_magyar_atrendez'


def _sorrend_lefedett(eredeti, kimenet, nyom, forras, javitott):
    """Minden konkrét rövid futamot hosszabb, valóban alkalmazott pár rendezett-e?

    A nyom a közös megjelenítő eredeti és végső tartományait adja. A zárójelet,
    gerest, kritikai pontot (U+05C4/U+05C5) és írásjeleket elhagyva a teljes hosszabb héber tokeneket egyedileg
    követjük a célba; a rövid pár által előírt sorrendjüknek ott is teljesülnie kell.
    Kétértelmű/ismételt tokennél nincs felmentés. Másutt álló célalak nem tanú.
    """
    import unicodedata

    def nfd(s):
        return unicodedata.normalize('NFD', s)

    def szo(s):
        return re.sub(r'[^\u0591-\u05bd\u05bf\u05c1-\u05c2\u05c7\u05d0-\u05ea]', '', s)

    def tokenek(s):
        return [(m.start(), m.end(), szo(m.group())) for m in re.finditer(r'\S+', s) if szo(m.group())]

    f, j = nfd(forras), nfd(javitott)
    ft, jt = tokenek(f), tokenek(j)
    fw, jw = [t[2] for t in ft], [t[2] for t in jt]
    if not fw or len(set(fw)) != len(fw) or sorted(fw) != sorted(jw):
        return False
    eredeti_nfd = nfd(eredeti)
    esemenyek = []
    for b, e, regi, uj, kb, ke in nyom:
        regi, uj = nfd(regi), nfd(uj)
        if len(regi) <= len(f) or nfd(kimenet[kb:ke]) != uj:
            continue
        kezdet = len(nfd(eredeti[:b]))
        esemenyek.append((kezdet, kezdet + len(regi), tokenek(regi), tokenek(uj)))

    kezdet = eredeti_nfd.find(f)
    if kezdet < 0:
        return False
    while kezdet >= 0:
        lefedett = False
        for b, e, bemenet, cel in esemenyek:
            if not (b <= kezdet and kezdet + len(f) <= e):
                continue
            forras_szavak, cel_szavak = [t[2] for t in bemenet], [t[2] for t in cel]
            cel_indexek = {}
            for fb, fe, w in ft:
                szulok = [teljes for tb, te, teljes in bemenet
                          if tb <= kezdet - b + fb and kezdet - b + fe <= te]
                if len(szulok) != 1:
                    break
                teljes = szulok[0]
                if forras_szavak.count(teljes) != 1 or cel_szavak.count(teljes) != 1:
                    break
                cel_indexek[w] = cel_szavak.index(teljes)
            else:
                indexek = [cel_indexek[w] for w in jw]
                if indexek == list(range(indexek[0], indexek[0] + len(indexek))):
                    lefedett = True
                    break
        if not lefedett:
            return False
        kezdet = eredeti_nfd.find(f, kezdet + 1)
    return True


def szamol_heber_sorrend_magyar_atrendez(hu_ut=None, jav_ut=None):
    """HEBER-SORREND-MAGYAR-ATRENDEZ: az `adat/bdb_forras_javitas.tsv` `hiba=heber_sorrend`, `allapot=javitva` soraiban
    a javított héber futam a magyar szövegben. Strongonként a `bdb_szakasz_hu.tsv` `szoveg_hu`-i szóközzel összefűzve,
    erre a megjelenítés közös cseréje (`bdb_rovidites._sorrend_csere(szoveg, strong, sorrend_javitasok())`, Strongonként
    egyszer). NFD-összevetéssel: ha a javított alak áll és a forrásé nem, rendben. Különben két csoport:
    A rövid pár pontos célalakjának hiánya nem hiba, ha minden konkrét bemeneti futamát egy hosszabb, ténylegesen
    alkalmazott pár rendezi, és ugyanazon kimeneti tartományban a teljes héber tokenek az előírt sorrendben állnak
    (annotált alak; `_sorrend_lefedett`). Másutt álló cél vagy puszta szóhalmaz nem elég. Különben:
    (a) `beagyazott`: a forrás alakja áll a csere után is (héber betűvel határos futam, a csere szándékosan kihagyja):
    szándékos, NEM hibaszám (külön sorban kiírva); (b) `atrendezett`: egyik alak sem áll (a fordítás átrendezte vagy
    szétírta a futamot): ez a hibaszám. `hu_ut`, `jav_ut`: másik tábla (méréshez); alap: `adat/bdb_szakasz_hu.tsv`,
    `adat/bdb_forras_javitas.tsv`. Visszatérés: (atrendezett szám, None, példák legfeljebb 3, „Strong|sorszam: forrás_alak”)."""
    import collections
    import unicodedata
    import bdb_rovidites

    def nfd(z):
        return unicodedata.normalize('NFD', z)

    def tabla(ut):
        sorok = tsv_sorok(ut)  # a `#` sorok kimaradnak; az első megmaradt sor a fejléc
        fej = sorok[0]
        return [dict(zip(fej, s)) for s in sorok[1:]]

    jav = [r for r in tabla(jav_ut or os.path.join(ADAT, 'bdb_forras_javitas.tsv'))
           if r.get('hiba') == 'heber_sorrend' and r.get('allapot') == 'javitva']
    # A B78 (`adat/szotar_hu_javitas.tsv`) cseréi a lapgen módján, a sorrendcsere előtt (F241: a kézi javítósor, DT445)
    sys.path.insert(0, ESZKOZOK)
    import folt_szamlalo as FSZ
    b78_ut = os.path.join(ADAT, 'szotar_hu_javitas.tsv')
    b78 = FSZ.b78(GYOKER) if hu_ut is None and os.path.isfile(b78_ut) else {}
    # a B78 kézi sora ennek az oknak a tételével (DT445): a javítósor célalakja a magyar futamra nem illik (a fordítás
    # magyar szót tett a futamba, vagy a célalak írásjele csonka), a helyes magyar alakot a kézi sor adja: név szerint kezelt
    # (csak az a javítósor, amelynek minden héber szava a kézi sor hibás alakjában áll; a szakasz többi futama nem)
    def heber_szavak(z):
        return {w for w in (re.sub(r'[^\u05d0-\u05ea]', '', x) for x in z.split()) if w}

    kezi = collections.defaultdict(list)
    for r in (tabla(b78_ut) if b78 else []):
        if r.get('szotar') == 'BDB' and r.get('tetel') == 'HEBER-SORREND-MAGYAR-ATRENDEZ':
            kezi[(r['strong'], r['kulcs'])].append(heber_szavak(r['hibas_alak']))

    def kezi_e(r):
        f = heber_szavak(r['forras_alak'])
        return bool(f) and any(f <= h for h in kezi.get((r['strong'], r.get('sorszam', '')), ()))
    hu = collections.defaultdict(str)
    for r in tabla(hu_ut or os.path.join(ADAT, 'bdb_szakasz_hu.tsv')):
        hu[r['strong']] += ' ' + FSZ.javit(b78, ('BDB', r['strong'], r.get('sorszam', '')), r['szoveg_hu'])
    parok = bdb_rovidites.sorrend_javitasok(jav_ut)  # jav_ut=None: a közös gyorsítótár (valódi tábla)

    def c1(z):
        # a C1-vezérlő a javítópárban digitalizálási maradvány, a megjelenítő a magyar szövegbe nem írja ki; a „ׅ”
        # (U+05C5) a záró zárójel hibás kódolása, a B78 (F0.81) a szövegben „)”-re javítja (`bdb_rovidites._sorrend_keres`)
        return bdb_rovidites._C1_JEL.sub('', z).replace('\u05c5', ')')

    def zj(z):
        # hosszmegtartó változat a lefedés-vizsgálathoz (a nyom pozíciói érvényesek maradnak)
        return z.replace('\u05c5', ')')

    def beagyazott_e(a, f, j):
        """A forrás alakjának minden előfordulása szándékos kihagyás-e: héber betűvel határos (a csere szabálya), vagy
        a javított alak egy előfordulását átfedi (pl. H3588/8 „גַּם כִּי גַּם”). Különben (pl. két átfedő pár láncából keletkezett futam,
        H5769/14) a csere elmaradt: hiba."""
        jo = [(m, m + len(j)) for m in range(len(a)) if a.startswith(j, m)]
        k = a.find(f)
        while k >= 0:
            e = k + len(f)
            hatar = (k and bdb_rovidites._heber_jel(a[k - 1])) or (e < len(a) and bdb_rovidites._heber_jel(a[e]))
            if not hatar and not any(x < e and k < y for x, y in jo):
                return False
            k = a.find(f, k + 1)
        return True

    csere, nyomok = {}, {}
    atrendezett = []
    beagyazott = 0
    for r in jav:
        h = hu.get(r['strong'], '')
        if not h or kezi_e(r):
            continue
        if r['strong'] not in csere:
            nyomok[r['strong']] = []
            csere[r['strong']] = bdb_rovidites._sorrend_csere(h, r['strong'], parok, nyomok[r['strong']])
        a = c1(nfd(csere[r['strong']]))
        f, j = c1(nfd(r['forras_alak'])), c1(nfd(r['javitott_alak']))
        if j in a and f not in a:
            continue
        if f not in a and _sorrend_lefedett(
                zj(h), zj(csere[r['strong']]), [(b, e, zj(rg), zj(u), kb, ke) for b, e, rg, u, kb, ke in nyomok[r['strong']]],
                zj(r['forras_alak']), zj(r['javitott_alak'])):
            continue
        if f in a and beagyazott_e(a, f, j):
            beagyazott += 1
        else:
            atrendezett.append('%s|%s: %s' % (r['strong'], r['sorszam'], r['forras_alak']))
    CSOPORT_SOROK[OK_HEBER_SORREND_MAGYAR_ATRENDEZ] = ['beagyazott (szándékos, nem hibaszám): %d' % beagyazott]
    return len(atrendezett), None, atrendezett[:3]


# --- S9-USZ-EGYELEMU: a 9. blokk újszövetségi bevezetőjének egyelemű (n == 1) ága ---
S9_USZ_AGAK = ('szopar', 'tematikus', 'szo_nelkul')
S9_USZ_HATASTORTENET = os.path.join('eszkozok', 'lapgen', 'megjelenites', 'md', 'hatastortenet.py')


def szamol_s9_usz_egyelemu(gyoker=None):
    """S9-USZ-EGYELEMU (DT-F241usz): a három újszövetségi bevezető-ág (szópáros, tematikus, szó nélküli) egyetlen görög
    szócsaládnál („a vizsgált görög szócsaládok száma 1; közülük 1 esetében …”) többes számú záró mondatot adott.
    A tábla db a hiány összesen (0–6): (a) az `adat/lapgen_sablonok.tsv`-ben hiányzó `s9.usz.bevezeto.<ág>.egy` és
    `.egy.elter` sorok száma (3 ág x 2 sor), PLUSZ (b) minden olyan ág, amelynek mindkét sablonsora megvan, de a
    `hatastortenet.py` kódsoraiban (a `#` megjegyzés nélkül) nem áll mindkét kulcs, `'s9.usz.bevezeto.<ág>.egy'` és
    `'s9.usz.bevezeto.<ág>.egy.elter'` (halott sor: a generátor tovább a többes számú ágat hívja). Ez szövegkeresés,
    nem hívásgráf: az elérhetetlen kódban álló kulcsot nem különbözteti meg (a viselkedést a `teszt_s9_hatastortenet`
    és a `teszt_f280_g1` egyelemű esete méri). A hiányzó sablonsor miatt a forráshívás külön nem számít, így a mért érték a
    main-on 6, az ágon 0. A lapmutató a `szócsaládok száma 1;` mondatok darabja a generált lapokon
    (`--lap-kimenet`; nélküle None). A `gyoker` a mérendő munkafa gyökere (alap: a repó)."""
    gyoker = gyoker or GYOKER
    kulcsok = set()
    for s in tsv_sorok(os.path.join(gyoker, 'adat', 'lapgen_sablonok.tsv')):
        if s and not s[0].startswith('#'):
            kulcsok.add(s[0])
    hianyzo = []
    for ag in S9_USZ_AGAK:
        for suf in ('.egy', '.egy.elter'):
            kulcs = 's9.usz.bevezeto.%s%s' % (ag, suf)
            if kulcs not in kulcsok:
                hianyzo.append(kulcs)
    with open(os.path.join(gyoker, S9_USZ_HATASTORTENET), 'r', encoding='utf-8', newline='\n') as f:
        forras = '\n'.join(sor.split('#', 1)[0] for sor in f.read().split('\n'))
    for ag in S9_USZ_AGAK:
        sor_van = all('s9.usz.bevezeto.%s%s' % (ag, suf) in kulcsok for suf in ('.egy', '.egy.elter'))
        if sor_van and not all("'s9.usz.bevezeto.%s%s'" % (ag, suf) in forras for suf in ('.egy', '.egy.elter')):
            hianyzo.append('hatastortenet.py: %s .egy hívás' % ag)
    lap_db, _ = szamlalo_lapokon(('szócsaládok száma 1;', 'szócsaládok száma 1 '))
    return len(hianyzo), lap_db, hianyzo[:3]


def szamol_bdb_glossza_elso_alany():
    """BDB-GLOSSZA-ELSO-ALANY (F241-D20, DT1211): a lap BDB-összegzésének (`pontcim_mero.lapi_szamol`, a lap saját bemenete
    és hívása) azon egységei, amelyek glosszája a felsorolás első „-ról/-ről” használati alanyával zárul (a forrásban utána újabb
    „-ról/-ről” tag áll: `kartya_lap._rol_felsorolas_le` felismerése). A felismerés a szabály maga; a generátor fő ági őre
    (`_rol_fo_ag_vagas`) a tartalomvesztő vágást nem engedi, ezek a sorok nyitottak maradnak (név szerint)."""
    sys.path.insert(0, ESZKOZOK)
    import pontcim_mero
    from lapgen.bemenet import kartya_lap
    ki, _hibas = pontcim_mero.lapi_szamol(nezetek=('osszegzes',))
    hibak = sorted('%s: %s' % (k[0], v[1]) for k, v in ki.items()
                   if k[1] == 'osszegzes' and v[1] and kartya_lap._rol_felsorolas_le(v[1], v[2]) != v[1])
    return len(hibak), None, hibak[:3]


def szamol_bdb_maqqef_alef(gyoker=None):
    """BDB-MAQQEF-ALEF (F241-KI16-B0-10): a DictBDB.json a maqqéfet (U+05BE) egyes helyeken pont nélküli „א”-ra cseréli
    („עַלאשֵׁם” = „עַל־שֵׁם”). Mért érték: a `bdb_szakaszok.tsv` `szoveg` oszlopára a MEGJELENÍTÉSI javítólánc
    (`bdb_rovidites.heber_sorrend_javit`, ahogy a lexikon-generátor hívja) UTÁN a pontosan pontozott עַל, אֶל, אֶת, אֵת, מַה,
    כָל (כׇל) után (a betűk között és után legfeljebb te'am; előtte héber betű is állhat) álló, pont nélküli „א” + héber
    mássalhangzó előfordulásainak száma. A pontozatlan előtag, a más pontozású szó (כָּלִאתִי, כָּֽלְאוּ, כִּיאוֺר) és a pontozott
    „א” nem számít. A main kódján 20 (a 17 + 3: „בְּכָלאגּוֺיִם”, „כֶּסֶףאֶ֗֗֗לאתּוֺךְ”, „ויבאואֶ֗֗֗לאתּוֺךְ”), a javítás
    után 0. A `gyoker` a mérendő munkafa gyökere (alap: a repó)."""
    gyoker = gyoker or GYOKER
    ta = '[\u0591-\u05af]*'
    betu = '[\u05d0-\u05ea\ufb1d-\ufb4f]'
    szavak = (('ע', '\u05b7', 'ל'), ('א', '\u05b6', 'ל'), ('א', '\u05b6\u05b5', 'ת'), ('מ', '\u05b7', 'ה'),
              ('כ', '\u05b8\u05c7', 'ל'))
    minta = re.compile('(?:%s)\u05d0(?=%s)' % (
        '|'.join(a + ta + '[' + v + ']' + ta + b + ta for a, v, b in szavak), betu))
    sys.path.insert(0, ESZKOZOK)
    import bdb_rovidites
    sorok = tsv_sorok(os.path.join(gyoker, 'adat', 'bdb_szakaszok.tsv'))
    fej = None
    db, peldak = 0, []
    for s in sorok:
        if fej is None:
            fej = s
            i_strong, i_szoveg, i_sor = fej.index('strong'), fej.index('szoveg'), fej.index('sorszam')
            continue
        if len(s) <= i_szoveg:
            continue
        szoveg = bdb_rovidites.heber_sorrend_javit(s[i_szoveg], s[i_strong])
        for m in minta.finditer(szoveg):
            db += 1
            peldak.append('%s sz%s %s' % (s[i_strong], s[i_sor], szoveg[max(0, m.start() - 3):m.end() + 4]))
    return db, None, peldak[:3]


# --- Fő futtatás ---
REGISZTER = {
    OK_SZOTARI_JEL: szamol_szotari_jel,
    OK_PONTCIM: szamol_pontcim,
    OK_PONTCIM_MARKER: szamol_pontcim_marker,
    OK_PONTCIM_LAP_JELOLT: szamol_pontcim_lap_jelolt,
    OK_GONDOLATJEL_NEM_JELENTES: szamol_gondolatjel_nem_jelentes,
    OK_SECE_HOMONIM: szamol_sece_homonim,
    OK_SECE_HOMONIM_G1311_H2254: szamol_sece_homonim_g1311_h2254,
    OK_SECE_HOMONIM_ALSOR: szamol_sece_homonim_alsor,
    OK_GK27_HIANY_ELFEDES: szamol_gk27_hiany_elfedes,
    OK_HU_ILLESZT_SZEMELYJEL: szamol_hu_illeszt_szemelyjel,
    OK_HEBER_SORREND_MAGYAR_ATRENDEZ: szamol_heber_sorrend_magyar_atrendez,
    OK_S9_USZ_EGYELEMU: szamol_s9_usz_egyelemu,
    OK_BDB_GLOSSZA_ELSO_ALANY: szamol_bdb_glossza_elso_alany,
    OK_BDB_MAQQEF_ALEF: szamol_bdb_maqqef_alef,
}


def futtat(ok_nev):
    """Egy ok számlálása; visszaadja az (ok_id, tabla_db, lap_db, peldak)
    4-est és a hibát (ha van)."""
    fv = REGISZTER[ok_nev]
    tabla_db, lap_db, peldak = fv()
    return ok_nev, tabla_db, lap_db, peldak


def sor_4col(ok_id, tabla_db, lap_db, peldak):
    """A 4 oszlopos kimeneti sor (`ok_id\\ttabla_db\\tlap_db\\tpelda`)."""
    pelda = '; '.join(peldak[:3])
    tabla = '' if tabla_db is None else str(tabla_db)
    lap = '' if lap_db is None else str(lap_db)
    return '%s\t%s\t%s\t%s' % (ok_id, tabla, lap, pelda)


def prov_sor(scope, forras, ts=None):
    """A proveniencia-sor (mindig kiíródik, ha a mérés lefutott)."""
    return 'scope=%s | forras=%s | ts=%s' % (scope, forras, ts or iras_ts())


def meresi_scope(ok_nev):
    """A számláló valódi területe; a laphatás-jelölt nem teljes adatleltár."""
    lap = _lap_scope()
    if ok_nev == OK_PONTCIM_LAP_JELOLT:
        return 'csak renderelt BDB-apparátuscím-jelölt; lapelőnézet=' + lap
    if ok_nev == OK_GK27_HIANY_ELFEDES:
        return 'a kiadott motívumok (adat/kiadasok.tsv) jóváhagyási útvonalai a munkafán'
    if ok_nev == OK_S9_USZ_EGYELEMU:
        return 'a 9. blokk újszövetségi bevezetőjének egyelemű ága: adat/lapgen_sablonok.tsv és hatastortenet.py' + ('; lapelőnézet=' + lap if LAP_KIMENET else '')
    return 'teljes adattábla' + ('; lapelőnézet=' + lap if LAP_KIMENET else '')


def ir_egy_ok(ok_nev, fajl=None):
    """Egy ok teljes kimenete a stdout-ra (vagy a megadott fájlba). A
    NotImplementedError NINCS elkapva: a szkript 1-es kilépési kóddal áll meg,
    és a folt-kapu „a számláló nem adott számot" hibát jelez — ez a helyes
    jelzés, ha egy ok mintája a fájlokból nem egyértelmű."""
    fv = REGISZTER[ok_nev]
    tabla_db, lap_db, peldak = fv()  # NotImplementedError szándékosan feljön
    out = sys.stdout if fajl is None else open(fajl, 'w', encoding='utf-8', newline='\n')
    try:
        out.write(sor_4col(ok_nev, tabla_db, lap_db, peldak) + '\n')
        scope = meresi_scope(ok_nev)
        out.write(prov_sor(scope, 'eszkozok/hibaok_szamlalo.py') + '\n')
        # A D20 mércéje az adattábla teljes okonkénti száma. A kizárólag
        # laphatás-jelölt számlálónál a lap_db kerül utolsó értékként; a két
        # mérték soha nem adódik össze.
        if ok_nev in NYITOTT:
            for t in NYITOTT[ok_nev]:
                out.write('nyitott: %s\n' % t)
            out.write('%s nyitott: %d\n' % (ok_nev, len(NYITOTT[ok_nev])))
        for t in CSOPORT_SOROK.get(ok_nev, ()):
            out.write(t + '\n')
        vegso = tabla_db if tabla_db is not None else lap_db
        if vegso is not None:
            out.write('%d\n' % vegso)
    finally:
        if fajl is not None:
            out.close()


def ir_osszes(fajl):
    """Minden ok kimenete egy TSV fájlba. A fejléc után soronként:
    ok_id\ttabla_db\tlap_db\tpelda\tproveniencia\tmegjegyzes. A
    NotImplementedError-t per-ok elkapja, hogy a teljes futás befejeződjön —
    így a mai napi lelet teljes, és a jelentésben dokumentálható a hiány."""
    fej = ['ok_id', 'tabla_db', 'lap_db', 'pelda', 'proveniencia', 'megjegyzes']
    out = open(fajl, 'w', encoding='utf-8', newline='\n')
    try:
        out.write('# F241-D20 mérés (%s)\n' % iras_ts())
        out.write('\t'.join(fej) + '\n')
        for ok_nev in REGISZTER:
            fv = REGISZTER[ok_nev]
            try:
                tabla_db, lap_db, peldak = fv()
                megj = 'kesz'
            except NotImplementedError as e:
                # A nem mérhető érték nem nulla; üresen jelenik meg a TSV-ben.
                tabla_db, lap_db, peldak = '', '', []
                megj = 'NotImplementedError: %s' % str(e).split('\n')[0][:120]
                sys.stderr.write('[%s] %s\n' % (ok_nev, megj))
            scope = meresi_scope(ok_nev)
            sor = [ok_nev, '' if tabla_db is None else str(tabla_db), '' if lap_db is None else str(lap_db),
                   '; '.join(peldak[:3]), prov_sor(scope, 'eszkozok/hibaok_szamlalo.py'), megj]
            out.write('\t'.join(sor) + '\n')
    finally:
        out.close()


def main(argv=None):
    par = argparse.ArgumentParser(description='F241-D20 okonkenti szamlalo')
    par.add_argument('--ok', choices=list(REGISZTER), help='egy ok reszletes kimenete')
    par.add_argument('--ir', help='kimenet fajlba (TSV, ha --ok nelkul; kulonben szabad szoveg)')
    par.add_argument('--lap-kimenet', help='az előnézetek gyökere (lexikon/<ID>_TUDOMANYOS.md); hiánya: lapmutató nincs mérve')
    args = par.parse_args(argv)
    global LAP_KIMENET
    LAP_KIMENET = os.path.abspath(args.lap_kimenet) if args.lap_kimenet else None
    if args.ok:
        ir_egy_ok(args.ok, fajl=args.ir)
    else:
        ir_osszes(args.ir or os.path.join(GYOKER, 'naplok', 'F241_D20_okszamlalo_elso_futas.tsv'))


if __name__ == '__main__':
    main()
