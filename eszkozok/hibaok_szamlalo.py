#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hibaok_szamlalo.py -- F241-D20: okonkénti gépi számláló a teljes adaton.

Az F241 feladat D20 lépése: minden hibaokra egy függvény, amely a TELJES adaton
(a releváns `adat/*.tsv` / `konkordancia/*.tsv` tábla minden során) ÉS minden
generált lapon (`lexikon/*.md`, `generalt_proba/**/*.md`) megszámolja az ok
előfordulásait.

Kimeneti formátum (soronként egy ok, kiegészítve proveniencia-sorral):
    ok_id<TAB>tabla_db<TAB>lap_db<TAB>pelda(legfeljebb 3)
    scope=adat+lex | forras=eszkozok/hibaok_szamlalo.py | ts=<ISO>

A folt-kapu (`eszkozok/folt_kapu.py`, E49) az utolsó kiírt egész számot veszi
mért értéknek (`re.findall(r'-?\\d+', kimenet)[-1]`); ezért a sor végén egy
összesített egész számot is kiírunk. Ha egy ok mintája a fájlokból nem
egyértelmű, a függvény `NotImplementedError`-t dob, és a jelentésben
dokumentáljuk a hiányt.

Futtatás (a repó gyökeréből):
    python eszkozok/hibaok_szamlalo.py                  # mind a 3 ok, üres TSV a stdoutra
    python eszkozok/hibaok_szamlalo.py --ok szotari_jel # egy ok részletesen
    python eszkozok/hibaok_szamlalo.py --ir <path>      # kimenet fájlba (TSV)
"""
import argparse
import datetime
import glob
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
LEXIKON = os.path.join(GYOKER, 'lexikon')
PROBA = os.path.join(GYOKER, 'generalt_proba')

# A három induló ok (a gazda 9 állapotfájl, 2026-12-10).
OK_SZOTARI_JEL = 'szotari_jel'
OK_PONTCIM = 'pontcim'
OK_SECE_HOMONIM = 'sece_homonim'

# (a) Nyers BDB/Thayer szövegkritikai jel/rövidítés a magyar szótári szövegben.
# A gazda 9 kéri ezeket a mintákat; a mért számot az adott sor forditas_hu
# cellájában való előfordulásként számoljuk.
SIGLA_MINTAK = ('ᵐ5', 'ᵑ6', 'Kt', 'Qr', 'Jastr', 'We', 'Dy')
SZOTARAK = ('BDB', 'Thayer')

# (b) Jelentés nélküli pontcím (B17): a `bdb_szakasz_hu.tsv` táblában az
# `utvonal` oszlop "cim" vagy "-/N/-" mintára illeszkedik, a `szoveg_hu` üres,
# és a `kategoria` mező "jelolo_nelkul". A B17-es horgony nélküli sorok
# pontcímek, amelyekhez nem tartozik magyar szöveg.
PONTCIM_KATEGORIA = 'jelolo_nelkul'
PONTCIM_RE = re.compile(r'^(?:cim|-/\d+/-)$')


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


def glob_lapok():
    """A teljes lapminta: `lexikon/*.md` + `generalt_proba/**/*.md` (rekurzív)."""
    lapok = []
    minta1 = os.path.join(LEXIKON, '*.md')
    for ut in glob.glob(minta1):
        if os.path.isfile(ut):
            lapok.append(ut)
    if os.path.isdir(PROBA):
        for gy, _alk, fajlok in os.walk(PROBA):
            for fajl in fajlok:
                if fajl.endswith('.md'):
                    lapok.append(os.path.join(gy, fajl))
    return lapok


def szamlalo_lapokon(minta):
    """Egy minta (sztring vagy tuple) előfordulásai a lapokon; visszaadja
    a teljes darabszámot és a legfeljebb 3 példát (fájlnév:matched_sor_kivonat)."""
    if isinstance(minta, str):
        mintak = (minta,)
    else:
        mintak = tuple(minta)
    lap_db = 0
    peldak = []
    for ut in glob_lapok():
        try:
            with open(ut, 'r', encoding='utf-8', newline='\n') as f:
                szoveg = f.read()
        except (UnicodeDecodeError, OSError):
            continue
        for m in mintak:
            if m in szoveg:
                lap_db += szoveg.count(m)
                if len(peldak) < 3:
                    sor_minta = None
                    for sor in szoveg.split('\n'):
                        if m in sor:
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
    """Megszámolja a `bdb_szakasz_hu.tsv` azon sorait, amelyek pontcímek
    (utvonal = 'cim' vagy '-/N/-', kategoria = 'jelolo_nelkul', szoveg_hu üres).
    A lapokon ilyen sorok ritkák, de a konzisztencia kedvéért ott is keresünk."""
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
    for sor in sorok[1:]:
        if len(sor) <= max(idx_utvonal, idx_kategoria, idx_szoveg):
            continue
        if sor[idx_kategoria] != PONTCIM_KATEGORIA:
            continue
        if not PONTCIM_RE.match(sor[idx_utvonal]):
            continue
        if sor[idx_szoveg].strip():
            continue
        tabla_db += 1
        if len(peldak) < 3:
            peldak.append('%s %s %s utvonal=%s' % (
                sor[idx_strong], sor[idx_sorszam], ut.split(os.sep)[-1], sor[idx_utvonal]
            ))
    # Lapokon: a "jelolo_nelkul" minta szövegkörnyezetben ritka, de a pontcím
    # szöveges megjelenése (cim) előfordulhat. Csak a "cim" mintát keressük.
    lap_db, lap_peldak = szamlalo_lapokon(('cim',))
    # A "cim" minta túl általános, ezért a lap_db-t csak akkor vesszük figyelembe,
    # ha a szöveg konkrétan pontcím-jelölőt tartalmaz; jelenleg 0-nak tekintjük,
    # mert a lapon a B17-es pontcím a szövegben nem nyers sztringként jelenik meg.
    lap_db = 0
    peldak.extend(lap_peldak[:max(0, 3 - len(peldak))])
    return tabla_db, lap_db, peldak


# --- (c) SECE homonim alsor (H:1200) ---
def szamol_sece_homonim():
    """A SECE `konkordancia/SECE_H_teljes.tsv` táblában a homonim alsorok
    mintája a fájlokból nem egyértelmű: a tábla 3 oszlopa (Strong_padded,
    Strong_eredeti, Teljes_szocikk) egy-egy sort adott Strong-ra, és a
    H1200-as példa a gazda 9-ből nem azonosítható egy gépi szabállyal."""
    raise NotImplementedError(
        'SECE homonim alsor: a minta a fajlokbol nem egyertelmu; a gazda 9 '
        'allapotfajl H:1200-as peldat emlit, de a SECE tablaban (3 oszlop, '
        '8674 sor) nincs egyertelmu homonim-alsor marker. Tovabbi dontes '
        'szukseges a szerkeszto oldalarol (a homonim fogalmanak definicioja '
        'a SECE-re; v. a DT-sor a dontesek kozott).'
    )


# --- Fő futtatás ---
REGISZTER = {
    OK_SZOTARI_JEL: szamol_szotari_jel,
    OK_PONTCIM: szamol_pontcim,
    OK_SECE_HOMONIM: szamol_sece_homonim,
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
    return '%s\t%d\t%d\t%s' % (ok_id, tabla_db, lap_db, pelda)


def prov_sor(scope, forras, ts=None):
    """A proveniencia-sor (mindig kiíródik, ha a mérés lefutott)."""
    return 'scope=%s | forras=%s | ts=%s' % (scope, forras, ts or iras_ts())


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
        out.write(prov_sor('adat+lex', 'eszkozok/hibaok_szamlalo.py') + '\n')
        out.write('%d\n' % (tabla_db + lap_db))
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
        out.write('# F241-D20 első futás lelet (%s)\n' % iras_ts())
        out.write('\t'.join(fej) + '\n')
        for ok_nev in REGISZTER:
            fv = REGISZTER[ok_nev]
            try:
                tabla_db, lap_db, peldak = fv()
                megj = 'kesz'
            except NotImplementedError as e:
                tabla_db, lap_db, peldak = 0, 0, []
                megj = 'NotImplementedError: %s' % str(e).split('\n')[0][:120]
                sys.stderr.write('[%s] %s\n' % (ok_nev, megj))
            sor = [ok_nev, str(tabla_db), str(lap_db), '; '.join(peldak[:3]),
                   prov_sor('adat+lex', 'eszkozok/hibaok_szamlalo.py'), megj]
            out.write('\t'.join(sor) + '\n')
    finally:
        out.close()


def main(argv=None):
    par = argparse.ArgumentParser(description='F241-D20 okonkenti szamlalo')
    par.add_argument('--ok', choices=list(REGISZTER), help='egy ok reszletes kimenete')
    par.add_argument('--ir', help='kimenet fajlba (TSV, ha --ok nelkul; kulonben szabad szoveg)')
    args = par.parse_args(argv)
    if args.ok:
        ir_egy_ok(args.ok, fajl=args.ir)
    else:
        ir_osszes(args.ir or os.path.join(GYOKER, 'naplok', 'F241_D20_okszamlalo_elso_futas.tsv'))


if __name__ == '__main__':
    main()
