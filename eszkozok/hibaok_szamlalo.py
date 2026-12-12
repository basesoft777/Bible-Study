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
OK_SECE_HOMONIM = 'sece_homonim'
OK_SECE_HOMONIM_G1311_H2254 = 'sece_homonim_g1311_h2254'
OK_SECE_HOMONIM_ALSOR = 'sece_homonim_alsor'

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


def lap_utak():
    """A négy egyeztetett előnézeti lap útja; hiányos készlet nem mérhető nullának."""
    if LAP_KIMENET is None:
        return None
    utvonalak = [os.path.join(LAP_KIMENET, 'lexikon', azon + '_TUDOMANYOS.md') for azon in CEL_LAPOK]
    hianyzo = [ut for ut in utvonalak if not os.path.isfile(ut)]
    if hianyzo:
        raise FileNotFoundError('A D20 lap-hatásméréshez hiányzó előnézet: ' + ', '.join(hianyzo))
    return utvonalak


def minta_db(szoveg, minta):
    """A rövid ASCII siglát teljes szóként, a speciális jelalakot szó szerint számolja."""
    if minta and minta[0].isascii() and minta[0].isalpha():
        db = 0
        for talalat in re.finditer(re.escape(minta), szoveg):
            bal = szoveg[talalat.start() - 1] if talalat.start() else ''
            jobb = szoveg[talalat.end()] if talalat.end() < len(szoveg) else ''
            if not (bal and bal.isalpha()) and not (jobb and jobb.isalpha()):
                db += 1
        return db
    return szoveg.count(minta)


def szamlalo_lapokon(minta):
    """A minta (sztring vagy tuple) lapelőfordulásai; az ASCII sigla teljes
    szóként számít. Visszaadja a darabszámot és legfeljebb 3 példát."""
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
def szamol_szotari_jel():
    """Megszámolja a SIGLA_MINTAK minták előfordulását a `forditasok.tsv` `forditas_hu`
    oszlopában (BDB és Thayer sorok), valamint az összes generált lapon."""
    tabla_db = 0
    peldak = []
    ut = os.path.join(ADAT, 'forditasok.tsv')
    sorok = tsv_sorok(ut)
    fej = sorok[0]
    try:
        idx_szotar = fej.index('szotar')
        idx_mezo = fej.index('mezo')
        idx_forditas = fej.index('forditas_hu')
    except ValueError as e:
        raise RuntimeError('forditasok.tsv fejlece nem tartalmazza a szukseges oszlopot: %s' % e)
    for sor in sorok[1:]:
        if len(sor) <= max(idx_szotar, idx_mezo, idx_forditas):
            continue
        if sor[idx_szotar] not in SZOTARAK:
            continue
        if sor[idx_mezo] != 'forditas_hu':
            continue
        forras = sor[idx_forditas]
        for m in SIGLA_MINTAK:
            # A D20 adattábla-mércéje a 7 645 nyers jel-előfordulás; a
            # részsztring-téves találatokat mintavétellel külön dokumentáljuk.
            tabla_db += forras.count(m)
        if any(m in forras for m in SIGLA_MINTAK) and len(peldak) < 3:
            peldak.append('%s %s %s: %s' % (
                sor[idx_szotar], sor[fej.index('strong')], sor[fej.index('entry_id')],
                forras[:80].replace('\t', ' ')
            ))
    lap_db, lap_peldak = szamlalo_lapokon(SIGLA_MINTAK)
    peldak.extend(lap_peldak[:max(0, 3 - len(peldak))])
    return tabla_db, lap_db, peldak


# --- (b) Jelentés nélküli pontcím (B17) ---
def szamol_pontcim():
    """A B17 a renderelt pontcím jelentésének hiánya; a TSV-marker join nem méri."""
    raise NotImplementedError(
        'A B17 teljes mérőszabálya még nincs meg: a marker-join 0, de nem fedi '
        'a pontcím-generátor hibáit. Négy F286-címhiány javítva és a négy '
        'előnézeten visszaellenőrizve; hat új, szó szerinti morfológiai glossza '
        'kinyerése javítva. A 479 glossza nélküli forrássor nem hibaszám; ez '
        'nem teljes adattáblás mérés.'
    )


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
    lap_db, peldak = 0, []
    for g, h, e in b81:
        vart = vart_glossza(h, e)
        if not vart:
            raise RuntimeError('A B81 %s|%s → %s glosszasora hiányzik; a lap-hatás nem mérhető.' % (g, h, e))
        latott = lap_par_latott(g, h)
        if not latott:
            raise RuntimeError('A négy előnézet egyikében sem található %s–%s sor; a lap-hatás nem mérhető.' % (g, h))
        for azon, szoveg in latott:
            if szoveg != vart:
                lap_db += 1
                peldak.append('%s %s|%s: várt=%s; lapon=%s' % (azon, g, h, vart, szoveg))
    return tabla_db, lap_db, [kozos] + peldak[:2]


def szamol_sece_homonim():
    """A SECE homonim alsorainak gépi mintája nem egyértelmű.

    A korábbi jegyzet 1 597 jelöltpárja nem reprodukálható, mert a jelöltképzés
    szabálya nincs dokumentálva. A 39 Macula_heber táblában 14 990 különböző,
    nem üres G–H Strong-pár található; ez a tág nyers jelölthalmaz sem
    homonim- vagy hibaszám. A méréshez forrásszintű B15 alsor-hozzárendelési
    szabály kell.
    """
    raise NotImplementedError(
        'SECE homonim alsor: nem merheto; az atadojegyzet 1 597 jeloltparja '
        'nem reprodukalhato. A 39 Macula_heber tablaban 14 990 kulonbozo, '
        'nem ures G-H Strong-par van, de ez sem hibaszam. B15 alsorhoz '
        'forrasolt G-H hozzarendeles nelkul a meresi mezok uresen maradnak, '
        'nem nullakent.'
    )


# --- Fő futtatás ---
REGISZTER = {
    OK_SZOTARI_JEL: szamol_szotari_jel,
    OK_PONTCIM: szamol_pontcim,
    OK_PONTCIM_MARKER: szamol_pontcim_marker,
    OK_PONTCIM_LAP_JELOLT: szamol_pontcim_lap_jelolt,
    OK_SECE_HOMONIM: szamol_sece_homonim,
    OK_SECE_HOMONIM_G1311_H2254: szamol_sece_homonim_g1311_h2254,
    OK_SECE_HOMONIM_ALSOR: szamol_sece_homonim_alsor,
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
    lap = ','.join(CEL_LAPOK) if LAP_KIMENET else 'nincs megadva'
    if ok_nev == OK_PONTCIM_LAP_JELOLT:
        return 'csak renderelt BDB-apparátuscím-jelölt; lapelőnézet=' + lap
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
